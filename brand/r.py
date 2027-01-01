import base64
from playwright.sync_api import sync_playwright
f=base64.b64encode(open('package/files/lilita-one-latin-400-normal.woff2','rb').read()).decode()
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,w,h in(('profile',1000,1000),('banner',2560,580)):
        pg=b.new_page(viewport={'width':w,'height':h})
        pg.set_content(f"<style>@font-face{{font-family:'Lilita One';src:url(data:font/woff2;base64,{f})}}body{{margin:0}}svg{{display:block;width:{w}px;height:{h}px}}</style>"+open(n+'.svg').read())
        pg.evaluate("document.fonts.ready");pg.wait_for_timeout(500);pg.screenshot(path=n+'.png')
from PIL import Image
a=Image.open('banner.png').convert('RGB').resize((1400,317));b=Image.open('profile.png').convert('RGB').resize((500,500))
c=Image.new('RGB',(1400,825),'white');c.paste(a,(0,0));c.paste(b,(0,325));c.paste(b.resize((100,100)),(700,400));c.save('sheet.png')
