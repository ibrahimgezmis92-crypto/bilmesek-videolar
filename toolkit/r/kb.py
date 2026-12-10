import sys,os
from PIL import Image
src,key,mode=sys.argv[1],sys.argv[2],(sys.argv[3] if len(sys.argv)>3 else 'pan')
W,H,N=540,960,180
im=Image.open(src).convert('RGB');w,h=im.size
d=f'/home/claude/r/media/{key}';os.makedirs(d,exist_ok=True)
# crop box with portrait aspect, height = full height *z
for i in range(N):
    t=i/(N-1); e=t*t*(3-2*t)
    if mode=='pan':
        ch=h; cw=ch*W/H
        if cw>w: cw=w; ch=cw*H/W
        x=(w-cw)*(0.15+0.7*e); y=(h-ch)/2
    elif mode=='panr':
        ch=h; cw=ch*W/H
        if cw>w: cw=w; ch=cw*H/W
        x=(w-cw)*(0.85-0.7*e); y=(h-ch)/2
    else: # zoom in
        ch=h*(1-0.18*e); cw=ch*W/H
        if cw>w: cw=w; ch=cw*H/W
        x=(w-cw)/2; y=(h-ch)/2
    im.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((W,H),Image.LANCZOS).save(f'{d}/{i+1:04d}.jpg',quality=88)
