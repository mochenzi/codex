from playwright.sync_api import sync_playwright
from pathlib import Path
import boards
boards.generate()
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
 page=browser.new_page()
 page.set_content(Path('../output/Storyboard-105s.html').read_text())
 page.emulate_media(media='print')
 page.evaluate('document.fonts.ready')
 print(page.evaluate("""[...document.querySelectorAll('section')].map(s=>[s.offsetHeight,Math.round(s.querySelector('footer').getBoundingClientRect().top-s.querySelector('article:last-of-type .row,.key').getBoundingClientRect().bottom)])"""))
 print(page.evaluate("""[...document.querySelectorAll('article')].map(a=>Math.round(a.getBoundingClientRect().bottom-a.querySelector('.row').getBoundingClientRect().bottom))"""))
 page.pdf(path='../output/Storyboard-105s.pdf',prefer_css_page_size=True,print_background=True)
 page.emulate_media(media='screen')
 page.set_viewport_size({'width':390,'height':844})
 print(page.evaluate('document.body.scrollWidth'))
 page.locator('#c3').scroll_into_view_if_needed(); page.evaluate("document.querySelector('#c3').scrollIntoView()")
 page.screenshot(path="mobile.png")
 page.locator('#s10 .frame').click();page.keyboard.press('ArrowRight');assert page.locator('.dinfo').inner_text().startswith('11');page.keyboard.press('Escape')
 page.locator('#note').click();page.locator('#s10 textarea').fill('test')
 with page.expect_download() as r:page.locator('#save').click()
 print(r.value.suggested_filename)
 browser.close()
