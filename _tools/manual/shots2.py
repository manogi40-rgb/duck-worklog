import asyncio
from playwright.async_api import async_playwright
from shot import page_for
from shots import clip,tab,hide
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking','--disable-component-update'])
        pg=await page_for(b); await hide(pg)
        # 분동 전 사료통 배분
        await tab(pg,'input')
        await pg.fill('#dateIn','2026-11-14'); await pg.dispatch_event('#dateIn','change'); await pg.wait_for_timeout(800)
        await pg.fill('#fqIn','4000'); await pg.dispatch_event('#fqIn','input'); await pg.wait_for_timeout(300)
        r=await pg.query_selector('input[name="fts"][value="crumble"]')
        if r: await r.check(); await pg.wait_for_timeout(300)
        await pg.fill('.frem[data-h="1"]','300'); await pg.dispatch_event('.frem[data-h="1"]','input'); await pg.wait_for_timeout(500)
        await clip(pg,'26_penfeed',['#fcard'])
        await pg.fill('#fqIn',''); await pg.dispatch_event('#fqIn','input')
        await pg.click('[data-act="today"]'); await pg.wait_for_timeout(500)
        # 기록 - 동별
        await tab(pg,'log')
        await pg.click('[data-filter="2"]'); await pg.wait_for_timeout(500)
        await clip(pg,'31_log_h',['#pane-log'],4)
        await pg.click('[data-filter="all"]'); await pg.wait_for_timeout(300)
        # 통계
        await tab(pg,'graph')
        bb=await pg.locator('#ghit').bounding_box(); print('ghit',bb)
        await pg.locator('#ghit').scroll_into_view_if_needed()
        bb=await pg.locator('#ghit').bounding_box()
        await pg.mouse.move(bb['x']+bb['width']*0.62,bb['y']+bb['height']*0.4); await pg.mouse.down(); await pg.mouse.up(); await pg.wait_for_timeout(600)
        await clip(pg,'52_gday',['#gday'])
        await clip(pg,'53_ev',['#evCard'])
        await clip(pg,'56_ai',['#aiCard'])
        await pg.click('[data-gp="rot"]'); await pg.wait_for_timeout(600)
        await clip(pg,'54_rot',['#gwrap'])
        await pg.click('[data-gmode="cycle"]'); await pg.wait_for_timeout(800)
        for cid in ['20270108_0','20260910_15000','20260715_14500']:
            await pg.click('[data-gcy="%s"]'%cid); await pg.wait_for_timeout(700)
        await pg.wait_for_timeout(800)
        await clip(pg,'55_cmp',['.legend','#gwrap'])
        await pg.click('[data-gmode="house"]'); await pg.wait_for_timeout(500)
        # 동별 사료 정산(마리당 사료를 고르면 나온다)
        await pg.evaluate('''()=>{var d=document.querySelector('#pane-graph details');if(d)d.open=true;document.querySelector('[data-gmet="fpp"],[data-gm="fpp"],[data-met="fpp"]').click();}'''); await pg.wait_for_timeout(600)
        await clip(pg,'57_fstl',['.fstl'])
        # 엑셀
        await tab(pg,'home')
        await pg.click('[data-act="xl-open"][data-cid="20261112_15000"]'); await pg.wait_for_timeout(500)
        await clip(pg,'14_excel',['#bkBox'])
        await pg.click('[data-act="xl-close"]'); await pg.wait_for_timeout(300)
        # 출하한 입식 정산
        await pg.evaluate("()=>{var b=[].slice.call(document.querySelectorAll('#pane-home button')).filter(x=>/더 보기/.test(x.textContent))[0];if(b)b.click();}"); await pg.wait_for_timeout(300)
        await pg.click('[data-act="open"][data-cid="20260910_15000"]'); await pg.wait_for_timeout(800)
        await tab(pg,'settle'); await pg.wait_for_timeout(800)
        await pg.screenshot(path='/tmp/settle_full.png',full_page=True)
        secs=await pg.query_selector_all('#pane-settle section.card')
        print('settle cards',len(secs))
        for i in range(len(secs)):
            await clip(pg,'6%d_settle'%i,['#pane-settle section.card:nth-of-type(%d)'%(i+1)])
        # 입식 예정
        await tab(pg,'home')
        await pg.click('[data-act="open"][data-cid="20270108_0"]'); await pg.wait_for_timeout(800)
        await tab(pg,'input')
        await clip(pg,'15_plan',['header.top','#pane-input .state'])
        await b.close()
        # 직원 화면
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking','--disable-component-update'])
        pg=await page_for(b,email='staff@example.com')
        await clip(pg,'02_tabs_staff',['nav.tabs'],4)
        await b.close()
asyncio.run(main())
