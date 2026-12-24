import ast
import io
import re
import tokenize

MAX_LINES = 30
MAX_FILE_LINES = 150
C_STYLE = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".java", ".go", ".rs", ".php", ".css", ".vue", ".svelte"}
DIRECTIVE = re.compile(r"^(#!|#\s*(noqa|type:|pragma|-\*-)|//\s*(eslint|@ts-|prettier|go:)|/\*\s*(eslint|global))")
C_TOKEN = re.compile(
    r""""(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|`(?:\\.|[^`\\])*`|(?<=[=(,:])\s*/(?![/*])(?:\\.|[^/\\\n])+/"""
    r"""|(?P<comment>//[^\n]*|/\*.*?\*/)""", re.S)
HTML_COMMENT = re.compile(r"<!--(?!\[).*?-->", re.S)
JS_FUNCTION = re.compile(r"(?:function\s+(\w+)\s*\([^)]*\)|(?:const|let)\s+(\w+)\s*=\s*(?:async\s*)?\([^)]*\)\s*=>)[^{;\n]*\{")
FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)
QUERY_SUFFIXES = {".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".php"}
RAW_SQL = re.compile(
    r"""["'`]\s*(?:SELECT\s[^"'`;]*?\sFROM|INSERT\s+INTO|UPDATE\s+\w+\s+SET|DELETE\s+FROM)\s"""
    r"""|\$(?:queryRaw|executeRaw)|\bDB::(?:raw|select|statement)\b|\b(?:where|select|order[Bb]y)Raw\b""")


def _python_tree(text):
    try:
        return ast.parse(text)
    except (SyntaxError, ValueError):
        return None


def _docstrings(tree):
    owners = [n for n in ast.walk(tree) if isinstance(n, (ast.Module, ast.ClassDef, *FUNCTIONS))]
    found = [ast.get_docstring(n, clean=False) for n in owners]
    return [d for d in found if d is not None]


def _python_comments(text):
    tree = _python_tree(text)
    if tree is None:
        return []
    tokens = tokenize.generate_tokens(io.StringIO(text).readline)
    return [t.string for t in tokens if t.type == tokenize.COMMENT] + _docstrings(tree)


def comments(suffix, text):
    if suffix == ".py":
        found = _python_comments(text)
    elif suffix in C_STYLE:
        found = [m["comment"] for m in C_TOKEN.finditer(text) if m["comment"]]
    elif suffix == ".html":
        found = HTML_COMMENT.findall(text)
    else:
        found = []
    return [c.strip() for c in found if not DIRECTIVE.match(c.strip())]


def added_comments(suffix, old, new):
    remaining = comments(suffix, old)
    added = []
    for comment in comments(suffix, new):
        if comment in remaining:
            remaining.remove(comment)
        else:
            added.append(comment)
    return added


def _closing_line(text, start):
    depth = 0
    for index in range(start, len(text)):
        depth += {"{": 1, "}": -1}.get(text[index], 0)
        if depth == 0:
            return text.count("\n", 0, index)
    return text.count("\n")


def _python_lengths(text):
    tree = _python_tree(text)
    nodes = ast.walk(tree) if tree else []
    return [(n.name, n.end_lineno - n.lineno + 1) for n in nodes if isinstance(n, FUNCTIONS)]


def _js_lengths(text):
    return [(m[1] or m[2], _closing_line(text, m.end() - 1) - text.count("\n", 0, m.start()) + 1)
            for m in JS_FUNCTION.finditer(text)]


def long_functions(suffix, text):
    lengths = _python_lengths(text) if suffix == ".py" else _js_lengths(text) if suffix in C_STYLE else []
    return [f"{name} is {lines} lines (limit {MAX_LINES})" for name, lines in lengths if lines > MAX_LINES]


def long_file(suffix, text):
    lines = len(text.splitlines())
    if suffix not in C_STYLE | {".py"} or lines <= MAX_FILE_LINES:
        return []
    return [f"file is {lines} lines (limit {MAX_FILE_LINES}): move parts into components or helper files"]


def raw_queries(path, text):
    if path.suffix.lower() not in QUERY_SUFFIXES or {"migrations", "tests"} & set(path.parts):
        return []
    lines = sorted({text.count("\n", 0, match.start()) + 1 for match in RAW_SQL.finditer(text)})
    return [f"raw SQL on line {line}: use the project's ORM" for line in lines[:5]]
