import sys;from anh import *
def dau(L,out,cot=5,b='moi'):
    """L: (đường dẫn, dt, t, yaw, el, khoảng cách theo cỡ) ; ngắm vào xương Head"""
    ims=[];H.B=b
    with sync_playwright() as p:
        br=p.chromium.launch(args=['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);pg=br.new_page(viewport={'width':480,'height':400});pg.on('pageerror',lambda e:print('LỖI',str(e)[:300]))
        pg.goto(f'http://127.0.0.1:{sv.server_address[1]}/xem.html?b={b}&w=480&h=400');pg.wait_for_function('window.xong',timeout=60000)
        for path,dt,t,yaw,el,d,ng in L:
            pg.evaluate(f"nap('{path}','{'y' if ng else 'max'}',{1.7 if ng else 1.6},0)");pg.evaluate('a=>chup(...a)',[dt,t,yaw,el,4,.6]);h=pg.evaluate("dauxuong()");pg.evaluate('a=>chup(...a)',[dt,t,yaw,el,d,h[1]+(.06 if ng else 0),h[0],h[2]]);ims.append(Image.open(io.BytesIO(pg.locator('#c').screenshot())).convert('RGB'))
        br.close()
    ghep(ims,cot,out)
