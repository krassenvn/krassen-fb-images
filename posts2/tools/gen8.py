import os, sys, base64, io
from PIL import Image
sys.path.insert(0,'/home/claude/work')
from specs import D
PAL=[('#f3f7fb','#dbe9f6','#1f5f99'),('#fbf6ef','#f3e1c8','#9a5b1c'),('#f2f8f5','#d3ecdf','#1f7a55'),
     ('#f7f4fb','#e4dbf3','#5b3f97'),('#fbf3f3','#f4d9d6','#a23b3b'),('#f1f7f8','#cfe8ec','#1d6f7d')]
def pair_img(code, area_w, area_h, gap=36):
    ims=[Image.open(f'cut/{code}_{i}.png') for i in (1,2) if os.path.exists(f'cut/{code}_{i}.png')]
    best=None
    for mode in ('row','col'):
        if mode=='row':
            H=1000; r=[im.resize((max(1,int(im.width*H/im.height)),H)) for im in ims]
            W=sum(i.width for i in r)+gap*(len(r)-1); s=min(area_w/W,area_h/H)
        else:
            Wc=1000; r=[im.resize((Wc,max(1,int(im.height*Wc/im.width)))) for im in ims]
            Hh=sum(i.height for i in r)+gap*(len(r)-1); s=min(area_w/Wc,area_h/Hh)
        if best is None or s>best[0]: best=(s,mode,r)
    s,mode,r=best
    if mode=='row':
        W=sum(i.width for i in r)+gap*(len(r)-1); cv=Image.new('RGBA',(W,1000),(0,0,0,0)); x=0
        for im in r: cv.alpha_composite(im,(x,(1000-im.height)//2)); x+=im.width+gap
    else:
        Hh=sum(i.height for i in r)+gap*(len(r)-1); cv=Image.new('RGBA',(1000,Hh),(0,0,0,0)); y=0
        for im in r: cv.alpha_composite(im,((1000-im.width)//2,y)); y+=im.height+gap
    cv=cv.resize((int(cv.width*s),int(cv.height*s)),Image.LANCZOS)
    b=io.BytesIO(); cv.save(b,'PNG'); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
LOGO='data:image/jpeg;base64,'+base64.b64encode(open('logo.jpg','rb').read()).decode()
FONT="font-family:'DejaVu Sans',sans-serif"
def specs3(d):
    code,t1,t2,size,adj,s2,bh=d
    out=[(size,adj),s2]
    out.append(('Bảo hành',bh) if bh else ('Nhựa PP','nguyên sinh, không ố màu'))
    return out
def html_a(d,i):
    bg,acc_l,acc=PAL[i%len(PAL)]; code,t1,t2=d[:3]; img=pair_img(code,960,640)
    sp=''.join(f'<div class="s"><b>{a}</b><span>{b}</span></div>' for a,b in specs3(d))
    return f'''<html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:{bg};{FONT};position:relative;overflow:hidden;color:#24303c}}
.blob{{position:absolute;width:1100px;height:1100px;border-radius:50%;background:radial-gradient(circle,{acc_l} 0%,{bg} 68%);left:-10px;top:250px}}
.top{{position:absolute;top:54px;left:64px;right:64px;display:flex;justify-content:space-between;align-items:center}}
.logo{{height:74px;mix-blend-mode:multiply}}.code{{font-size:34px;font-weight:bold;color:{acc};letter-spacing:2px;border-bottom:4px solid {acc};padding-bottom:6px}}
h1{{position:absolute;top:168px;left:64px;right:64px;font-family:'DejaVu Serif',serif;font-size:66px;line-height:1.14;font-weight:bold}}
h1 em{{font-style:italic;color:{acc};font-weight:normal}}
.img{{position:absolute;left:0;right:0;top:350px;height:640px;display:flex;align-items:center;justify-content:center}}
.specs{{position:absolute;left:64px;right:64px;top:1030px;display:flex}}.s{{flex:1;padding:0 18px;border-left:2px solid {acc_l}}}.s:first-child{{border-left:none;padding-left:0}}
.s b{{display:block;font-size:38px;color:{acc}}}.s span{{font-size:25px;color:#4a5560}}
.cta{{position:absolute;left:64px;right:64px;bottom:62px;font-size:30px;font-weight:bold;color:#fff;background:{acc};border-radius:40px;text-align:center;padding:20px}}
</style></head><body><div class="blob"></div><div class="top"><img class="logo" src="{LOGO}"><div class="code">MÃ {code}</div></div>
<h1>{t1}<br><em>{t2}</em></h1><div class="img"><img src="{img}"></div><div class="specs">{sp}</div>
<div class="cta">Nhắn tin để được tư vấn chi tiết</div></body></html>'''
def html_b(d,i):
    bg,acc_l,acc=PAL[(i+3)%len(PAL)]; code,t1,t2=d[:3]; img=pair_img(code,980,700)
    sp=''.join(f'<li><i>✔</i><b>{a}</b> {b}</li>' for a,b in specs3(d))
    return f'''<html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:linear-gradient(180deg,#ffffff 0%,{bg} 55%,{acc_l} 100%);{FONT};position:relative;overflow:hidden;color:#24303c}}
.ghost{{position:absolute;top:40px;right:-20px;font-size:190px;font-weight:bold;color:{acc_l};opacity:.45;letter-spacing:-4px}}
.logo{{position:absolute;top:50px;left:56px;height:70px;mix-blend-mode:multiply}}
.img{{position:absolute;left:0;right:0;top:150px;height:700px;display:flex;align-items:center;justify-content:center}}
.box{{position:absolute;left:64px;right:64px;top:885px}}
.tag{{display:inline-block;font-size:26px;font-weight:bold;color:#fff;background:{acc};padding:8px 22px;border-radius:8px;letter-spacing:1px}}
h1{{font-size:47px;line-height:1.15;margin:16px 0 18px;font-weight:bold}}h1 span{{color:{acc}}}
ul{{list-style:none}}li{{font-size:28px;margin:8px 0;color:#3a4550}}li i{{font-style:normal;color:{acc};margin-right:12px}}li b{{color:#1e2a35}}
.cta{{position:absolute;left:64px;bottom:56px;font-size:29px;font-weight:bold;color:{acc}}}
</style></head><body><div class="ghost">{code}</div><img class="logo" src="{LOGO}"><div class="img"><img src="{img}"></div>
<div class="box"><div class="tag">MÃ {code}</div><h1>{t1} <span>{t2}</span></h1><ul>{sp}</ul></div>
<div class="cta">📩 Nhắn tin để được tư vấn chi tiết</div></body></html>'''
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    only=sys.argv[1:]
    os.makedirs('out',exist_ok=True); os.makedirs('html',exist_ok=True)
    with sync_playwright() as pw:
        b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
        for i,d in enumerate(D):
            if only and d[0] not in only: continue
            for tag,fn in (('_a',html_a),('_b',html_b)):
                p=f'html/{d[0]}{tag}.html'; open(p,'w').write(fn(d,i))
                pg.goto('file://'+os.path.abspath(p)); pg.wait_for_timeout(200)
                pg.screenshot(path=f'out/{d[0]}{tag}.jpg',type='jpeg',quality=90)
        b.close()
    print('done')
