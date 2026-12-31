"""Reproducible browser checks. python -m pip install playwright; use a locally available Chromium."""
import os, pathlib, json, time, threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from playwright.sync_api import sync_playwright
BASE=pathlib.Path(__file__).parent
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
server=ThreadingHTTPServer(("127.0.0.1",0),partial(Quiet,directory=str(BASE)))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f"http://127.0.0.1:{server.server_port}/"
results=[]
def check(name,x):
    assert x,name
    results.append(name)
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get("CHROMIUM","/usr/bin/chromium"),headless=True,args=["--no-sandbox"])
    ctx=browser.new_context(viewport={"width":1280,"height":800})
    page=ctx.new_page()
    errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
    page.clock.install()
    page.goto(url)
    page.get_by_role("button",name="Start challenge").wait_for()
    page.screenshot(path=str(BASE/"start.png"))
    page.locator("#callSign").fill("QA-01");page.locator("#start").click()
    check("three distinct active tiles at start",page.locator(".tile.active").count()==3)
    target=page.locator("#target").inner_text()
    chosen=page.locator(".tile.active").filter(has_text=target);chosen.click()
    check("correct symbol increases score",int(page.locator("#score").inner_text().replace(",",""))>0)
    check("accuracy records hit",page.locator("#accuracy").inner_text()=="100%")
    target=page.locator("#target").inner_text();wrong=next(b for b in page.locator(".tile.active").all() if target not in b.inner_text());wrong.click()
    check("wrong choice breaks streak",page.locator("#streak").inner_text()=="0")
    check("accuracy counts error",page.locator("#accuracy").inner_text()=="50%")
    page.clock.fast_forward(16000)
    check("second phase increases decoys",page.locator(".tile.active").count()==4)
    page.clock.fast_forward(15000)
    check("third phase increases decoys",page.locator(".tile.active").count()==5)
    page.screenshot(path=str(BASE/"play.png"))
    page.clock.fast_forward(15000)
    check("45 second run ends",page.get_by_role("button",name="Next player").is_visible())
    check("score saved",page.locator("#leader").get_by_text("QA-01",exact=True).is_visible())
    page.screenshot(path=str(BASE/"result.png"))
    page.get_by_role("button",name="Next player").click()
    check("reset restores clock and score",page.locator("#clock").inner_text()=="45" and page.locator("#score").inner_text()=="0")
    check("reset retains leaderboard",page.locator("#leader").get_by_text("QA-01",exact=True).is_visible())
    page.reload()
    check("leaderboard persists across reload",page.locator("#leader").get_by_text("QA-01",exact=True).is_visible())
    ctx.set_offline(True)
    page.locator("#start").click();page.clock.fast_forward(46000)
    check("run completes offline after load",page.get_by_role("button",name="Next player").is_visible())
    ctx.set_offline(False)
    page.get_by_role("button",name="Next player").click()
    for n in range(10):
        page.locator("#start").click();page.clock.fast_forward(46000)
        assert page.get_by_role("button",name="Next player").is_visible()
        page.get_by_role("button",name="Next player").click()
    check("10 consecutive complete sessions",page.locator("#clock").inner_text()=="45")
    check("board limited to eight entries",page.locator("#leader li").count()==8)
    page.goto(url+"#leaderboard");check("separate leaderboard view",page.locator("body").get_attribute("class")=="leader-only")
    page.screenshot(path=str(BASE/"leaderboard.png"))
    check("no uncaught JS exceptions",not errors)
    mobile=browser.new_page(viewport={"width":390,"height":844},is_mobile=True,has_touch=True)
    mobile.goto(url);check("mobile layout fits viewport",mobile.evaluate("document.documentElement.scrollWidth <= innerWidth"))
    mobile.screenshot(path=str(BASE/"mobile.png"))
    browser.close()
server.shutdown()
print(json.dumps({"passed":len(results),"checks":results},indent=2))
