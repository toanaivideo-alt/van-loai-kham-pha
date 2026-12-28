from anh import *
from PIL import ImageFont
K={'nu':('Nha_tham_hiem_nu','Nhà thám hiểm nữ',[('Đứng',('dung',.1,.5,.06,3.8,.87)),('Khuôn mặt',('dung',.1,.3,.03,.95,1.5)),('Đang chạy',('chay',.3,1.05,.08,4.0,.85)),('Bơi',('boi',.4,1.2,.25,4.2,.85))]),
'soi':('Soi','Sói xám',[('Đứng',('Idle',.1,.75,.1,3.1,.5)),('Cận đầu',('Idle',.1,.55,.05,1.35,.84,0,.6)),('Đang chạy',('Gallop',.3,1.3,.08,3.7,.5)),('Tấn công',('Attack',.5,.9,.1,3.3,.5))]),
'huou':('Huou','Hoẵng (hươu)',[('Đứng',('Idle',.1,.75,.08,3.9,.75)),('Cận đầu',('Idle',.1,.65,.03,1.5,1.27,0,.5)),('Đang chạy',('Gallop',.3,1.3,.08,4.6,.72)),('Ăn cỏ',('Eating',.5,.9,.1,4,.65))]),
'koi':('Ca_Koi','Cá Koi',[('Bơi thường',('Swimming_Normal',.1,1.15,.3,2.6,.32)),('Cận đầu',('Swimming_Normal',.1,.75,.12,1.3,.25,0,.22)),('Bơi nhanh',('Swimming_Fast',.3,1.5,.35,2.6,.32)),('Nhìn từ trên',('Swimming_Fast',.7,.9,1.0,2.7,.3))]),
'trex':('T-rex','T-rex',[('Đứng',('Idle',.1,.85,.06,7.2,1.1)),('Cận đầu',('Idle',.1,.8,.04,2.9,1.72,0,1.2)),('Đang chạy',('Run',.3,1.2,.06,7.6,1.1)),('Tấn công',('Attack',.45,.8,.06,7.2,1.15))])}
if __name__=='__main__':
    ks=sys.argv[1:] or list(K);w,h=640,520;f=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
    R={b:run(b,[(k,0,[a for _,a in K[k][2]]) for k in ks],w,h) for b in('goc','moi')};os_=__import__('os');os_.makedirs('ra',exist_ok=True)
    for n,k in enumerate(ks):
        im=Image.new('RGB',(w*4+60,h*2+110),'#f3f5ef');d=ImageDraw.Draw(im);d.text((60,14),K[k][1],font=f(34),fill='#17352f')
        for c,(t,_) in enumerate(K[k][2]):d.text((60+c*w+12,68),t,font=f(24),fill='#17352f')
        for r,(b,t) in enumerate((('goc','TRƯỚC'),('moi','SAU'))):
            for c in range(4):im.paste(R[b][n*4+c],(60+c*w,104+r*h))
            q=Image.new('RGB',(h,52),'#17352f' if r else '#7a8a82');ImageDraw.Draw(q).text((h//2,26),t,font=f(28),fill='white',anchor='mm');im.paste(q.rotate(90,expand=True),(4,104+r*h))
        im.save(f'ra/{n+1}_{K[k][0]}.jpg',quality=88)
