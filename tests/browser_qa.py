from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import json

OUT = Path("docs/screenshots")
OUT.mkdir(parents=True, exist_ok=True)
URL = "http://127.0.0.1:8770/"
modules = ["angka","huruf","bentuk","pola","memori","emosi","motorik","kreatif"]
with sync_playwright() as p:
    browser = p.chromium.launch()
    context = browser.new_context(viewport={"width": 1040, "height": 960}, device_scale_factor=1)
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(URL)
    expect(page.locator("#status")).to_contain_text("Permainan siap offline", timeout=30000)
    # Make subsequent loads controlled by the service worker.
    page.reload()
    expect(page.locator("#status")).to_contain_text("Permainan siap offline")
    expect(page.locator(".guide")).to_have_count(3)
    expect(page.locator(".tile")).to_have_count(8)
    assert page.locator(".guide img").evaluate_all("(imgs)=>imgs.every(i=>i.complete&&i.naturalWidth>0)")
    page.screenshot(path=str(OUT/"01-beranda.jpg"), full_page=True, type="jpeg", quality=83)
    # Expose only a test oracle in the QA browser; production source unchanged.
    original = Path("app.js").read_text(encoding="utf8")
    instrumented = original.replace("function answer(v,b){", "function answer(v,b){").replace("function render(){", "function render(){")
    idx = instrumented.rfind("})();")
    instrumented = instrumented[:idx] + "window.__qa={question:()=>q,stats:()=>data};\n" + instrumented[idx:]
    test_context = browser.new_context(viewport={"width": 1040, "height": 960}, service_workers="block")
    test_context.route("**/app.js", lambda route: route.fulfill(body=instrumented, content_type="application/javascript"))
    page = test_context.new_page()
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(URL)
    page.locator("#age").select_option("5")
    page.locator(".guide").nth(0).click()
    for i, module in enumerate(modules):
        page.locator(".tile").nth(i).click()
        expect(page.locator("#game")).to_be_visible()
        expect(page.locator("#guideName")).to_have_text("Kak Fatimah")
        if i < 6:
            for n in range(5):
                if module == "memori":
                    if n == 0: page.screenshot(path=str(OUT/"06-daya-ingat-amati.jpg"), full_page=True, type="jpeg", quality=83)
                    page.get_by_role("button", name="Saya siap").click()
                if n == 0: page.screenshot(path=str(OUT/f"{i+2:02d}-{module}.jpg"), full_page=True, type="jpeg", quality=83)
                q = page.evaluate("()=>{const q=window.__qa.question();return {index:q.opts.indexOf(q.answer),size:q.opts.length}}")
                if n == 0:
                    page.locator(".option").nth((q["index"]+1)%q["size"]).click()
                    expect(page.locator("#next")).to_be_hidden()
                page.locator(".option").nth(q["index"]).click()
                expect(page.locator("#next")).to_be_visible()
                page.locator("#next").click()
            expect(page.locator("#question")).to_have_text("Sesi selesai!")
            page.locator("#next").click()
        else:
            page.locator("#done").click()
            expect(page.locator("#drawArea")).to_be_visible()
            box=page.locator("#canvas").bounding_box()
            page.mouse.move(box["x"]+30,box["y"]+50)
            page.mouse.down()
            page.mouse.move(box["x"]+180,box["y"]+85,steps=10)
            page.mouse.up()
            page.screenshot(path=str(OUT/f"{i+2:02d}-{module}.jpg"), full_page=True, type="jpeg", quality=83)
            page.locator("#done").click()
            expect(page.locator("#question")).to_have_text("Sesi selesai!")
            page.locator("#next").click()
    page.locator("#parents").click()
    expect(page.locator("#rows tr")).to_have_count(8)
    data=page.evaluate("()=>window.__qa.stats()")
    for m in modules[:6]:
        assert data["5_"+m]["total"]==5 and data["5_"+m]["correct"]==4, (m,data)
    for m in modules[6:]:
        assert data["5_"+m]["total"]==1
    page.screenshot(path=str(OUT/"10-laporan-orang-tua.jpg"), full_page=True, type="jpeg", quality=83)
    page.reload()
    page.locator("#parents").click()
    expect(page.locator("#rows tr").first.locator("td").nth(2)).to_have_text("5")
    # Real Chromium mobile emulation and offline navigation.
    mobile = browser.new_context(viewport={"width":390,"height":844}, device_scale_factor=1, is_mobile=True, has_touch=True)
    mp=mobile.new_page()
    mp.on("pageerror", lambda error: errors.append(str(error)))
    mp.goto(URL)
    expect(mp.locator("#status")).to_contain_text("Permainan siap offline", timeout=30000)
    mp.reload()
    expect(mp.locator("#status")).to_contain_text("Permainan siap offline")
    assert mp.evaluate("document.documentElement.scrollWidth <= innerWidth"), "mobile horizontal overflow"
    mp.screenshot(path=str(OUT/"11-hp.jpg"), full_page=True, type="jpeg", quality=83)
    mobile.set_offline(True)
    mp.reload()
    expect(mp.locator("#status")).to_contain_text("Tanpa internet")
    expect(mp.locator(".tile")).to_have_count(8)
    assert mp.locator(".guide img").evaluate_all("(imgs)=>imgs.every(i=>i.complete&&i.naturalWidth>0)")
    mp.locator(".tile").first.tap()
    expect(mp.locator(".option").first).to_be_visible()
    assert not errors, errors
    browser.close()
print("PASS: 8 modules, 30 quiz answers, two drawing sessions, guide selection, persistence, mobile layout and offline navigation.")
