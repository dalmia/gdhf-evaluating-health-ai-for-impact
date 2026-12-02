from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.goto('file:///home/claude/build/index-af.html'); pg.wait_for_timeout(12000)
    pg.emulate_media(media='print')
    js='''() => { const t=[...document.querySelectorAll('*')].map(e=>e.shadowRoot?e.shadowRoot.textContent:'').join('')+document.body.innerText;
       const all=document.documentElement.textContent; return document.body.textContent.includes('booked for 6 am') && document.body.textContent.includes('"Airport", "time": "6:00 AM"}') }'''
    for f in pg.frames:
        try:
            if f.evaluate("() => !!document.querySelector('section')"): fr=f; break
        except Exception: pass
    fr.evaluate("() => { const s=document.createElement('style'); s.textContent='#play-deck{display:none!important}'; document.head.appendChild(s); }")
    for i in range(200):
        txt=fr.evaluate("() => document.body.textContent")
        if '6 am' in txt and 'AM"}' in txt and '28}' in txt: break
        pg.wait_for_timeout(100)
    print('ready', i)
    pg.pdf(path='/tmp/deck.pdf', width='1920px', height='1080px', print_background=True, prefer_css_page_size=True)
    b.close()
