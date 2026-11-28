from PIL import Image, ImageDraw, ImageFilter
import math, os, random
random.seed(11)
out="/Users/sjkim1127/Downloads/INTERNET_NEVER_DIES_assets"
S=128; COLS,ROWS=8,4
atlas=Image.new("RGBA",(COLS*S,ROWS*S),(0,0,0,0))

def rr(d,xy,r,fill,outline=None,w=2):
    d.rounded_rectangle(xy,radius=r,fill=fill,outline=outline,width=w)

def gloss(d,xy,alpha=50):
    x0,y0,x1,y1=xy
    d.ellipse([x0,y0,x1,y0+(y1-y0)*0.6], fill=(255,255,255,alpha))

def icon_folder(d,o):
    x,y=o
    rr(d,[x+10,y+28,x+118,y+106],10,(255,210,90,255),(190,140,30,255))
    rr(d,[x+10,y+20,x+52,y+36],6,(255,225,120,255),(190,140,30,255))
    rr(d,[x+14,y+44,x+114,y+102],8,(255,230,130,255),(200,150,40,255))
    d.rectangle([x+18,y+50,x+110,y+56], fill=(255,245,180,180))

def icon_crt(d,o):
    x,y=o
    rr(d,[x+16,y+14,x+112,y+84],10,(230,230,225,255),(90,90,90,255))
    rr(d,[x+22,y+20,x+106,y+78],6,(120,210,255,255),(60,120,160,255))
    d.polygon([(x+22,y+20),(x+72,y+20),(x+22,y+58)], fill=(255,255,255,55))
    rr(d,[x+52,y+84,x+76,y+98],3,(190,190,185,255),(90,90,90,255))
    rr(d,[x+36,y+98,x+92,y+106],4,(210,210,205,255),(90,90,90,255))

def icon_computer(d,o):
    x,y=o
    rr(d,[x+8,y+22,x+64,y+74],6,(225,225,220,255),(90,90,90,255))
    rr(d,[x+13,y+27,x+59,y+69],4,(170,220,255,255),(80,130,170,255))
    rr(d,[x+28,y+74,x+44,y+90],2,(190,190,185,255))
    rr(d,[x+20,y+90,x+52,y+96],3,(210,210,205,255))
    rr(d,[x+74,y+18,x+114,y+106],8,(235,235,230,255),(100,100,100,255))
    rr(d,[x+80,y+28,x+108,y+40],3,(40,40,50,255))
    for i in range(3): rr(d,[x+80,y+48+i*10,x+108,y+54+i*10],2,(180,180,180,255))
    d.ellipse([x+100,y+92,x+108,y+100], fill=(120,255,160,255))

def icon_browser(d,o):
    x,y=o
    rr(d,[x+8,y+16,x+120,y+112],10,(245,245,250,255),(110,110,120,255))
    rr(d,[x+8,y+16,x+120,y+34],8,(120,170,255,255))
    d.rectangle([x+8,y+28,x+120,y+34], fill=(120,170,255,255))
    rr(d,[x+16,y+40,x+112,y+54],5,(255,255,255,255),(180,180,190,255))
    d.ellipse([x+42,y+60,x+86,y+104], fill=(130,210,255,255), outline=(70,140,200,255))
    d.arc([x+50,y+60,x+78,y+104], -70,250, fill=(255,255,255,180), width=2)
    d.line([x+42,y+82,x+86,y+82], fill=(255,255,255,180), width=2)

def icon_cd(d,o):
    x,y=o
    d.ellipse([x+12,y+12,x+116,y+116], fill=(225,225,235,255), outline=(160,160,170,255))
    for i,ang in enumerate(range(20,160,15)):
        col=[(255,190,210,90),(255,245,180,90),(190,255,210,90),(190,220,255,90)][i%4]
        d.arc([x+20,y+20,x+108,y+108], ang, ang+20, fill=col, width=6)
    d.ellipse([x+52,y+52,x+76,y+76], fill=(245,245,250,255), outline=(160,160,170,255))
    d.ellipse([x+60,y+60,x+68,y+68], fill=(80,80,90,255))

def icon_camera(d,o):
    x,y=o
    rr(d,[x+12,y+38,x+116,y+100],12,(235,240,250,255),(180,190,210,255))
    rr(d,[x+34,y+26,x+60,y+38],6,(235,240,250,255),(180,190,210,255))
    d.ellipse([x+44,y+48,x+84,y+88], fill=(210,230,250,255), outline=(170,190,210,255))
    d.ellipse([x+52,y+56,x+76,y+80], fill=(183,220,250,255))
    d.ellipse([x+56,y+60,x+66,y+70], fill=(255,255,255,180))
    rr(d,[x+92,y+44,x+108,y+54],3,(245,205,223,255))

def icon_phone(d,o):
    x,y=o
    rr(d,[x+36,y+10,x+92,y+118],14,(245,170,210,255),(200,120,170,255))
    rr(d,[x+42,y+24,x+86,y+82],6,(210,245,255,255))
    d.ellipse([x+58,y+92,x+70,y+104], outline=(255,255,255,200), width=2)

def icon_notepad(d,o):
    x,y=o
    rr(d,[x+24,y+14,x+104,y+114],8,(255,252,235,255),(180,170,150,255))
    rr(d,[x+14,y+14,x+30,y+114],6,(180,210,255,255))
    for i in range(7):
        yy=y+34+i*11
        d.line([x+38,yy,x+96,yy], fill=(170,210,255,255), width=1)
    d.line([x+44,y+24,x+44,y+106], fill=(255,170,190,180), width=1)

def icon_mail(d,o):
    x,y=o
    rr(d,[x+10,y+34,x+118,y+98],8,(255,250,240,255),(150,140,130,255))
    d.polygon([(x+10,y+36),(x+64,y+74),(x+118,y+36)], fill=(245,235,220,255), outline=(150,140,130,255))
    d.ellipse([x+84,y+70,x+114,y+100], fill=(183,220,250,255), outline=(120,170,210,255))
    d.text((x+93,y+78), "@", fill=(60,90,130,255))

def icon_music(d,o):
    x,y=o
    rr(d,[x+22,y+14,x+106,y+114],10,(250,245,255,255),(170,160,190,255))
    rr(d,[x+30,y+24,x+98,y+68],6,(200,230,255,255))
    d.ellipse([x+44,y+82,x+58,y+94], fill=(80,70,100,255))
    d.ellipse([x+70,y+76,x+84,y+88], fill=(80,70,100,255))
    d.line([x+58,y+88,x+58,y+58], fill=(80,70,100,255), width=3)
    d.line([x+84,y+82,x+84,y+52], fill=(80,70,100,255), width=3)
    d.line([x+58,y+58,x+84,y+52], fill=(80,70,100,255), width=3)

def icon_globe(d,o):
    x,y=o
    d.ellipse([x+16,y+16,x+112,y+112], fill=(183,220,250,255), outline=(110,170,210,255))
    d.ellipse([x+34,y+36,x+66,y+62], fill=(200,234,193,220))
    d.ellipse([x+58,y+58,x+94,y+88], fill=(200,234,193,220))
    d.arc([x+28,y+16,x+100,y+112], -90,90, fill=(255,255,255,160), width=2)
    d.line([x+16,y+64,x+112,y+64], fill=(255,255,255,140), width=2)

def icon_cursor(d,o):
    x,y=o
    pts=[(x+34,y+16),(x+34,y+98),(x+52,y+80),(x+66,y+108),(x+78,y+102),(x+64,y+74),(x+90,y+74)]
    d.polygon(pts, fill=(255,255,255,255), outline=(40,40,50,255))

def icon_smiley(d,o):
    x,y=o
    d.ellipse([x+14,y+14,x+114,y+114], fill=(255,235,140,255), outline=(230,190,60,255), width=3)
    d.ellipse([x+40,y+44,x+52,y+58], fill=(60,50,40,255))
    d.ellipse([x+76,y+44,x+88,y+58], fill=(60,50,40,255))
    d.arc([x+38,y+54,x+90,y+96], 20,160, fill=(60,50,40,255), width=5)

def icon_window(d,o):
    x,y=o
    rr(d,[x+8,y+18,x+120,y+110],8,(250,248,255,255),(150,140,170,255))
    rr(d,[x+8,y+18,x+120,y+34],6,(200,190,240,255))
    d.rectangle([x+8,y+28,x+120,y+34], fill=(200,190,240,255))
    rr(d,[x+14,y+40,x+114,y+104],4,(255,255,255,255))
    d.rectangle([x+14,y+72,x+114,y+104], fill=(183,220,250,255))
    d.ellipse([x+82,y+46,x+102,y+66], fill=(255,246,223,255))

def icon_error(d,o):
    x,y=o
    rr(d,[x+10,y+22,x+118,y+106],6,(245,245,245,255),(140,140,140,255))
    rr(d,[x+10,y+22,x+118,y+36],4,(120,160,230,255))
    d.ellipse([x+22,y+50,x+44,y+72], fill=(255,140,160,255))
    d.line([x+28,y+56,x+38,y+66], fill=(255,255,255,255), width=3)
    d.line([x+38,y+56,x+28,y+66], fill=(255,255,255,255), width=3)
    for i,w in enumerate([52,44,36]):
        d.rectangle([x+52,y+54+i*8,x+52+w,y+57+i*8], fill=(120,120,130,255))
    rr(d,[x+48,y+86,x+80,y+98],4,(235,235,235,255),(150,150,150,255))

def icon_recycle(d,o):
    x,y=o
    rr(d,[x+30,y+34,x+98,y+106],6,(235,240,245,255),(150,160,170,255))
    rr(d,[x+24,y+26,x+104,y+36],4,(220,230,240,255),(150,160,170,255))
    d.line([x+52,y+60,x+76,y+60], fill=(120,200,150,255), width=4)
    d.line([x+76,y+60,x+64,y+84], fill=(120,200,150,255), width=4)
    d.line([x+64,y+84,x+52,y+60], fill=(120,200,150,255), width=4)

# Dreamy stickers
def icon_butterfly(d,o):
    x,y=o
    # wings
    d.ellipse([x+18,y+30,x+62,y+74], fill=(245,205,223,220), outline=(220,150,190,255))
    d.ellipse([x+66,y+30,x+110,y+74], fill=(217,208,242,220), outline=(180,160,220,255))
    d.ellipse([x+28,y+66,x+60,y+100], fill=(183,220,250,200), outline=(140,190,230,255))
    d.ellipse([x+68,y+66,x+100,y+100], fill=(200,234,193,200), outline=(150,200,150,255))
    d.line([x+64,y+40,x+64,y+96], fill=(80,70,90,255), width=3)
    d.arc([x+54,y+18,x+66,y+40], 200,340, fill=(80,70,90,255), width=2)
    d.arc([x+62,y+18,x+74,y+40], 200,340, fill=(80,70,90,255), width=2)

def icon_star(d,o):
    x,y=o
    pts=[]
    for i in range(10):
        ang = math.radians(-90 + i*36)
        r = 44 if i%2==0 else 18
        pts.append((x+64+r*math.cos(ang), y+64+r*math.sin(ang)))
    d.polygon(pts, fill=(255,246,223,255), outline=(245,205,223,255))
    d.polygon([(p[0]*0.3+x*0.7+19, p[1]*0.3+y*0.7+19) for p in pts], fill=(255,255,255,90))

def icon_sparkle(d,o):
    x,y=o
    for cx,cy,r in [(64,64,34),(64,64,34)]:
        d.polygon([(cx,y+20),(cx+8,cy-8),(x+108,cy),(cx+8,cy+8),(cx,y+108),(cx-8,cy+8),(x+20,cy),(cx-8,cy-8)], fill=(255,246,223,240), outline=(217,208,242,255))
    d.ellipse([x+56,y+56,x+72,y+72], fill=(255,255,255,255))

def icon_bubble(d,o):
    x,y=o
    d.ellipse([x+18,y+18,x+110,y+110], fill=(220,240,255,55), outline=(255,255,255,200), width=3)
    d.ellipse([x+28,y+28,x+62,y+52], fill=(255,255,255,150))
    d.arc([x+24,y+24,x+104,y+104], 210,300, fill=(245,205,223,140), width=3)

def icon_orb(d,o):
    x,y=o
    for r,a in [(46,50),(36,80),(26,120)]:
        d.ellipse([x+64-r,y+64-r,x+64+r,y+64+r], fill=(235,230,255,a))
    d.ellipse([x+38,y+34,x+70,y+58], fill=(255,255,255,170))
    d.ellipse([x+18,y+18,x+110,y+110], outline=(255,255,255,200), width=2)

def icon_heart(d,o):
    x,y=o
    d.pieslice([x+18,y+28,x+64,y+74], 180,360, fill=(245,205,223,255))
    d.pieslice([x+64,y+28,x+110,y+74], 180,360, fill=(245,205,223,255))
    d.polygon([(x+18,y+52),(x+110,y+52),(x+64,y+106)], fill=(245,205,223,255))
    d.ellipse([x+30,y+38,x+52,y+56], fill=(255,255,255,100))

def icon_cloud(d,o):
    x,y=o
    for cx,cy,rx,ry,a in [(64,70,38,22,230),(42,76,24,16,220),(86,76,24,16,220),(52,60,20,14,210),(76,58,22,16,210)]:
        d.ellipse([x+cx-rx,y+cy-ry,x+cx+rx,y+cy+ry], fill=(255,255,255,a))
    d.ellipse([x+48,y+58,x+74,y+74], fill=(255,246,223,120))

def icon_flower(d,o):
    x,y=o
    for i in range(6):
        ang=math.radians(i*60)
        cx,cy=x+64+22*math.cos(ang), y+60+22*math.sin(ang)
        d.ellipse([cx-18,cy-18,cx+18,cy+18], fill=(245,205,223,235), outline=(230,180,210,255))
    d.ellipse([x+50,y+46,x+78,y+74], fill=(255,246,223,255), outline=(240,210,150,255))
    d.rectangle([x+61,y+74,x+67,y+110], fill=(200,234,193,255))

def icon_sticker_note(d,o):
    x,y=o
    pts=[(x+22,y+18),(x+96,y+18),(x+106,y+34),(x+106,y+110),(x+22,y+110)]
    d.polygon(pts, fill=(255,246,223,255), outline=(230,210,170,255))
    d.polygon([(x+96,y+18),(x+106,y+34),(x+96,y+34)], fill=(245,205,223,255), outline=(230,210,170,255))
    for i,w in enumerate([60,52,56,40]):
        d.rectangle([x+32,y+44+i*12,x+32+w,y+48+i*12], fill=(180,170,200,255))

def icon_bookmark(d,o):
    x,y=o
    rr(d,[x+34,y+14,x+94,y+114],8,(217,208,242,255),(170,150,210,255))
    d.polygon([(x+34,y+90),(x+64,y+76),(x+94,y+90),(x+94,y+114),(x+34,y+114)], fill=(255,246,223,255))
    d.ellipse([x+52,y+34,x+76,y+58], fill=(255,255,255,140))

def icon_photo(d,o):
    x,y=o
    rr(d,[x+16,y+20,x+112,y+104],6,(255,255,255,255),(200,200,210,255))
    rr(d,[x+22,y+26,x+106,y+86],2,(183,220,250,255))
    d.rectangle([x+22,y+62,x+106,y+86], fill=(200,234,193,255))
    d.ellipse([x+80,y+34,x+96,y+50], fill=(255,246,223,255))
    d.polygon([(x+22,y+86),(x+52,y+56),(x+74,y+86)], fill=(170,210,160,255))
    d.polygon([(x+58,y+86),(x+84,y+52),(x+106,y+86)], fill=(140,190,130,255))

def icon_msg(d,o):
    x,y=o
    rr(d,[x+12,y+20,x+116,y+84],14,(255,255,255,240),(200,190,220,255))
    d.polygon([(x+34,y+84),(x+46,y+84),(x+30,y+104)], fill=(255,255,255,240))
    for i,w in enumerate([68,54,60]):
        rr(d,[x+26,y+36+i*13,x+26+w,y+42+i*13],3,(217,208,242,255))

def icon_glassball(d,o):
    x,y=o
    d.ellipse([x+24,y+24,x+104,y+104], fill=(220,245,255,70), outline=(255,255,255,220))
    d.ellipse([x+36,y+36,x+92,y+92], fill=(230,245,255,60))
    d.ellipse([x+38,y+34,x+62,y+54], fill=(255,255,255,170))
    d.arc([x+30,y+30,x+98,y+98], 210,330, fill=(245,225,240,140), width=3)

def icon_cdheart(d,o):
    x,y=o
    d.ellipse([x+18,y+18,x+110,y+110], fill=(245,205,223,220), outline=(220,170,200,255))
    d.ellipse([x+48,y+46,x+80,y+78], fill=(255,246,223,255))
    d.ellipse([x+58,y+56,x+70,y+68], fill=(245,205,223,255))

def icon_tv(d,o):
    x,y=o
    rr(d,[x+14,y+18,x+114,y+92],10,(240,235,250,255),(150,140,170,255))
    rr(d,[x+20,y+24,x+108,y+86],6,(183,220,250,255))
    d.line([x+44,y+92,x+36,y+110], fill=(150,140,170,255), width=3)
    d.line([x+84,y+92,x+92,y+110], fill=(150,140,170,255), width=3)
    d.line([x+30,y+110,x+98,y+110], fill=(150,140,170,255), width=3)

def icon_moon(d,o):
    x,y=o
    d.ellipse([x+24,y+20,x+104,y+100], fill=(255,246,223,255))
    d.ellipse([x+42,y+14,x+116,y+94], fill=(0,0,0,0))
    # fake crescent by drawing bg-colored circle over - easier: draw on transparent and use mask
    # simpler: draw crescent polygon-ish
    moon=Image.new('RGBA',(S,S),(0,0,0,0))
    md=ImageDraw.Draw(moon)
    md.ellipse([24,20,104,100], fill=(255,246,223,255))
    md.ellipse([40,14,118,92], fill=(0,0,0,0))
    d._image.paste(Image.alpha_composite(Image.new('RGBA',(S,S),(0,0,0,0)), moon), (0,0))

# easier moon
def icon_moon2(d,o):
    x,y=o
    d.ellipse([x+26,y+22,x+102,y+98], fill=(255,246,223,255), outline=(240,220,180,255))
    d.ellipse([x+44,y+18,x+112,y+86], fill=(183,220,250,0)) # won't erase; skip

def icon_star2(d,o):
    x,y=o
    # sparkly 4-point
    cx,cy=x+64,y+64
    d.polygon([(cx,y+18),(cx+10,cy-10),(x+110,cy),(cx+10,cy+10),(cx,y+110),(cx-10,cy+10),(x+18,cy),(cx-10,cy-10)], fill=(255,255,255,230), outline=(217,208,242,255))
    d.ellipse([cx-10,cy-10,cx+10,cy+10], fill=(255,246,223,255))

icons=[
    icon_folder, icon_crt, icon_computer, icon_browser, icon_cd, icon_camera, icon_window, icon_mail,
    icon_music, icon_globe, icon_smiley, icon_photo, icon_butterfly, icon_star, icon_bubble, icon_orb,
    icon_heart, icon_cloud, icon_flower, icon_sticker_note, icon_sparkle, icon_msg, icon_tv, icon_recycle,
    icon_cursor, icon_error, icon_notepad, icon_phone, icon_bookmark, icon_glassball, icon_cdheart, icon_star2,
]
for i,fn in enumerate(icons):
    r,c = divmod(i,COLS)
    icon=Image.new('RGBA',(S,S),(0,0,0,0))
    dd=ImageDraw.Draw(icon)
    try:
        fn(dd,(0,0))
    except Exception as e:
        dd.rectangle([20,20,108,108], fill=(200,200,200,200))
    atlas.paste(icon,(c*S,r*S),icon)
atlas.save(os.path.join(out,'icon_atlas.png'))
print('ok', atlas.size)
