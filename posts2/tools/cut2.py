import sys, numpy as np
from PIL import Image
sys.path.insert(0,'/home/claude/krassen-fb-images/tools')
import compose
def prep(path):
    im=Image.open(path)
    if im.mode in('RGBA','LA','P'):
        im=im.convert('RGBA'); bg=Image.new('RGBA',im.size,(255,255,255,255)); bg.alpha_composite(im); im=bg
    im=im.convert('RGB'); a=np.asarray(im).astype(float)
    h,w,_=a.shape; k=max(8,min(h,w)//40)
    corners=np.concatenate([a[:k,:k].reshape(-1,3),a[:k,-k:].reshape(-1,3),a[-k:,:k].reshape(-1,3),a[-k:,-k:].reshape(-1,3)])
    bg=np.median(corners,axis=0)
    if bg.min()<252:  # nen xam nhat: can bang ve trang
        a=np.clip(a*(255.0/np.maximum(bg,1))*1.01,0,255)
    return Image.fromarray(a.astype(np.uint8))
def cut(path):
    p='/tmp/_prep.png'; prep(path).save(p); return compose.cut(p)
if __name__=='__main__':
    import glob,os
    os.makedirs('cut',exist_ok=True)
    for f in sorted(glob.glob('src/*/*_[12].*')):
        n=os.path.splitext(os.path.basename(f))[0]
        try:
            c=cut(f); c.save(f'cut/{n}.png'); print(n,c.size)
        except Exception as e: print('ERR',n,e)
