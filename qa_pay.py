"""Tests the course fee page. Build it first with AFTS_PAY=preview, serve out/ on port 8765, then run this.
Nothing here reaches the live automation: qa_net.py answers every post on this machine."""
import asyncio, os, sys, urllib.parse
from playwright.async_api import async_playwright
from content import PAY
from qa_net import guarded_context
B = "http://localhost:8765/"
SHOTS = os.environ.get("SHOTS")
fails = []


def check(name, got, want):
    ok = got == want
    print("ok  " if ok else "FAIL", name, "" if ok else f"\n   got  {got}\n   want {want}")
    if not ok: fails.append(name)


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()

        async def fresh(w=390, path="course-payment/", **o):
            ctx, sent = await guarded_context(b, viewport={"width": w, "height": 844}, device_scale_factor=2, **o)
            pg = await ctx.new_page()
            pg.on("pageerror", lambda e: fails.append(f"page error: {e}") or print("FAIL page error", e))
            await pg.goto(B + path); await pg.wait_for_timeout(250)
            return ctx, pg, sent

        async def who(pg, cc, name="Test Learner", email="Test@X.org "):
            await pg.fill("[name=name]", name); await pg.fill("[name=email]", email); await pg.select_option("[name=cc]", cc)

        amt = lambda pg: pg.inner_text("#cpay .rb:has(input[name=part]:checked) b")
        shot = lambda pg, n: pg.screenshot(path=f"{SHOTS}/{n}.png", full_page=True) if SHOTS else asyncio.sleep(0)

        # Kenya, M-Pesa, first half
        ctx, pg, sent = await fresh()
        await shot(pg, "1-first-look")
        check("no payment steps before the details", await pg.is_visible(".pmore"), False)
        await who(pg, "KE")
        check("Kenya fee", await pg.inner_text(".pfee b"), "KES 50,000"); check("Kenya half", await amt(pg), "KES 25,000")
        if PAY["paybill"]: check("account number", await pg.inner_text("[data-n=acc]"), PAY["account"].replace("{ref}", "FFAF3JZN"))
        check("M-Pesa number", await pg.inner_text("#cpay [data-n=biz]"), PAY["phone"] or PAY["paybill"])
        await ctx.grant_permissions(["clipboard-read", "clipboard-write"], origin=B)
        await pg.click("[data-copy=biz]"); check("copied number has no spaces", await pg.evaluate("navigator.clipboard.readText()"), (PAY["phone"] or PAY["paybill"]).replace(" ", ""))
        await shot(pg, "2-kenya-mpesa")
        await pg.click("[type=submit]"); check("empty code refused", (await pg.is_visible('[data-e="2"]'), len(sent)), (True, 0))
        await pg.fill("[name=code]", "sab12 cd34e"); await pg.click("[type=submit]"); await pg.wait_for_selector("#cpay-ok:not([hidden])")
        check("the post carries its own id", len(sent[0]["fields"].pop("sid")) > 10, True)
        check("M-Pesa post", sent, [{"url": PAY["hook"], "fields": dict(kind="paid", name="Test Learner", email="Test@X.org", cc="KE", country="Kenya", part="first", method="mpesa", code="SAB12CD34E", lang="en", page="/course-payment/")}])
        check("the form is gone once sent", await pg.is_visible("#cpay"), False)
        await pg.wait_for_timeout(400)
        check("thank-you heading not under the menu", await pg.evaluate("(()=>{const h=document.querySelector('#cpay-ok h2').getBoundingClientRect(),e=document.elementFromPoint(h.left+20,h.top+12);return !!e&&!!e.closest('#cpay-ok')})()"), True)
        check("done panel", (await pg.inner_text("#cpay-ok [data-n=ref]"), await pg.inner_text("#cpay-ok [data-n=amt]")), ("FFAF3JZN", "KES 25,000"))
        await shot(pg, "3-kenya-sent"); await ctx.close()

        # the summary beside the form, on a computer
        ctx, pg, sent = await fresh(1280)
        side = lambda: pg.evaluate("[...document.querySelectorAll('#cpay-side dd,#cpay-side li')].filter(e=>e.offsetParent).map(e=>e.innerText)")
        check("summary before a country: three fees", (await side())[:3], ["KES 50,000", "US$390", "US$490"])
        check("no next steps before a country", await pg.is_visible("#cpay-side ol"), False)
        check("FootLab only in the joint-course line", "footlab" in (await pg.inner_text(".cp-top")).lower(), False)
        await who(pg, "KE"); check("summary, first half", (await side())[:3], ["KES 50,000", "KES 25,000", "KES 25,000"])
        await pg.check("input[name=part][value=all]"); check("summary, all of it", (await side())[:3], ["KES 50,000", "KES 50,000", "Before 11 January 2027"])
        await pg.select_option("[name=cc]", "GH"); check("summary, bank steps", (await side())[-3], "We email you the bank details and your reference.")
        await pg.click("[type=submit]"); await pg.wait_for_selector("#cpay-ok:not([hidden])"); check("summary gone once sent", await pg.is_visible("#cpay-side"), False); await ctx.close()

        # rest of Africa: bank only
        ctx, pg, sent = await fresh()
        await who(pg, "GH")
        check("Africa fee", await pg.inner_text(".pfee b"), "US$390"); check("no M-Pesa outside Kenya", await pg.is_visible("input[value=mpesa]"), False)
        check("no code box before the bank details", await pg.is_visible("[name=code]"), False)
        await shot(pg, "4-ghana-bank"); await pg.click("[type=submit]"); await pg.wait_for_selector("#cpay-ok:not([hidden])")
        check("bank details asked for", (sent[0]["fields"]["kind"], sent[0]["fields"]["method"], sent[0]["fields"]["code"]), ("details", "bank", ""))
        await shot(pg, "5-ghana-sent"); await ctx.close()

        # outside Africa: paid by bank, second half; then all of it
        ctx, pg, sent = await fresh()
        await who(pg, "GB"); await pg.check("input[name=part][value=second]"); check("outside Africa half", await amt(pg), "US$245")
        await pg.check("input[name=part][value=all]"); check("outside Africa all", await amt(pg), "US$490")
        await pg.check("input[name=have][value=yes]"); await pg.fill("[name=code]", "ab"); await pg.click("[type=submit]")
        check("short bank reference refused", (await pg.is_visible('[data-e="3"]'), len(sent)), (True, 0))
        await pg.fill("[name=code]", "FT 26-365/x"); await pg.click("[type=submit]"); await pg.wait_for_selector("#cpay-ok:not([hidden])")
        check("bank post", {k: sent[0]["fields"][k] for k in ("kind", "part", "method", "code")}, dict(kind="paid", part="all", method="bank", code="FT 26-365/X")); await ctx.close()

        # changing country back and forth
        ctx, pg, sent = await fresh()
        await who(pg, "GH"); await pg.select_option("[name=cc]", "KE")
        check("back to Kenya shows M-Pesa", await pg.is_visible('[data-panel="mpesa"]'), True)
        n = await pg.evaluate("document.querySelector('[name=cc]').options.length"); u = await pg.evaluate("new Set([...document.querySelector('[name=cc]').options].map(o=>o.value)).size")
        check("no country twice", n, u)
        blank = await pg.evaluate("[...document.querySelector('[name=cc]').options].filter(o=>o.value&&o.text===o.value).map(o=>o.value)"); check("every country has a name", blank, [])
        await ctx.close()

        # nothing filled in, then a slow answer while the learner changes the form
        ctx, pg, sent = await fresh()
        await pg.fill("[name=name]", "A"); await pg.press("[name=name]", "Enter"); check("missing details are named", await pg.is_visible('[data-e="1"]'), True)
        gate = asyncio.Event()
        async def slow(r):
            await gate.wait(); await r.fulfill(status=200, body='{"saved":true}', headers={"access-control-allow-origin": "*"})
        await ctx.route(PAY["hook"], slow); await who(pg, "KE"); await pg.fill("[name=code]", "SAB12CD34E"); await pg.click("[type=submit]")
        await pg.select_option("[name=cc]", "GB"); await pg.fill("[name=email]", "other@x.org"); gate.set(); await pg.wait_for_selector("#cpay-ok:not([hidden])")
        check("thank-you shows what was sent", (await pg.inner_text("#cpay-ok [data-n=ref]"), await pg.inner_text("#cpay-ok [data-n=amt]")), ("FFAF3JZN", "KES 25,000")); await ctx.close()

        # changing the way to pay empties the code
        ctx, pg, sent = await fresh()
        await who(pg, "KE"); await pg.fill("[name=code]", "SAB12CD34E"); await pg.check("input[name=method][value=bank]"); await pg.check("input[name=have][value=yes]")
        check("code emptied", await pg.input_value("[name=code]"), ""); await ctx.close()

        # the row wasn't saved, or nobody can tell: never say thank you. Sent again: the same id, so it is saved once.
        answers = {"error": (500, ""), "not saved": (503, '{"saved":false}'), "says 200, not saved": (200, '{"saved":false}'), "received only": (200, "ok"), "empty 200": (200, "{}"), "no answer in time": (204, ""), "offline": None}
        for how, ans in answers.items():
            ctx, pg, sent = await fresh()
            ids = []
            async def answer(r):
                ids.append(urllib.parse.parse_qs(r.request.post_data)["sid"][0])
                if len(ids) > 1: await r.fulfill(status=200, body='{"saved":true,"again":true}', headers={"access-control-allow-origin": "*"})
                elif ans: await r.fulfill(status=ans[0], body=ans[1], headers={"access-control-allow-origin": "*"})
                else: await r.abort()
            await ctx.route(PAY["hook"], answer)
            await who(pg, "KE"); await pg.fill("[name=code]", "SAB12CD34E"); await pg.click("[type=submit]"); await pg.wait_for_selector(".pfail:not([hidden])")
            href = urllib.parse.unquote(await pg.get_attribute(".pfail a", "href"))
            check(f"{how}: WhatsApp message ready, no thank you", ("SAB12CD34E" in href and "KES 25,000" in href, await pg.is_visible("#cpay-ok")), (True, False))
            if how == "error": await shot(pg, "6-not-sent")
            await pg.click("[type=submit]"); await pg.wait_for_selector("#cpay-ok:not([hidden])"); check(f"{how}: sent again with the same id", (len(ids), len(set(ids)), len(ids[0]) > 10), (2, 1, True))
            await ctx.close()

        # details carried over from the registration form
        for typed, cc in (("Tanzania", "TZ"), ("cote d'ivoire", "CI"), ("Kenya", "KE"), ("Atlantis", "")):
            ctx, pg, sent = await fresh()
            await pg.evaluate("c=>sessionStorage.setItem('ffa',JSON.stringify({name:'A B',email:'a@b.co',country:c}))", typed); await pg.reload(); await pg.wait_for_timeout(200)
            check(f"carried over: {typed}", (await pg.input_value("[name=name]"), await pg.input_value("[name=cc]")), ("A B", cc)); await ctx.close()

        # layout: every language, three widths, both states
        for w in (390, 768, 1280):
            for l in ("en", "fr", "sw", "pt", "hr"):
                ctx, pg, sent = await fresh(w, "course-payment/" + ("" if l == "en" else l + ".html"))
                for cc in ("KE", "GH"):
                    await who(pg, cc)
                    r = await pg.evaluate("""l=>{const s=document.querySelector('#pay'),v=e=>e.offsetParent!==null&&!e.matches('script');return{over:document.documentElement.scrollWidth-innerWidth,cols:new Set([...document.querySelectorAll('#cpay>*,#cpay .pmore>*')].filter(v).map(e=>Math.round(e.getBoundingClientRect().left))).size,
                      wrong:[...s.querySelectorAll('.t')].filter(e=>v(e)&&!e.classList.contains('t-'+l)).length,
                      small:[...s.querySelectorAll('p,li,label,dd,button,input,select,a')].filter(e=>v(e)&&e.innerText!==''&&parseFloat(getComputedStyle(e).fontSize)<15).map(e=>e.className+':'+getComputedStyle(e).fontSize),
                      cut:[...s.querySelectorAll('button,.rb,dt,dd,.btn')].filter(e=>v(e)&&(e.scrollWidth>e.clientWidth+1||(e.matches('.rb')&&e.offsetHeight>100))).map(e=>e.innerText)}}""", l)
                    if r != {"over": 0, "cols": 1, "wrong": 0, "small": [], "cut": []}: check(f"layout {w} {l} {cc}", r, "clean")
                    if cc == "KE" and ((w == 1280 and l == "en") or (w == 390 and l in ("fr", "hr")) or (w == 768 and l == "sw")): await shot(pg, f"7-{l}-{w}")
                await ctx.close()
        print("layout looked at in 5 languages, 3 widths, 2 countries")
        ctx, pg, _ = await fresh(390, "course/"); check("course page links here", await pg.locator('a[href^="../course-payment/"]').count() >= 2, True); await ctx.close()
        await b.close()
    print("FAILED: " + ", ".join(fails) if fails else "all passed"); sys.exit(bool(fails))
asyncio.run(main())
