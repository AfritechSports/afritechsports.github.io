import asyncio,urllib.parse
from playwright.async_api import async_playwright
from build import SHEET_URL
from qa_net import guarded_context,check_picker
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();ctx,sent=await guarded_context(b,viewport={"width":375,"height":800});pg=await ctx.new_page()  # nothing here reaches the live Sheet
    await pg.add_init_script("window.open=function(u){window.__u=u}")
    await pg.goto("http://localhost:8765/technology/?lang=fr&src=li")
    await pg.click("#insait-joy [data-pick]")
    await pg.select_option("#pk-type","club");await pg.select_option("#pk-team","women");await pg.select_option("#pk-level","top")
    await pg.fill("#pk-name","Test Person");await pg.fill("#pk-contact","+256 700 000 000");await pg.fill("#pk-country","Uganda");await pg.fill("#pk-city","Kampala");await pg.check("#pk-ok")
    await pg.screenshot(path="q-pick2.png")
    await pg.click("[data-p=go_wa]");print(urllib.parse.unquote(await pg.evaluate("window.__u")))
    await pg.wait_for_timeout(300)
    check_picker(sent,SHEET_URL,type="Club",team="Féminine",level="Première division",country="Uganda",city="Kampala",org="Test Person · +256 700 000 000",club="",name="Test Person",contact="+256 700 000 000",topic="INSAIT JOY Smart Shin Guards",page="/technology/",lang="fr",src="li",consent="yes")
    await b.close()
asyncio.run(main())
