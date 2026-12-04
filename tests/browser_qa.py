from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import time

OUT=Path("docs/screenshots")
OUT.mkdir(parents=True,exist_ok=True)
URL="http://127.0.0.1:8770/"
modules=["angka","huruf","bentuk","pola","memori","emosi","motorik","kreatif"]
def shot(page,name):
    page.screenshot(path=str(OUT/name), full_page=True,type="jpeg",quality=83)
def level(page,l):
    return page.locator('.level-card[data-level="%s"]'%l)
def quiz(page, module, misses=0, capture=None):
    for n in range(5):
        if module=="memori":
            if n==0 and capture: shot(page,"06-daya-ingat-amati.jpg")
            page.get_by_role("button",name="Saya siap").click()
        if n==0 and capture: shot(page,capture)
        q=page.evaluate("()=>{const q=window.__qa.question();return {i:q.opts.indexOf(q.answer),n:q.opts.length}}")
        if n<misses:
            page.locator(".option").nth((q["i"]+1)%q["n"]).click()
            expect(page.locator("#next")).to_be_hidden()
        page.locator(".option").nth(q["i"]).click()
        page.locator("#next").click()
def draw(page,mode,l,capture=None):
    page.locator("#done").click()
    expect(page.locator("#drawArea")).to_be_visible()
    page.locator("#canvas").scroll_into_view_if_needed()
    b=page.locator("#canvas").bounding_box()
    def stroke(points):
        def p(pt):
            return (b["x"]+2+pt[0]*(b["width"]-4)/800,b["y"]+2+pt[1]*(b["height"]-4)/300)
        page.mouse.move(*p(points[0]))
        page.mouse.down()
        for pt in points[1:]: page.mouse.move(*p(pt))
        page.mouse.up()
    if mode=="motorik":
        stroke(page.evaluate("(l)=>window.__qa.tracePoints(l)",l))
    else:
        sp=page.evaluate("(l)=>window.__qa.creativeSpec(l,'5')",l)
        for i in range(max(sp["zones"],sp["colors"])):
            page.locator("#palette button").nth(i%sp["colors"]).click()
            x=(i%sp["zones"]+.5)*800/sp["zones"]
            stroke([[x,40],[x,250]])
    if capture: shot(page,capture)
    page.locator("#done").click()

with sync_playwright() as p:
    browser=p.chromium.launch()
    context=browser.new_context(viewport={"width":1040,"height":960})
    page=context.new_page()
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.goto(URL)
    expect(page.locator("#status")).to_contain_text("Permainan siap offline",timeout=30000)
    page.reload()
    expect(page.locator("#status")).to_contain_text("Permainan siap offline")
    expect(page.locator(".guide")).to_have_count(3)
    expect(page.locator(".tile")).to_have_count(8)
    assert page.locator(".guide img").evaluate_all("(imgs)=>imgs.every(i=>i.complete&&i.naturalWidth>0)")
    shot(page,"01-beranda.jpg")
    page.locator(".tile").first.click()
    expect(level(page,1)).to_be_enabled()
    expect(level(page,2)).to_be_disabled()
    shot(page,"12-peta-level.jpg")
    original=Path("app.js").read_text(encoding="utf8")
    idx=original.rfind("})();")
    instrumented=original[:idx]+"window.__qa={question:()=>q,stats:()=>data,tracePoints,creativeSpec};\n"+original[idx:]
    tc=browser.new_context(viewport={"width":1040,"height":960},service_workers="block")
    tc.route("**/app.js",lambda route:route.fulfill(body=instrumented,content_type="application/javascript"))
    page=tc.new_page()
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.goto(URL)
    page.locator("#age").select_option("5")
    page.locator(".guide").first.click()
    for i,m in enumerate(modules):
        page.locator(".tile").nth(i).click()
        expect(page.locator(".level-card")).to_have_count(10)
        expect(level(page,2)).to_be_disabled()
        level(page,1).click()
        expect(page.locator("#guideName")).to_have_text("Kak Fatimah")
        if i<6:
            quiz(page,m,1,f"{i+2:02d}-{m}.jpg")
        else:
            draw(page,m,1,f"{i+2:02d}-{m}.jpg")
        expect(page.locator("#question")).to_have_text("Level 1 selesai!")
        page.locator("#next").click()
        expect(level(page,2)).to_be_enabled()
        expect(level(page,3)).to_be_disabled()
        if m=="angka":
            shot(page,"13-level-terbuka.jpg")
            level(page,2).click()
            quiz(page,m,2)
            expect(page.locator("#question")).to_contain_text("latihan lagi")
            shot(page,"14-level-ulang.jpg")
            page.locator("#next").click()
            expect(level(page,2)).to_be_enabled()
            expect(level(page,3)).to_be_disabled()
            for l in range(2,11):
                level(page,l).click()
                quiz(page,m)
                expect(page.locator("#question")).to_have_text("Level "+str(l)+" selesai!")
                page.locator("#next").click()
            expect(page.locator("#levelSummary")).to_contain_text("10 / 10")
            level(page,1).click()
            quiz(page,m)
            page.locator("#next").click()
            expect(page.locator("#levelSummary")).to_contain_text("10 / 10")
        page.locator("#levelsBack").click()
    page.locator("#parents").click()
    expect(page.locator("#rows tr")).to_have_count(8)
    data=page.evaluate("()=>window.__qa.stats()")
    assert data["5_angka"]["completed"]==10
    for m in modules[1:]: assert data["5_"+m]["completed"]==1
    shot(page,"10-laporan-orang-tua.jpg")
    page.reload()
    page.locator(".tile").first.click()
    expect(page.locator("#levelSummary")).to_contain_text("10 / 10")
    page.locator("#levelsBack").click()
    page.locator("#age").select_option("3")
    page.locator(".tile").first.click()
    expect(level(page,2)).to_be_disabled()
    mobile=browser.new_context(viewport={"width":390,"height":844},is_mobile=True,has_touch=True,device_scale_factor=1)
    mp=mobile.new_page()
    mp.on("pageerror",lambda e:errors.append(str(e)))
    mp.goto(URL)
    expect(mp.locator("#status")).to_contain_text("Permainan siap offline",timeout=30000)
    mp.reload()
    expect(mp.locator("#status")).to_contain_text("Permainan siap offline")
    assert mp.evaluate("document.documentElement.scrollWidth <= innerWidth")
    shot(mp,"11-hp.jpg")
    mobile.set_offline(True)
    mp.reload()
    expect(mp.locator("#status")).to_contain_text("Tanpa internet")
    mp.locator(".tile").first.tap()
    expect(level(mp,2)).to_be_disabled()
    level(mp,1).tap()
    expect(mp.locator(".option").first).to_be_visible()
    assert not errors,errors
    browser.close()
print("PASS: all eight modules, ten-level completion, failed level stays locked, replay, age isolation, reload, screenshots and offline mobile.")
