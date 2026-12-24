from urllib.parse import urljoin, urlsplit

from common import find_secrets

LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1"}


def is_local(url):
    parts = urlsplit(url)
    return parts.scheme in ("http", "https") and parts.hostname in LOCAL_HOSTS


class Failed(Exception):
    pass


def run_step(page, step, base_url, scripts):
    action, selector, value = step["action"], step.get("selector"), str(step.get("value", ""))
    if action == "goto":
        url = urljoin(base_url, value)
        if not is_local(url):
            raise ValueError(f"Only local addresses can be tested, not {url}")
        page.goto(url, wait_until="load")
    elif action == "fill":
        page.fill(selector, value)
    elif action == "click":
        page.click(selector)
    elif action == "press":
        page.keyboard.press(value)
    elif action == "select":
        page.select_option(selector, value)
    elif action == "check":
        page.check(selector)
    elif action == "wait_for":
        page.wait_for_selector(selector)
    else:
        expect(page, action, selector, value, scripts)
    page.wait_for_load_state("load")
    if page.url != "about:blank" and not is_local(page.url):
        raise ValueError(f"The app navigated away from this computer: {page.url}")


def expect(page, action, selector, value, scripts):
    def body():
        return page.inner_text("body")

    checks = {
        "expect_text": (lambda: value in body(), f"Text '{value}' did not appear"),
        "expect_no_text": (lambda: value not in body(), f"Text '{value}' appeared"),
        "expect_visible": (lambda: page.is_visible(selector), f"{selector} is not visible"),
        "expect_hidden": (lambda: not page.is_visible(selector), f"{selector} is visible"),
        "expect_url": (lambda: value in page.url, f"The address is {page.url}"),
        "expect_value": (lambda: value in (page.input_value(selector) if page.eval_on_selector(
            selector, "e => 'value' in e && e.tagName !== 'LI'") else page.inner_text(selector)),
            f"{selector} does not contain '{value}'"),
        "expect_no_secret": (lambda: not find_secrets(page.content() + "\n".join(scripts)),
                             "A secret key is visible on the page"),
    }
    passed, message = checks[action]
    for _ in range(20):
        if passed():
            return
        page.wait_for_timeout(100)
    if action == "expect_value":
        message += f" (visible: '{page.inner_text('body')[:200]}')"
    raise Failed(message)


