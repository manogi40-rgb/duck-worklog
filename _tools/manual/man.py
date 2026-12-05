import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking'])
        pg=await b.new_page(viewport={'width':1100,'height':900})
        await pg.goto('file:///home/claude/duck-worklog/_manual/index.html'); await pg.wait_for_timeout(800)
        await pg.screenshot(path='/tmp/m_desk.png',full_page=True)
        await pg.pdf(path='/tmp/manual.pdf',format='A4',print_background=True,margin={'top':'12mm','bottom':'12mm','left':'12mm','right':'12mm'})
        pg2=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=1)
        await pg2.goto('file:///home/claude/duck-worklog/_manual/index.html'); await pg2.wait_for_timeout(800)
        await pg2.screenshot(path='/tmp/m_mob.png',full_page=True)
        # 앱 하단 링크 확인
        await b.close()
asyncio.run(main())
