#!/usr/bin/env python3
import datetime
import os
import sys
from pathlib import Path

import loop
import report
import testcases
from browser_case import run_case
from browser_steps import is_local
from common import fingerprint, load_state, project_root, read_json, save_state, vp_dir, write_json

INSTALL_HELP = """UNCHECKED: Playwright is not installed.
Ask the user first (it downloads a browser of about 150-300 MB to open the app and take screenshots).
After they agree:
  python3 -m venv .vibepilot/venv
  .vibepilot/venv/bin/pip install playwright
  .vibepilot/venv/bin/playwright install chromium"""


def record(root, data, fp):
    previous = load_state(root).get("results", {})
    results = {c["id"]: c["status"] for c in data["testcases"]}
    broken = [i for i, s in results.items() if s == "fail" and previous.get(i) == "pass"]
    state = save_state(root, tested_fp=fp, previous=previous, results=results, regressions=broken)
    if broken and not (state.get("loop") or {}).get("testcase"):
        save_state(root, loop=loop.start(state, broken[0]))


def load_playwright(root):
    try:
        from playwright.sync_api import sync_playwright
        return sync_playwright
    except ImportError:
        venv = root / ".vibepilot" / "venv" / "bin" / "python"
        if venv.exists() and Path(sys.prefix).resolve() != venv.parent.parent.resolve():
            os.execv(str(venv), [str(venv), *sys.argv])
        return None


def run_all(sync_playwright, data, base_url, run_dir):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for case in data["testcases"]:
            case.update(run_case(browser, case, base_url, run_dir))
        browser.close()


def save_results(root, data, run_dir, fp):
    d = vp_dir(root)
    write_json(d / "testcases.json", data)
    write_json(run_dir / "results.json", data)
    write_json(d / "latest.json", {"run": run_dir.name})
    record(root, data, fp)
    (d / "report.html").write_text(report.render(data, d))


def summarize(root, data):
    counts = {s: sum(c["status"] == s for c in data["testcases"]) for s in testcases.STATUSES}
    print(f"fail {counts['fail']}, pass {counts['pass']}, unchecked {counts['unchecked']}")
    for case in data["testcases"]:
        if case["status"] != "pass":
            print(f"{case['id']} {case['status']}: {case['title']} - {case['actual']}")
    print(f"Report: {vp_dir(root) / 'report.html'}")
    return 0 if counts["pass"] == len(data["testcases"]) else 1


def execute(root, sync_playwright):
    data = read_json(vp_dir(root) / "testcases.json")
    base_url = data.get("base_url", "")
    if not is_local(base_url):
        print("base_url must be a local address, for example http://localhost:3000")
        return 1
    run_dir = vp_dir(root) / "runs" / datetime.datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    run_dir.mkdir(parents=True)
    fp = fingerprint(root)
    run_all(sync_playwright, data, base_url, run_dir)
    save_results(root, data, run_dir, fp)
    return summarize(root, data)


def main():
    root = project_root()
    args = sys.argv[1:]
    approved = args[args.index("--approved") + 1].split(",") if "--approved" in args[:-1] else []
    errors = testcases.check(root, approved)
    if errors:
        print("\n".join(errors))
        return 1
    sync_playwright = load_playwright(root)
    if sync_playwright is None:
        print(INSTALL_HELP)
        return 2
    return execute(root, sync_playwright)


if __name__ == "__main__":
    sys.exit(main())
