import sys
from PIL import Image
from rembg import remove, new_session
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB'); W, H = im.size
k = min(1, 1300 / max(W, H)); small = im.resize((int(W * k), int(H * k)), Image.LANCZOS)
m = remove(small, session=new_session('birefnet-portrait'), only_mask=True)
m = m.resize((W, H), Image.LANCZOS)
im.putalpha(m); im.save(dst); print(dst, im.size)
