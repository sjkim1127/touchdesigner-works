from PIL import Image, ImageDraw, ImageFont
import os
out="/Users/sjkim1127/Downloads/INTERNET_NEVER_DIES_assets"
W,H=560,180
msgs=[
  ("Do you remember?","#D9D0F2"),
  ("You have 1 unread memory.","#B7DCFA"),
  ("Connection lost.","#F5CDDF"),
  ("Somewhere, we are still online.","#C8EAC1"),
  ("The internet remembers you.","#FFF6DF"),
  ("Last seen: 2004.","#D9D0F2"),
]
for i,(msg,accent) in enumerate(msgs):
    img=Image.new('RGBA',(W,H),(0,0,0,0))
    d=ImageDraw.Draw(img)
    # window
    d.rounded_rectangle([0,0,W-1,H-1], radius=14, fill=(255,250,245,235), outline=(200,190,220,255), width=2)
    d.rounded_rectangle([0,0,W-1,34], radius=14, fill=(217,208,242,240))
    d.rectangle([0,20,W-1,34], fill=(217,208,242,240))
    # buttons
    for j,c in enumerate([(255,180,190),(255,235,170),(200,234,193)]):
        bx=W-80+j*24
        d.ellipse([bx,8,bx+14,22], fill=c, outline=(180,170,190,255))
    # title
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 14)
        font2 = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia Italic.ttf", 28)
    except:
        font = ImageFont.load_default(); font2=font
    d.text((16,9), "internet memory", fill=(80,70,100,255), font=font)
    # accent bar
    d.rounded_rectangle([18,52,26,H-24], radius=4, fill=accent)
    d.text((40,72), msg, fill=(60,55,80,255), font=font2)
    img.save(os.path.join(out,f'dialog_msg_{i}.png'))
# also overwrite dialog_error/info/warn for compatibility
for i,name in enumerate(['dialog_error.png','dialog_info.png','dialog_warn.png']):
    Image.open(os.path.join(out,f'dialog_msg_{i}.png')).save(os.path.join(out,name))
print('ok')
