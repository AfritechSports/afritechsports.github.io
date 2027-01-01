"""Keeps the website tests off the live services (23 Dec 2026).

The built pages post to the live visitors Sheet (SHEET_URL) and the course registrations flow (COURSE_HOOK),
also when they are served from localhost. Every test opens its pages in guarded_context(): only the local
server is reached, a post to a live address is answered here and kept in `sent`, and everything else is stopped.
"""
from urllib.parse import parse_qsl, urlsplit

LOCAL = ("localhost", "127.0.0.1")


async def guarded_context(browser, **options):
    """A browser context that cannot reach the internet, and the list of posts the pages tried to send."""
    context = await browser.new_context(service_workers="block", **options)
    sent = []

    async def handle(route):
        request = route.request
        host = urlsplit(request.url).hostname
        if host in LOCAL:
            await route.continue_()
        elif request.method == "POST":
            sent.append({"url": request.url, "fields": dict(parse_qsl(request.post_data or "", keep_blank_values=True))})
            # the payment automation (/sync) answers once the row is in the Sheet; the others answer "ok" straight away
            sync = urlsplit(request.url).path.endswith("/sync")
            await route.fulfill(status=200, content_type="application/json" if sync else "text/plain", body='{"saved":true}' if sync else "ok", headers={"access-control-allow-origin": "*"})
        elif host == "wa.me":  # the WhatsApp window: an empty page, so its address can still be read
            await route.fulfill(status=200, content_type="text/html", body="")
        else:
            await route.abort()

    await context.route("**/*", handle)
    return context, sent


def check_picker(sent, sheet_url, **expected):
    """The picker must send exactly one row to the Sheet, with exactly these fields. Stops the test otherwise."""
    if [s["url"] for s in sent] != [sheet_url]:
        raise SystemExit(f"FAILED picker: expected one post to the Sheet, got {[s['url'] for s in sent]}")
    if sent[0]["fields"] != expected:
        raise SystemExit(f"FAILED picker fields:\n sent     {sent[0]['fields']}\n expected {expected}")
    print("picker fields ok (kept here, nothing sent to the Sheet):", sent[0]["fields"])
