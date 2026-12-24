import base64
from html import escape
from pathlib import Path

ASSETS = Path(__file__).parent / "assets"

LABEL = {"fail": "Fail", "pass": "Pass", "unchecked": "Unchecked"}
ORDER = {"fail": 0, "unchecked": 1, "pass": 2}

STYLE = (ASSETS / "report.css").read_text()

SCRIPT = (ASSETS / "report.js").read_text()


def _steps(steps):
    return "".join("<li>%s</li>" % escape(" ".join(
        str(s.get(k)) for k in ("action", "selector", "value") if s.get(k) is not None)) for s in steps)


def _case(case, vp):
    status = case.get("status", "unchecked")
    cid = escape(case["id"])
    shot = vp / case["screenshot"] if case.get("screenshot") else None
    image = "<p>No screenshot.</p>"
    if shot and shot.is_file():
        data = base64.b64encode(shot.read_bytes()).decode()
        image = f'<img data-case="{cid}" alt="Screenshot {cid}" src="data:image/png;base64,{data}">'
    fix = ""
    if status == "fail":
        prompt = (f"Fix {case['id']} ({case['title']}). Expected: {case['expected']}. "
                  f"Actual: {case.get('actual', '')}. Do not change the test case.")
        fix = f'<button data-fix="{escape(prompt)}">Copy fix prompt</button>'
    return (f'<details><summary class="{escape(status)}">{LABEL.get(status, "Unchecked")}: {cid} '
            f'{escape(case["title"])}</summary><p><b>Steps</b></p><ol>{_steps(case["steps"])}</ol>'
            f'<p><b>Expected:</b> {escape(str(case["expected"]))}</p>'
            f'<p><b>Actual:</b> {escape(str(case.get("actual", "")))}</p>{fix}{image}</details>')


def _count(cases):
    n = {s: sum(c.get("status", "unchecked") == s for c in cases) for s in LABEL}
    return f"fail {n['fail']}, pass {n['pass']}, unchecked {n['unchecked']}"


def render(data, vp):
    modules = {}
    for case in data["testcases"]:
        modules.setdefault(str(case["module"]), []).append(case)
    rank = lambda cases: min(ORDER.get(c.get("status"), 1) for c in cases)
    body = []
    for name, cases in sorted(modules.items(), key=lambda kv: rank(kv[1])):
        is_open = " open" if rank(cases) == 0 else ""
        inner = "".join(_case(c, vp) for c in sorted(cases, key=lambda c: ORDER.get(c.get("status"), 1)))
        body.append(f"<details{is_open}><summary><b>{escape(name)}</b> ({_count(cases)})</summary>{inner}</details>")
    return ('<!doctype html><html lang="en"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>Test report</title><style>{STYLE}</style><h1>Test report</h1>"
            f"<p><b>{_count(data['testcases'])}</b></p>"
            "<p>To add a note, open the report through the server and click the wrong spot on a screenshot.</p>"
            f"{''.join(body)}<script>{SCRIPT}</script></html>")
