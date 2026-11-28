from PIL import Image, ImageDraw, ImageFilter
import math, random, os
random.seed(3)
out = "/Users/sjkim1127/Downloads/INTERNET_NEVER_DIES_assets"
os.makedirs(out, exist_ok=True)
W,H=1280,720

def lerp(a,b,t): return tuple(int(a[i]*(1-t)+b[i]*t) for i in range(3))

def grad(top,bot,accent=None):
    img = Image.new('RGBA',(W,H),(0,0,0,255))
    px = img.load()
    for y in range(H):
        t=y/(H-1)
        c = lerp(top,bot,t)
        for x in range(W):
            px[x,y]=(c[0],c[1],c[2],255)
    d = ImageDraw.Draw(img)
    # soft clouds
    for _ in range(8):
        cx,cy = random.randint(-100,W+100), random.randint(40,260)
        for r,a in [(180,18),(130,22),(90,26)]:
            col = (255,255,255,a)
            d.ellipse([cx-r,cy-r*0.5,cx+r,cy+r*0.5], fill=col)
    # sparkles
    for _ in range(60):
        x,y=random.randint(0,W-1),random.randint(0,H-1)
        r=random.randint(1,3)
        c=(255,255,255,random.randint(60,160))
        d.ellipse([x-r,y-r,x+r,y+r], fill=c)
    if accent:
        for _ in range(30):
            x,y=random.randint(0,W-1),random.randint(0,H-1)
            r=random.randint(2,18)
            d.ellipse([x-r,y-r,x+r,y+r], outline=accent+(40,), width=1)
    return img.filter(ImageFilter.GaussianBlur(0.5))

# Nostalgia/Memory - dreamy sky
grad((183,220,250),(255,246,223),(217,208,242)).save(os.path.join(out,'bg_memory.png'))
# Overload - denser pastel
grad((217,208,242),(245,205,223),(183,220,250)).save(os.path.join(out,'bg_overload.png'))
# Collapse - dark but still aesthetic
grad((45,30,60),(23,24,39),(245,205,223)).save(os.path.join(out,'bg_collapse.png'))
# Rebirth - fresh dawn
grad((200,234,193),(255,246,223),(183,220,250)).save(os.path.join(out,'bg_rebirth.png'))
# Keep old names for compatibility
for src,dst in [('bg_memory.png','bg_win98.png'),('bg_overload.png','bg_xp.png'),('bg_memory.png','bg_gray.png'),('bg_rebirth.png','bg_sky.png'),('bg_collapse.png','bg_void.png')]:
    Image.open(os.path.join(out,src)).save(os.path.join(out,dst))
print('ok')
