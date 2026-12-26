from datetime import datetime, timezone
from pathlib import Path
import html
import cairosvg

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "auto-post-latest.png"

# Burmese copy is written and reviewed manually; do not generate Burmese
# wording automatically because spelling accuracy is more important than variety.
campaigns = [
    {
        "tag": "PHONE CARE TIPS",
        "title": "ဖုန်းကို ဂရုစိုက်ပါ",
        "lines": [
            "ဖုန်းအားသွင်းရာမှာ",
            "အရည်အသွေးကောင်းတဲ့",
            "အားသွင်းပစ္စည်းကို ရွေးချယ်ပါ။"
        ]
    },
    {
        "tag": "I T MOBILE SERVICE",
        "title": "ဖုန်းပြုပြင် ဝန်ဆောင်မှု",
        "lines": [
            "ဖုန်းမှာ ပြဿနာတစ်ခုခုရှိရင်",
            "အသေးစိတ်ကို Messenger မှာ",
            "မေးမြန်းနိုင်ပါတယ်။"
        ]
    },
    {
        "tag": "MOBILE KNOWLEDGE",
        "title": "ဖုန်းအသုံးပြုနည်း",
        "lines": [
            "ဖုန်းကို အပူလွန်ကဲတဲ့နေရာမှာ",
            "အချိန်ကြာမြင့်စွာ မထားဘဲ",
            "ဂရုတစိုက် အသုံးပြုပါ။"
        ]
    }
]

day = datetime.now(timezone.utc).timetuple().tm_yday
post = campaigns[(day // 2) % len(campaigns)]

def esc(value):
    return html.escape(value, quote=True)

body = "".join(
    f'<text x="90" y="{345 + i*55}" class="burmese-body">{esc(line)}</text>'
    for i, line in enumerate(post["lines"])
)

svg = f"""
<svg xmlns="http://www.w3.org/2000/svg"
     width="1200" height="630" viewBox="0 0 1200 630">
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0%" stop-color="#061735"/>
  <stop offset="100%" stop-color="#0876c9"/>
 </linearGradient>
</defs>
<rect width="1200" height="630" fill="url(#bg)"/>
<circle cx="1050" cy="120" r="220" fill="#ffffff" opacity=".06"/>
<circle cx="1100" cy="580" r="250" fill="#20d5ff" opacity=".08"/>
<rect x="65" y="55" width="12" height="520" rx="6" fill="#ffca55"/>
<text x="105" y="110" class="tag"> {esc(post["tag"])} </text>
<text x="105" y="205" class="brand">I T MOBILE</text>
<text x="105" y="280" class="burmese-title">{esc(post["title"])}</text>
{body}
<line x1="90" y1="515" x2="1110" y2="515"
      stroke="#ffffff" opacity=".3"/>
<text x="90" y="565" class="burmese-footer">Messenger မှာ ဆက်သွယ်မေးမြန်းနိုင်ပါတယ်</text>
<text x="1110" y="565" text-anchor="end" class="english-footer">09691172819</text>
<style>
text {{ font-family: "DejaVu Sans", sans-serif; }}
.tag {{ font-size: 23px; fill: #65e5ff; font-weight: bold; }}
.brand {{ font-size: 54px; fill: white; font-weight: bold; }}
/* Every Myanmar string explicitly uses the installed Myanmar font. */
.burmese-title {{ font-family: "Myanmar Black"; font-size: 43px; fill: #ffca55; }}
.burmese-body {{ font-family: "Myanmar Black"; font-size: 29px; fill: white; }}
.burmese-footer {{ font-family: "Myanmar Black"; font-size: 20px; fill: white; }}
.english-footer {{ font-size: 21px; fill: white; }}
</style>
</svg>
"""

cairosvg.svg2png(
    bytestring=svg.encode("utf-8"),
    write_to=str(OUTPUT),
    output_width=1200,
    output_height=630
)

print("Image generated:", OUTPUT)
