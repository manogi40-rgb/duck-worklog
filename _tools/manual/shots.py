import asyncio,sys
from playwright.async_api import async_playwright
from shot import page_for
OUT='/home/claude/shots/'
HIDE="nav.tabs,.signout,.toast{display:none!important}"
async def clip(pg,name,sels,pad=8):
    r=await pg.evaluate('''(sels)=>{var a=null;sels.forEach(s=>{document.querySelectorAll(s).forEach(e=>{if(!e.getClientRects().length)return;var b=e.getBoundingClientRect();if(!b.width)return;var x={l:b.left,t:b.top+scrollY,r:b.right,b:b.bottom+scrollY};
      a=a?{l:Math.min(a.l,x.l),t:Math.min(a.t,x.t),r:Math.max(a.r,x.r),b:Math.max(a.b,x.b)}:x;});});return a;}''',sels)
    if not r: print('MISSING',name,sels); return
    await pg.screenshot(path=OUT+name+'.png',full_page=True,clip={'x':0,'y':max(0,r['t']-pad),'width':390,'height':r['b']-r['t']+2*pad})
    print('ok',name)
async def tab(pg,t):
    await pg.evaluate('t=>document.querySelector(\'.tab[data-tab="\'+t+\'"]\').click()',t); await pg.wait_for_timeout(800)
async def hide(pg): await pg.add_style_tag(content=HIDE)
async def main(only=None):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-networking','--disable-component-update'])
        pg=await page_for(b)
        # 하단 메뉴
        await clip(pg,'00_tabs',['nav.tabs'],4)
        await clip(pg,'01_header',['header.top'],6)
        await hide(pg)
        # 입식
        await tab(pg,'home')
        await clip(pg,'10_cyclist',['section.card:has(#cycList)'])
        await pg.click('[data-act="form-toggle"]'); await pg.wait_for_timeout(300)
        await pg.fill('#nDate','2027-01-08'); await pg.dispatch_event('#nDate','change')
        await pg.fill('#nTotal','15000'); await pg.dispatch_event('#nTotal','input'); await pg.wait_for_timeout(300)
        await clip(pg,'11_newform',['#homeForm'])
        await pg.click('[data-act="form-toggle"]'); await pg.wait_for_timeout(200)
        await clip(pg,'12_shipbk',['#autoBk'])
        await pg.click('[data-act="sup-open"]'); await pg.wait_for_timeout(600)
        await pg.screenshot(path=OUT+'16_sup.png')
        await pg.click('[data-act="sup-toggle"][data-sid="s4"]'); await pg.wait_for_timeout(300)
        await clip(pg,'20_mach',['.supitem:has(.suphist)'])
        await pg.click('[data-act="sup-log"][data-k="svc"][data-sid="s4"]'); await pg.fill('#slTitle','엔진오일 교환'); await pg.select_option('#slPartSel','오일 필터'); await pg.fill('#slHr','2600'); await pg.wait_for_timeout(200)
        await clip(pg,'21_machsvc',['.supitem:has(#slTitle)'])
        await pg.click('[data-act="sup-cancel"]'); await pg.wait_for_timeout(200)
        await pg.click('[data-act="sup-use"][data-sid="s1"]'); await pg.fill('#suQty','2'); await pg.fill('#suMemo','1동 조명 교체'); await pg.wait_for_timeout(200)
        await clip(pg,'17_supuse',['.supitem:has(#suQty)'])
        await pg.click('[data-act="sup-cancel"]'); await pg.wait_for_timeout(300)
        await clip(pg,'18_suphist',['.supitem:has(.suphist)'])
        await pg.click('[data-act="sup-new"]'); await pg.wait_for_timeout(200)
        await clip(pg,'19_supnew',['.supform'])
        await pg.click('[data-act="sup-close"]'); await pg.wait_for_timeout(200)
        await clip(pg,'13_usage',['#usageBox'])
        # 입력
        await tab(pg,'input')
        await clip(pg,'20_datebar',['.datebar','#envBar'])
        await clip(pg,'21_todo',['.todowrap'])
        await clip(pg,'22_sum',['#sumline','.hjump'])
        await clip(pg,'24_house',['section.house[data-h="2"]'])
        await pg.fill('#dateIn','2026-12-04'); await pg.dispatch_event('#dateIn','change'); await pg.wait_for_timeout(600)
        await pg.fill('#fqIn','13700'); await pg.dispatch_event('#fqIn','input'); await pg.wait_for_timeout(300)
        r=await pg.query_selector('input[name="fts"][value="late"]')
        if r: await r.check(); await pg.wait_for_timeout(300)
        await clip(pg,'23_feed',['#fcard'])
        await pg.fill('#fqIn',''); await pg.dispatch_event('#fqIn','input')
        await clip(pg,'27a_med',['#mcard'])
        await pg.click('[data-act="md-open"]'); await pg.wait_for_timeout(200)
        await pg.fill('#mdIn','전해질 2kg (음수)'); await pg.check('.mdh[value="2"]'); await pg.check('.mdh[value="3"]')
        await clip(pg,'27_med',['#mcard'])
        await pg.fill('#mdIn',''); await pg.uncheck('.mdh[value="2"]'); await pg.uncheck('.mdh[value="3"]')
        # 분동 날
        await pg.fill('#dateIn','2026-11-26'); await pg.dispatch_event('#dateIn','change'); await pg.wait_for_timeout(800)
        await pg.fill('.mvrin[data-p="1"]','1000'); await pg.click('[data-act="mvr-ok"][data-p="1"]'); await pg.wait_for_timeout(800)
        await clip(pg,'25_mvbar',['#mvbar'])
        await pg.fill('#dateIn','2026-11-14'); await pg.dispatch_event('#dateIn','change'); await pg.wait_for_timeout(800)
        await clip(pg,'26_penfeed',['#fcard'])
        await pg.click('[data-act="today"]'); await pg.wait_for_timeout(500)
        # 기록
        await tab(pg,'log')
        await pg.set_viewport_size({'width':390,'height':844})
        await clip(pg,'30_log',['#pane-log'],4)
        # 집계
        await tab(pg,'avg')
        await clip(pg,'40_kpi',['#pane-avg section.card:nth-of-type(1)'])
        await clip(pg,'41_house',['#houseTbl'])
        await clip(pg,'42_week',['#weekTbl'])
        # 통계
        await tab(pg,'graph')
        await clip(pg,'50_gctl',['.gctl'])
        await clip(pg,'51_graph',['#gwrap'])
        await b.close()
if __name__=="__main__": asyncio.run(main())
