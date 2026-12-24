import ast
import re

from common import code_files

JS_CONST = re.compile(r"(?m)^(?:export\s+)?const\s+([A-Z][A-Z0-9_]{2,})\s*=\s*(.+?);?\s*$")
JS_FUNC = re.compile(r"(?ms)^(?:export\s+)?(?:async\s+)?function\s+(\w+)\s*(\([^)]*\)\s*\{.*?^\})")
TRIVIAL = {"0", "1", "-1", "True", "False", "None", "''", '""', "[]", "{}", "true", "false", "null"}


def definitions(path):
    text = path.read_text(errors="ignore")
    if path.suffix == ".py":
        try:
            tree = ast.parse(text)
        except SyntaxError:
            return
        for node in tree.body:
            if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant):
                for target in node.targets:
                    if isinstance(target, ast.Name) and target.id.isupper():
                        yield "value", target.id, repr(node.value.value)
            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and len(node.body) > 1:
                yield "function", node.name, ast.dump(node.args) + "".join(ast.dump(s) for s in node.body)
    elif path.suffix in (".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs"):
        for name, value in JS_CONST.findall(text):
            yield "value", name, value.strip()
        for name, body in JS_FUNC.findall(text):
            if body.count("\n") > 2:
                yield "function", name, re.sub(r"\s+", "", body)


def warnings(root, changed):
    mine = [d for d in definitions(changed) if d[2] not in TRIVIAL and len(d[2]) > 3]
    if not mine:
        return []
    found = []
    for path in code_files(root):
        if path.resolve() == changed.resolve():
            continue
        for kind, name, value in definitions(path):
            found += [f"{kind} {n} in {changed.name} matches {name} in {path.relative_to(root)}"
                      for k, n, v in mine if k == kind and v == value]
    return found[:5]
