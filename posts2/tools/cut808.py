import numpy as np
from PIL import Image
from scipy import ndimage as ndi
def cut_edge(path, hole_min=15000, thr=253):
    im=Image.open(path).convert('RGB'); im.thumbnail((1100,1100))
    a=np.asarray(im).astype(float); mn=a.min(2); g=a.mean(2)
    gm=np.hypot(ndi.sobel(ndi.gaussian_filter(g,1.2),0),ndi.sobel(ndi.gaussian_filter(g,1.2),1))
    cand=(mn>=thr)&(gm<6)
    lab,k=ndi.label(cand); h,w=cand.shape
    border=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
    bg=np.isin(lab,list(border))
    sizes=ndi.sum(cand,lab,range(1,k+1)); means=ndi.mean(mn,lab,range(1,k+1))
    holes=[i+1 for i,(s,m) in enumerate(zip(sizes,means)) if (i+1) not in border and s>hole_min and m>=254.3]
    bg|=np.isin(lab,holes)
    fg=~bg; fg=ndi.binary_opening(fg,iterations=2)
    l2,k2=ndi.label(fg); s2=ndi.sum(fg,l2,range(1,k2+1)); fg=l2==(1+int(np.argmax(s2)))
    fg=ndi.binary_erosion(fg,iterations=2)
    alpha=ndi.gaussian_filter(fg.astype(float),1.0)
    ys,xs=np.where(fg)
    rgba=np.dstack([a,alpha*255]).astype(np.uint8)[max(0,ys.min()-6):ys.max()+7,max(0,xs.min()-6):xs.max()+7]
    return Image.fromarray(rgba,'RGBA'), len(holes)
if __name__=='__main__':
    for n in ('KS808_1','KS808_2'):
        im,nh=cut_edge(f'src/KS808/{n}.png'); im.save(f'cut/{n}.png'); print(n,im.size,'holes',nh)
    from PIL import Image as I
    m=I.new('RGB',(1800,1000),(200,215,230))
    for i,n in enumerate(('KS808_1','KS808_2')):
        im=I.open(f'cut/{n}.png'); im.thumbnail((880,980)); m.paste(im,(i*900+10,10),im)
    m.save('chk808.jpg',quality=88)

def peel(im, thr=250, it=40):
    a=np.asarray(im).astype(float); rgb=a[...,:3]; fg=a[...,3]>127; mn=rgb.min(2)
    for _ in range(it):
        b=fg&~ndi.binary_erosion(fg); rm=b&(mn>=thr)
        if not rm.any(): break
        fg&=~rm
    fg=ndi.binary_opening(fg,iterations=2); fg=ndi.binary_erosion(fg,iterations=1)
    al=ndi.gaussian_filter(fg.astype(float),1.0)*255
    return Image.fromarray(np.dstack([rgb,al]).astype(np.uint8),'RGBA')
