"""Build 8x4 icon atlas from marchmountain Windows XP High Resolution Icon Pack (CC0-1.0).

Source: https://github.com/marchmountain/-Windows-XP-High-Resolution-Icon-Pack
"""
from PIL import Image
import os

BASE = 'Windows XP High Resolution Icon Pack/Windows XP Icons'
FILES = [
    'Folder Closed.png', 'My Computer.png', 'Desktop.png', 'Internet Explorer 6.png',
    'Windows Media Player 10.png', 'Digital Camera.png', 'My Pictures.png', 'Email.png',
    'My Music.png', 'Network and Internet.png', 'MSN Messenger.png', 'My Documents.png',
    'Paint.png', 'My Videos.png', 'Notepad.png', 'Calculator.png',
    'Recycle Bin (full).png', 'Control Panel.png', 'Help and Support.png', 'Search.png',
    'Command Prompt.png', 'Internet Shortcut.png', 'Outlook Express.png', 'Mobile Device.png',
    'DVD.png', 'Key.png', 'Lock.png', 'Critical.png',
    'Information.png', 'Windows Messenger.png', 'Windows Movie Maker.png', 'Floppy Disk.png',
]
S, COLS, ROWS = 128, 8, 4

def build(src_root, out_path):
    atlas = Image.new('RGBA', (COLS * S, ROWS * S), (0, 0, 0, 0))
    for i, f in enumerate(FILES):
        p = os.path.join(src_root, BASE, f)
        im = Image.open(p).convert('RGBA').resize((S, S), Image.LANCZOS)
        r, c = divmod(i, COLS)
        atlas.paste(im, (c * S, r * S), im)
    atlas.save(out_path)
    print('ok', out_path, atlas.size)

if __name__ == '__main__':
    import sys
    src = sys.argv[1] if len(sys.argv) > 1 else '.'
    out = sys.argv[2] if len(sys.argv) > 2 else 'icon_atlas.png'
    build(src, out)
