import os
from PIL import Image, ImageDraw, ImageFont

os.makedirs("output", exist_ok=True)

W = 1080
H = 1920
img = Image.new("RGB", (W, H), (10, 10, 25))
d = ImageDraw.Draw(img)

def font(size, bold=False):
    path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

title_font = font(72, True)
sub_font = font(38)
job_font = font(44, True)
small_font = font(34)

d.rectangle([0, 0, W, 260], fill=(0, 180, 120))
d.text((60, 60), "AI JOBS TODAY", font=title_font, fill=(255, 255, 255))
d.text((60, 155), "Work From Home - Apply Now", font=sub_font, fill=(230, 255, 245))

jobs = [
    ("AI Data Trainer", "Remote - $25/hr"),
    ("Chat Support Agent", "Remote - $20/hr"),
    ("Content Writer AI", "Remote - $30/hr"),
    ("Virtual Assistant", "Remote - $18/hr"),
    ("Social Media Manager", "Remote - $22/hr"),
    ("Online Tutor", "Remote - $28/hr"),
    ("Data Entry Clerk", "Remote - $16/hr"),
    ("AI Image Reviewer", "Remote - $24/hr"),
]

y = 320
for title, pay in jobs:
    d.rounded_rectangle([50, y, W - 50, y + 150], radius=25, fill=(25, 25, 50), outline=(0, 180, 120), width=3)
    d.text((90, y + 25), title, font=job_font, fill=(255, 255, 255))
    d.text((90, y + 85), pay, font=small_font, fill=(0, 220, 160))
    y += 175

d.text((60, y + 20), "Follow for daily jobs", font=sub_font, fill=(255, 255, 255))

img.save("output/jobs.png")
print("DONE output/jobs.png")