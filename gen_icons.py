"""產生 PWA 圖示到 icons/。需求：pip install Pillow；執行：python gen_icons.py"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

OUT = Path(__file__).resolve().parent / "icons"
S = 1024
BG, CYAN, PINK = (5, 8, 17, 255), (0, 243, 255, 255), (255, 0, 170, 255)
WHITE, RED = (248, 250, 252, 255), (225, 29, 72, 255)


def pin(d, cx, top, h):
    def box(x, y, rx, ry):
        return [cx + (x - rx) * h, top + (y - ry) * h, cx + (x + rx) * h, top + (y + ry) * h]
    d.ellipse(box(0, .15, .13, .15), fill=WHITE)                       # 頭
    d.polygon([(cx - .085 * h, top + .2 * h), (cx + .085 * h, top + .2 * h),
               (cx + .15 * h, top + .55 * h), (cx - .15 * h, top + .55 * h)], fill=WHITE)
    d.ellipse(box(0, .68, .22, .31), fill=WHITE)                       # 瓶身
    for y in (.30, .37):                                               # 紅頸環
        d.rectangle(box(0, y, .105, .018), fill=RED)


def artwork():
    """主圖案（透明底），重點都落在中央 80% 內。"""
    art = Image.new("RGBA", (S, S))
    d = ImageDraw.Draw(art)
    pin(d, 372, 190, 500)
    pin(d, 652, 190, 500)
    pin(d, 512, 150, 560)
    d.ellipse([430, 510, 810, 890], fill=(0, 186, 224, 255), outline=CYAN, width=12)
    d.ellipse([485, 560, 580, 635], fill=(150, 245, 255, 255))         # 反光
    for x, y in ((650, 600), (715, 625), (665, 675)):                  # 指孔
        d.ellipse([x - 24, y - 24, x + 24, y + 24], fill=BG)
    return art


def icon(scale=1.0, rounded=True):
    img = Image.new("RGBA", (S, S))
    ImageDraw.Draw(img).rounded_rectangle([0, 0, S - 1, S - 1], 210 if rounded else 0, fill=BG)
    ring = Image.new("RGBA", (S, S))
    rd = ImageDraw.Draw(ring)
    rd.arc([112, 112, 912, 912], 90, 270, fill=CYAN, width=24)
    rd.arc([112, 112, 912, 912], 270, 90, fill=PINK, width=24)
    layer = Image.alpha_composite(ring, artwork())
    if scale != 1.0:
        small = layer.resize((int(S * scale),) * 2, Image.LANCZOS)
        layer = Image.new("RGBA", (S, S))
        layer.paste(small, ((S - small.width) // 2,) * 2)
    img.alpha_composite(ring.filter(ImageFilter.GaussianBlur(28)))
    img.alpha_composite(layer)
    return img


def save(img, name, size):
    img.resize((size, size), Image.LANCZOS).save(OUT / name, optimize=True)
    print("icons/" + name)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    normal = icon()
    for size in (72, 96, 128, 144, 152, 192, 384, 512):
        save(normal, f"icon-{size}.png", size)
    maskable = icon(scale=0.84, rounded=False)
    save(maskable, "icon-maskable-192.png", 192)
    save(maskable, "icon-maskable-512.png", 512)
    save(icon(rounded=False).convert("RGB"), "apple-touch-icon.png", 180)
    save(normal, "favicon-32.png", 32)
