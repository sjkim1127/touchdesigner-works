from PIL import Image, ImageDraw, ImageFont
import os, math, random

random.seed(7)
out = "/Users/sjkim1127/Downloads/INTERNET_NEVER_DIES_assets"
os.makedirs(out, exist_ok=True)
S = 128  # icon size
COLS, ROWS = 6, 4
atlas = Image.new("RGBA", (COLS*S, ROWS*S), (0,0,0,0))

def px(draw, xy, fill):
    draw.rectangle([xy[0],xy[1],xy[0],xy[1]], fill=fill)

def pixel_rect(draw, box, fill, outline=None):
    draw.rectangle(box, fill=fill, outline=outline)

def draw_folder(d, o):
    x,y=o
    # back
    d.rectangle([x+10,y+30,x+118,y+105], fill=(255,200,60,255), outline=(180,120,20,255))
    # tab
    d.rectangle([x+10,y+22,x+55,y+34], fill=(255,210,80,255), outline=(180,120,20,255))
    # front
    d.polygon([(x+10,y+40),(x+118,y+40),(x+114,y+105),(x+14,y+105)], fill=(255,220,90,255), outline=(180,120,20,255))
    # highlight
    d.rectangle([x+14,y+44,x+110,y+48], fill=(255,240,160,255))

def draw_crt(d,o):
    x,y=o
    d.rectangle([x+18,y+18,x+110,y+85], fill=(210,210,200,255), outline=(80,80,80,255))
    d.rectangle([x+24,y+24,x+104,y+79], fill=(40,120,140,255))
    # screen glare
    d.polygon([(x+24,y+24),(x+70,y+24),(x+24,y+60)], fill=(120,200,220,80))
    # stand
    d.rectangle([x+52,y+85,x+76,y+98], fill=(170,170,160,255), outline=(80,80,80,255))
    d.rectangle([x+38,y+98,x+90,y+106], fill=(190,190,180,255), outline=(80,80,80,255))
    # buttons
    for i in range(3):
        d.rectangle([x+82+i*8,y+80,x+86+i*8,y+83], fill=(120,120,120,255))

def draw_computer(d,o):
    x,y=o
    # tower
    d.rectangle([x+72,y+20,x+112,y+105], fill=(225,225,215,255), outline=(90,90,90,255))
    d.rectangle([x+78,y+30,x+106,y+40], fill=(40,40,40,255))
    d.rectangle([x+78,y+46,x+106,y+50], fill=(180,180,180,255))
    d.rectangle([x+78,y+54,x+106,y+58], fill=(180,180,180,255))
    d.ellipse([x+98,y+90,x+106,y+98], fill=(60,180,80,255))
    # monitor
    d.rectangle([x+8,y+25,x+68,y+75], fill=(210,210,200,255), outline=(80,80,80,255))
    d.rectangle([x+13,y+30,x+63,y+70], fill=(80,150,220,255))
    d.rectangle([x+30,y+75,x+46,y+88], fill=(170,170,160,255))
    d.rectangle([x+22,y+88,x+54,y+94], fill=(190,190,180,255))

def draw_browser(d,o):
    x,y=o
    d.rectangle([x+8,y+18,x+120,y+110], fill=(235,235,235,255), outline=(90,90,90,255))
    # title bar
    d.rectangle([x+8,y+18,x+120,y+34], fill=(30,80,170,255))
    d.rectangle([x+102,y+21,x+116,y+31], fill=(220,70,70,255))
    # address
    d.rectangle([x+14,y+38,x+114,y+50], fill=(255,255,255,255), outline=(150,150,150,255))
    # globe
    d.ellipse([x+36,y+56,x+92,y+104], fill=(80,170,240,255), outline=(30,80,140,255))
    d.arc([x+36,y+56,x+92,y+104], 0,360, fill=(255,255,255,180), width=2)
    d.arc([x+46,y+56,x+82,y+104], -60,240, fill=(255,255,255,180), width=2)
    d.line([x+36,y+80,x+92,y+80], fill=(255,255,255,180), width=2)

def draw_cd(d,o):
    x,y=o
    # disc
    bbox=[x+14,y+14,x+114,y+114]
    d.ellipse(bbox, fill=(210,210,220,255), outline=(140,140,150,255))
    # rainbow sheen
    for i,r in enumerate(range(48,20,-2)):
        c = [(255,180,200,90),(255,255,180,90),(180,255,200,90),(180,220,255,90)][i%4]
        d.arc([x+64-r,y+64-r,x+64+r,y+64+r], 30, 150, fill=c, width=2)
    d.ellipse([x+54,y+54,x+74,y+74], fill=(240,240,245,255), outline=(140,140,150,255))
    d.ellipse([x+60,y+60,x+68,y+68], fill=(80,80,90,255))

def draw_camera(d,o):
    x,y=o
    d.rounded_rectangle([x+12,y+40,x+116,y+100], radius=8, fill=(70,70,75,255), outline=(30,30,30,255))
    d.rectangle([x+34,y+28,x+58,y+40], fill=(70,70,75,255), outline=(30,30,30,255))
    d.ellipse([x+44,y+50,x+84,y+90], fill=(30,30,35,255), outline=(120,120,120,255))
    d.ellipse([x+52,y+58,x+76,y+82], fill=(60,130,200,255))
    d.ellipse([x+56,y+62,x+66,y+72], fill=(150,220,255,180))
    d.rectangle([x+92,y+46,x+106,y+54], fill=(255,80,80,255))
    d.rectangle([x+18,y+46,x+30,y+54], fill=(200,200,200,255))

def draw_phone(d,o):
    x,y=o
    d.rounded_rectangle([x+34,y+10,x+94,y+118], radius=10, fill=(60,60,70,255), outline=(20,20,20,255))
    d.rectangle([x+40,y+24,x+88,y+70], fill=(140,220,255,255))
    d.rectangle([x+52,y+78,x+76,y+90], fill=(90,90,100,255), outline=(150,150,150,255))
    for r in range(2):
        for c in range(3):
            d.rectangle([x+42+c*16,y+92+r*10,x+54+c*16,y+99+r*10], fill=(100,100,110,255))

def draw_notepad(d,o):
    x,y=o
    d.rectangle([x+24,y+14,x+104,y+114], fill=(255,255,245,255), outline=(160,160,150,255))
    # spiral
    for i in range(8):
        yy = y+22+i*11
        d.ellipse([x+18,y+yy-3,x+30,y+yy+3], outline=(120,120,120,255))
    for i in range(7):
        yy = y+30+i*11
        d.line([x+36,y+yy,x+96,y+yy], fill=(120,180,255,255), width=1)
    d.rectangle([x+8,y+14,x+24,y+114], fill=(80,140,220,255))

def draw_recycle(d,o):
    x,y=o
    d.rectangle([x+28,y+34,x+100,y+108], fill=(220,220,220,255), outline=(120,120,120,255))
    d.polygon([(x+24,y+34),(x+104,y+34),(x+100,y+108),(x+28,y+108)], fill=(200,210,220,255), outline=(100,110,120,255))
    d.rectangle([x+20,y+26,x+108,y+34], fill=(190,200,210,255), outline=(100,110,120,255))
    d.rectangle([x+50,y+20,x+78,y+26], fill=(170,180,190,255))
    # recycle arrows
    d.line([x+52,y+60,x+76,y+60], fill=(60,140,70,255), width=3)
    d.line([x+76,y+60,x+64,y+84], fill=(60,140,70,255), width=3)
    d.line([x+64,y+84,x+52,y+60], fill=(60,140,70,255), width=3)

def draw_email(d,o):
    x,y=o
    d.rectangle([x+10,y+34,x+118,y+100], fill=(245,245,235,255), outline=(100,100,100,255))
    d.polygon([(x+10,y+34),(x+64,y+72),(x+118,y+34)], fill=(230,230,220,255), outline=(100,100,100,255))
    d.line([x+10,y+100,x+48,y+64], fill=(140,140,140,255), width=2)
    d.line([x+118,y+100,x+80,y+64], fill=(140,140,140,255), width=2)
    # @ badge
    d.ellipse([x+82,y+74,x+112,y+104], fill=(70,150,255,255))
    d.text((x+91,y+80), "@", fill=(255,255,255,255))

def draw_music(d,o):
    x,y=o
    d.rounded_rectangle([x+20,y+14,x+108,y+114], radius=8, fill=(230,230,240,255), outline=(90,90,100,255))
    d.rectangle([x+28,y+24,x+100,y+64], fill=(150,220,255,255), outline=(80,80,90,255))
    # note
    d.ellipse([x+44,y+78,x+58,y+90], fill=(40,40,50,255))
    d.ellipse([x+68,y+72,x+82,y+84], fill=(40,40,50,255))
    d.line([x+58,y+84,x+58,y+54], fill=(40,40,50,255), width=3)
    d.line([x+82,y+78,x+82,y+48], fill=(40,40,50,255), width=3)
    d.line([x+58,y+54,x+82,y+48], fill=(40,40,50,255), width=3)

def draw_globe(d,o):
    x,y=o
    d.ellipse([x+18,y+18,x+110,y+110], fill=(60,150,230,255), outline=(20,70,130,255))
    for lat in [-40,-20,0,20,40]:
        yy = y+64 + lat*0.9
        w = math.cos(math.radians(lat))*46
        d.arc([x+64-w,yy-6,x+64+w,yy+6], 0, 180, fill=(200,240,255,180), width=1)
    for lon in range(0,180,30):
        d.arc([x+18+lon*0.25,y+18,x+110-lon*0.25,y+110], -90, 90, fill=(200,240,255,140), width=1)
    # continents blobs
    d.ellipse([x+38,y+40,x+68,y+64], fill=(90,190,90,200))
    d.ellipse([x+62,y+56,x+88,y+84], fill=(90,190,90,200))
    d.rectangle([x+60,y+110,x+68,y+118], fill=(120,120,120,255))
    d.rectangle([x+44,y+114,x+84,y+120], fill=(150,150,150,255))

def draw_cursor(d,o):
    x,y=o
    pts = [(x+30,y+14),(x+30,y+98),(x+52,y+78),(x+66,y+108),(x+78,y+102),(x+64,y+72),(x+92,y+72)]
    d.polygon(pts, fill=(255,255,255,255), outline=(0,0,0,255))
    d.polygon([(x+34,y+24),(x+34,y+86),(x+52,y+70),(x+84,y+70)], fill=(255,255,255,255))

def draw_smiley(d,o):
    x,y=o
    d.ellipse([x+14,y+14,x+114,y+114], fill=(255,220,50,255), outline=(200,150,0,255), width=3)
    d.ellipse([x+40,y+44,x+52,y+58], fill=(50,40,20,255))
    d.ellipse([x+76,y+44,x+88,y+58], fill=(50,40,20,255))
    d.arc([x+36,y+52,x+92,y+96], 20, 160, fill=(50,40,20,255), width=5)

def draw_palette(d,o):
    x,y=o
    d.ellipse([x+12,y+20,x+116,y+108], fill=(230,190,140,255), outline=(140,100,60,255))
    d.ellipse([x+74,y+64,x+100,y+90], fill=(0,0,0,0))
    # thumb hole
    d.ellipse([x+72,y+70,x+96,y+92], fill=(255,255,255,0), outline=(140,100,60,255))
    # actually punch hole by drawing background-like? easier draw over with transparent on separate layer; skip
    colors=[(255,60,60,255),(255,200,40,255),(80,200,80,255),(80,150,255,255),(180,80,255,255)]
    pos=[(30,38),(52,30),(78,34),(36,62),(54,76)]
    for (pxx,pyy),c in zip(pos,colors):
        d.ellipse([x+pxx-8,y+pyy-8,x+pxx+8,y+pyy+8], fill=c, outline=(80,60,40,120))

def draw_error(d,o):
    x,y=o
    d.rectangle([x+8,y+22,x+120,y+106], fill=(192,192,192,255), outline=(80,80,80,255))
    d.rectangle([x+8,y+22,x+120,y+36], fill=(0,0,128,255))
    d.rectangle([x+106,y+25,x+117,y+33], fill=(192,192,192,255))
    d.line([x+108,y+27,x+115,y+31], fill=(0,0,0,255), width=1)
    d.line([x+115,y+27,x+108,y+31], fill=(0,0,0,255), width=1)
    # X icon
    d.ellipse([x+18,y+48,x+44,y+74], fill=(220,40,40,255))
    d.line([x+25,y+55,x+37,y+67], fill=(255,255,255,255), width=3)
    d.line([x+37,y+55,x+25,y+67], fill=(255,255,255,255), width=3)
    # text lines
    for i,w in enumerate([50,44,36]):
        d.rectangle([x+52,y+52+i*8,x+52+w,y+55+i*8], fill=(60,60,60,255))
    d.rectangle([x+46,y+86,x+82,y+98], fill=(192,192,192,255), outline=(80,80,80,255))
    d.rectangle([x+58,y+89,x+70,y+95], fill=(100,100,100,255))

def draw_window(d,o):
    x,y=o
    d.rectangle([x+6,y+16,x+122,y+112], fill=(192,192,192,255), outline=(80,80,80,255))
    d.rectangle([x+6,y+16,x+122,y+32], fill=(0,0,128,255))
    # buttons
    for i,c in enumerate([(192,192,192),(192,192,192),(192,192,192)]):
        bx=x+92+i*10
        d.rectangle([bx,y+19,bx+8,y+29], fill=c, outline=(60,60,60,255))
    # content
    d.rectangle([x+10,y+36,x+118,y+108], fill=(255,255,255,255))
    # menu
    for i in range(4):
        d.rectangle([x+14+i*22,y+38,x+30+i*22,y+42], fill=(80,80,80,255))
    # landscape-ish content
    d.rectangle([x+10,y+60,x+118,y+108], fill=(100,180,255,255))
    d.ellipse([x+80,y+44,x+100,y+64], fill=(255,230,80,255))
    d.polygon([(x+10,y+108),(x+45,y+72),(x+75,y+108)], fill=(60,160,70,255))
    d.polygon([(x+50,y+108),(x+88,y+66),(x+118,y+108)], fill=(40,130,50,255))

def draw_floppy(d,o):
    x,y=o
    d.rounded_rectangle([x+16,y+12,x+112,y+116], radius=4, fill=(40,80,200,255), outline=(20,40,120,255))
    d.rectangle([x+32,y+12,x+96,y+46], fill=(220,220,225,255), outline=(150,150,160,255))
    d.rectangle([x+72,y+16,x+88,y+42], fill=(80,80,90,255))
    d.rectangle([x+28,y+62,x+100,y+116], fill=(235,235,240,255))
    for i in range(4):
        yy=y+70+i*10
        d.line([x+34,yy,x+94,yy], fill=(180,180,200,255), width=1)
    d.rectangle([x+20,y+100,x+30,y+112], fill=(30,60,160,255))

def draw_hourglass(d,o):
    x,y=o
    d.rectangle([x+30,y+14,x+98,y+22], fill=(80,160,255,255), outline=(40,80,140,255))
    d.rectangle([x+30,y+106,x+98,y+114], fill=(80,160,255,255), outline=(40,80,140,255))
    d.polygon([(x+34,y+22),(x+94,y+22),(x+70,y+64),(x+58,y+64)], fill=(220,240,255,220), outline=(60,100,160,255))
    d.polygon([(x+58,y+64),(x+70,y+64),(x+94,y+106),(x+34,y+106)], fill=(220,240,255,220), outline=(60,100,160,255))
    d.polygon([(x+44,y+22),(x+84,y+22),(x+64,y+50)], fill=(255,220,80,220))
    d.polygon([(x+56,y+80),(x+72,y+80),(x+84,y+106),(x+44,y+106)], fill=(255,220,80,220))

def draw_internet_explorer(d,o):
    x,y=o
    # blue e
    d.ellipse([x+18,y+18,x+110,y+110], fill=(100,180,255,255))
    d.text((x+42,y+30), "e", fill=(255,255,255,255))
    # ring
    d.arc([x+14,y+40,x+114,y+90], -20, 200, fill=(255,220,60,255), width=8)

def draw_chat(d,o):
    x,y=o
    d.rounded_rectangle([x+10,y+18,x+118,y+82], radius=12, fill=(180,255,180,255), outline=(60,140,60,255))
    d.polygon([(x+30,y+82),(x+44,y+82),(x+28,y+102)], fill=(180,255,180,255), outline=(60,140,60,255))
    for i,w in enumerate([70,55,60]):
        d.rectangle([x+24,y+34+i*12,x+24+w,y+39+i*12], fill=(60,120,60,255))
    d.rounded_rectangle([x+34,y+60,x+120,y+104], radius=10, fill=(220,235,255,255), outline=(80,120,180,255))
    d.polygon([(x+90,y+104),(x+104,y+104),(x+108,y+118)], fill=(220,235,255,255), outline=(80,120,180,255))

def draw_warning(d,o):
    x,y=o
    d.polygon([(x+64,y+14),(x+118,y+106),(x+10,y+106)], fill=(255,220,50,255), outline=(180,140,0,255))
    d.rectangle([x+58,y+40,x+70,y+74], fill=(40,40,20,255))
    d.rectangle([x+58,y+82,x+70,y+94], fill=(40,40,20,255))

def draw_globe_pixel(d,o):
    x,y=o
    # pixelated globe
    for r in range(12):
        for c in range(12):
            px_x = x+10+c*9
            px_y = y+10+r*9
            dx = c-5.5; dy = r-5.5
            if dx*dx+dy*dy < 32:
                col = (60,150,230,255) if (r+c)%3!=0 else (80,190,90,255)
                if r<2 or r>9 or c<2 or c>9: col = (40,120,200,255)
                d.rectangle([px_x,px_y,px_x+8,px_y+8], fill=col)

def draw_cursor_wait(d,o):
    # hourglass cursor-ish
    x,y=o
    d.polygon([(x+40,y+16),(x+88,y+16),(x+72,y+56),(x+88,y+96),(x+40,y+96),(x+56,y+56)], fill=(255,255,255,255), outline=(0,0,0,255))
    d.polygon([(x+48,y+22),(x+80,y+22),(x+64,y+46)], fill=(0,0,0,255))
    d.polygon([(x+56,y+76),(x+72,y+76),(x+80,y+90),(x+48,y+90)], fill=(0,0,0,255))

drawers = [
    draw_folder, draw_crt, draw_computer, draw_browser, draw_cd, draw_camera,
    draw_phone, draw_notepad, draw_recycle, draw_email, draw_music, draw_globe,
    draw_cursor, draw_smiley, draw_palette, draw_error, draw_window, draw_floppy,
    draw_hourglass, draw_internet_explorer, draw_chat, draw_warning,
    draw_globe_pixel, draw_cursor_wait,
]

for i,fn in enumerate(drawers):
    r,c = divmod(i, COLS)
    ox, oy = c*S, r*S
    # draw on atlas subregion by using a temp image for cleaner coords
    icon = Image.new("RGBA",(S,S),(0,0,0,0))
    dd = ImageDraw.Draw(icon)
    fn(dd,(0,0))
    atlas.paste(icon,(ox,oy),icon)

atlas.save(os.path.join(out,"icon_atlas.png"))
print("atlas", atlas.size)

# Also generate some dialog background textures
for name, bg, title, body_col in [
    ("dialog_error",(192,192,192,255),(0,0,128,255),(255,255,255,255)),
    ("dialog_info",(236,233,216,255),(0,84,227,255),(255,255,255,255)),
    ("dialog_warn",(192,192,192,255),(128,0,0,255),(255,255,220,255)),
]:
    img = Image.new("RGBA",(512,160),(0,0,0,0))
    dd = ImageDraw.Draw(img)
    dd.rectangle([0,0,511,159], fill=bg, outline=(80,80,80,255))
    dd.rectangle([0,0,511,28], fill=title)
    dd.rectangle([490,4,508,24], fill=(192,192,192,255), outline=(40,40,40,255))
    dd.line([494,8,504,20], fill=(0,0,0,255), width=2)
    dd.line([504,8,494,20], fill=(0,0,0,255), width=2)
    dd.rectangle([16,44,496,120], fill=body_col, outline=(160,160,160,255))
    dd.rectangle([210,128,300,150], fill=(192,192,192,255), outline=(90,90,90,255))
    img.save(os.path.join(out,f"{name}.png"))

# Background gradients
for name, top, bot in [
    ("bg_win98",(0,128,128,255),(0,100,110,255)),
    ("bg_xp",(88,160,255,255),(160,220,140,255)),
    ("bg_gray",(210,210,205,255),(170,170,165,255)),
    ("bg_sky",(120,190,255,255),(220,240,255,255)),
    ("bg_void",(10,10,20,255),(30,20,40,255)),
]:
    img = Image.new("RGBA",(1280,720))
    dd = ImageDraw.Draw(img)
    for y in range(720):
        t=y/719
        c=tuple(int(top[i]*(1-t)+bot[i]*t) for i in range(4))
        dd.line([0,y,1279,y], fill=c)
    # subtle scan/grid for desktop feel
    if name=="bg_win98":
        for y in range(0,720,4):
            dd.line([0,y,1279,y], fill=(0,0,0,10))
    img.save(os.path.join(out,f"{name}.png"))

print("done")
