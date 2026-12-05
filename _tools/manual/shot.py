import json,sys,asyncio
from playwright.async_api import async_playwright
SEED=open('/home/claude/duck-worklog/_tools/manual/seed.json').read()
MOCK=open('/home/claude/duck-worklog/_tools/manual/mock.js').read()
APP='file:///home/claude/duck-worklog/index.html'
async def page_for(b,email='ma.nogi40@gmail.com',h=844):
    ctx=await b.new_context(viewport={'width':390,'height':h},device_scale_factor=2,locale='ko-KR',timezone_id='Asia/Seoul',has_touch=True,is_mobile=True)
    pg=await ctx.new_page()
    await ctx.add_init_script("window.__EMAIL=%s;window.__store=%s;(function(){var k=new Date().toLocaleDateString('en-CA',{timeZone:'America/Los_Angeles'});window.__store.usage[k]=window.__store.usage.__TODAY__;})();"%(json.dumps(email),SEED))
    async def route(r):
        u=r.request.url
        if 'firebase-app-compat' in u: await r.fulfill(body=MOCK,content_type='text/javascript')
        elif u.startswith('file:'): await r.continue_()
        elif 'gstatic' in u: await r.fulfill(body='',content_type='text/javascript')
        else: await r.abort()
    await pg.route('**/*',route)
    pg.on('pageerror',lambda e:print('PAGEERR',e))
    await pg.goto(APP); await pg.wait_for_timeout(1500)
    return pg
