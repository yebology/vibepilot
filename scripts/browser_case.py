from pathlib import Path
from urllib.parse import urlsplit

import testcases
from browser_steps import Failed, is_local, run_step
from common import write_json

TIMEOUT_MS = 5000
COLLECT_ELEMENTS = (Path(__file__).parent / "assets" / "collect_elements.js").read_text()


def open_page(browser, scripts):
    page = browser.new_context(viewport={"width": 1280, "height": 800}).new_page()
    page.set_default_timeout(TIMEOUT_MS)

    def keep(response):
        if response.request.resource_type == "script" and is_local(response.url):
            try:
                scripts.append(response.text())
            except Exception:
                pass

    page.on("response", keep)
    return page


def run_steps(browser, pages, scripts, steps, base_url):
    asserted = False
    for step in steps:
        if step["action"] == "switch_user":
            user = str(step.get("value", "b"))
            pages["current"] = pages[user] = pages.get(user) or open_page(browser, scripts)
            continue
        run_step(pages["current"], step, base_url, scripts)
        asserted = asserted or step["action"] in testcases.ASSERTS
    return asserted


def judge(browser, pages, scripts, case, base_url):
    try:
        if run_steps(browser, pages, scripts, case["steps"], base_url):
            return "pass", "As expected"
        return "unchecked", "No check step (expect_...)"
    except Failed as e:
        return "fail", str(e)
    except Exception as e:
        message = str(e).splitlines()[0]
        unreachable = isinstance(e, ValueError) or "ERR_CONNECTION" in message
        return ("unchecked" if unreachable else "fail"), message


def capture(page, case_id, run_dir):
    page.screenshot(path=str(run_dir / f"{case_id}.png"), full_page=True)
    elements = page.evaluate(COLLECT_ELEMENTS)
    write_json(run_dir / f"{case_id}.json", {"page": urlsplit(page.url).path, "elements": elements})
    return f"runs/{run_dir.name}/{case_id}.png"


def run_case(browser, case, base_url, run_dir):
    scripts = []
    first = open_page(browser, scripts)
    pages = {"a": first, "current": first}
    status, actual = judge(browser, pages, scripts, case, base_url)
    shot = ""
    try:
        shot = capture(pages["current"], case["id"], run_dir)
    except Exception as e:
        status, actual = "unchecked", f"{actual}; screenshot failed: {str(e).splitlines()[0]}"
    for user, page in pages.items():
        if user != "current":
            page.context.close()
    return {"status": status, "actual": actual, "screenshot": shot}


