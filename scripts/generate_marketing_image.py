from datetime import datetime, timezone
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, features
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "auto-post-latest.png"

if not features.check_feature("raqm"):
    raise RuntimeError("Pillow RAQM/HarfBuzz support is required for Myanmar text.")

# Use a Unicode Myanmar font with broad character coverage for ALL Burmese
# copy. Decorative fonts are deliberately not used for body text because
# missing glyphs can appear as square boxes.
font_path = subprocess.check_output(
    ["fc-match", "-f", "%{file}", "Noto Sans Myanmar"],
    text=True
).strip()
if not font_path or not Path(font_path).is_file():
    raise RuntimeError("Noto Sans Myanmar font was not found.")

campaigns = [
    {
        "tag": "PHONE CARE TIPS",
        "title": "ဖုန်းကို ဂရုစိုက်ပါ",
        "lines": [
            "ဖုန်းအားသွင်းရာမှာ",
            "အရည်အသွေးကောင်းတဲ့",
            "အားသွင်းပစ္စည်းကို ရွေးချယ်ပါ။"
        ],
    },
    {
        "tag": "I T MOBILE SERVICE",
        "title": "ဖုန်းပြုပြင် ဝန်ဆောင်မှု",
        "lines": [
            "ဖုန်းမှာ ပြဿနာတစ်ခုခုရှိရင်",
            "အသေးစိတ်ကို Messenger မှာ",
            "မေးမြန်းနိုင်ပါတယ်။"
        ],
    },
    {
        "tag": "MOBILE KNOWLEDGE",
        "title": "ဖုန်းအသုံးပြုနည်း",
        "lines": [
            "ဖုန်းကို အပူလွန်ကဲတဲ့နေရာမှာ",
            "အချိန်ကြာမြင့်စွာ မထားဘဲ",
            "ဂရုတစိုက် အသုံးပြုပါ။"
        ],
    },
]

day = datetime.now(timezone.utc).timetuple().tm_yday
post = campaigns[(day // 2) % len(campaigns)]

def mm_font(size):
    return ImageFont.truetype(
        font_path, size, layout_engine=ImageFont.Layout.RAQM
    )

def en_font(size):
    return ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size
    )

W, H = 1200, 630
im = Image.new("RGB", (W, H))
pixels = im.load()
for y in range(H):
    for x in range(W):
        t = min(1.0, max(0.0, 0.62 * x / W + 0.38 * y / H))
        pixels[x, y] = (int(5 + 2*t), int(34 + 104*t), int(76 + 126*t))

draw = ImageDraw.Draw(im, "RGBA")
draw.ellipse((830, -120, 1270, 320), fill=(255, 255, 255, 14))
draw.ellipse((850, 360, 1350, 860), fill=(40, 220, 255, 18))
draw.rounded_rectangle((65, 55, 78, 575), radius=6, fill="#ffca55")

draw.text((105, 78), post["tag"], font=en_font(23), fill="#65e5ff")
draw.text((105, 145), "I T MOBILE", font=en_font(54), fill="white",
          stroke_width=1, stroke_fill="#18334f")

# All Burmese lines use Noto Sans Myanmar + RAQM shaping.
draw.text((105, 230), post["title"], font=mm_font(43), fill="#ffca55",
          language="my", stroke_width=1, stroke_fill="#654b13")

y = 315
for line in post["lines"]:
    draw.text((90, y), line, font=mm_font(29), fill="white",
              language="my", stroke_width=1, stroke_fill="#12365b")
    y += 55

draw.line((90, 515, 1110, 515), fill=(255, 255, 255, 90), width=2)
draw.text((90, 540), "အသေးစိတ်ကို စာတိုပေးပို့၍ မေးမြန်းနိုင်ပါတယ်။",
          font=mm_font(20), fill="white", language="my")
draw.text((1110, 540), "09691172819", font=en_font(21),
          fill="white", anchor="ra")

im.save(OUTPUT, format="PNG", optimize=True)
print(f"Generated {OUTPUT} ({W}x{H}) with Noto Sans Myanmar + RAQM")
