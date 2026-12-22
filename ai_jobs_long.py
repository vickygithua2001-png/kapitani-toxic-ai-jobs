import os
import subprocess
import textwrap
from PIL import Image, ImageDraw, ImageFont

os.makedirs("output", exist_ok=True)
W, H = 1080, 1920

def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    path = "/usr/share/fonts/truetype/dejavu/" + name
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

def draw_slide(filename, top, title, lines, footer):
    img = Image.new("RGB", (W, H), (10, 10, 25))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 240], fill=(0, 180, 120))
    d.text((60, 70), top, font=font(54, True), fill=(255, 255, 255))
    y = 360
    for line in textwrap.wrap(title, 18):
        d.text((60, y), line, font=font(82, True), fill=(255, 255, 255))
        y += 100
    y += 60
    for item in lines:
        for line in textwrap.wrap(item, 30):
            d.text((70, y), line, font=font(48), fill=(0, 220, 160))
            y += 65
        y += 35
    d.rectangle([0, H - 220, W, H], fill=(0, 180, 120))
    d.text((60, H - 150), footer, font=font(46, True), fill=(255, 255, 255))
    img.save(filename)

slides = [
    ("AI JOBS TODAY", "8 AI Jobs You Can Do From Home", ["No degree needed", "Work with your phone or laptop", "Watch till the end"], "Follow for daily jobs", "Eight AI jobs you can do from home. No degree needed. Watch till the end."),
    ("JOB 1 OF 8", "AI Data Trainer", ["Pay: 25 dollars per hour", "Train AI chatbots", "Remote, flexible hours"], "Apply link in comments", "Job one. AI Data Trainer. Pay twenty five dollars per hour. Train AI chatbots from home."),
    ("JOB 2 OF 8", "Chat Support Agent", ["Pay: 20 dollars per hour", "Answer customer chats", "No phone calls needed"], "Apply link in comments", "Job two. Chat Support Agent. Pay twenty dollars per hour. Answer customer chats, no phone calls."),
    ("JOB 3 OF 8", "AI Content Writer", ["Pay: 30 dollars per hour", "Write blogs with AI tools", "Beginners welcome"], "Apply link in comments", "Job three. AI Content Writer. Pay thirty dollars per hour. Write blogs using AI tools."),
    ("JOB 4 OF 8", "Virtual Assistant", ["Pay: 18 dollars per hour", "Emails, research, data entry", "Work for clients abroad"], "Apply link in comments", "Job four. Virtual Assistant. Pay eighteen dollars per hour. Emails, research and data entry."),
    ("JOB 5 OF 8", "Social Media Manager", ["Pay: 22 dollars per hour", "Post on TikTok and Instagram", "Use AI for captions"], "Apply link in comments", "Job five. Social Media Manager. Pay twenty two dollars per hour. Post content and use AI for captions."),
    ("JOB 6 OF 8", "Online Tutor", ["Pay: 28 dollars per hour", "Teach English or Maths", "Teach from home on Zoom"], "Apply link in comments", "Job six. Online Tutor. Pay twenty eight dollars per hour. Teach English or Maths from home."),
    ("JOB 7 OF 8", "Data Entry Clerk", ["Pay: 16 dollars per hour", "Typing and copy paste work", "Phone friendly jobs"], "Apply link in comments", "Job seven. Data Entry Clerk. Pay sixteen dollars per hour. Simple typing work, phone friendly."),
    ("JOB 8 OF 8", "AI Image Reviewer", ["Pay: 24 dollars per hour", "Check AI images and videos", "Easy work, fast payment"], "Apply link in comments", "Job eight. AI Image Reviewer. Pay twenty four dollars per hour. Check AI images and videos."),
    ("APPLY NOW", "How To Apply", ["1. Check comments for links", "2. Create a free account", "3. Apply to all 8 jobs today"], "Follow Kapitani Toxic", "How to apply. Check the comments for links, create a free account, and apply to all eight jobs today. Follow for daily jobs."),
]

segments = []
for i, (top, title, lines, footer, voice) in enumerate(slides):
    slide = f"output/slide{i}.png"
    audio = f"output/voice{i}.wav"
    segment = f"output/part{i}.mp4"
    draw_slide(slide, top, title, lines, footer)
    subprocess.run(["espeak", "-s", "145", "-w", audio, voice], check=True)
    subprocess.run(["ffmpeg", "-y", "-loop", "1", "-i", slide, "-i", audio, "-c:v", "libx264", "-tune", "stillimage", "-c:a", "aac", "-b:a", "192k", "-pix_fmt", "yuv420p", "-af", "apad", "-t", "7", segment], check=True)
    segments.append(segment)
    print("Made", segment)

with open("output/list.txt", "w") as f:
    for segment in segments:
        f.write(f"file '{os.path.basename(segment)}'\n")

subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "output/list.txt", "-c", "copy", "kapitani-toxic-ai-jobs-long.mp4"], check=True)
print("DONE kapitani-toxic-ai-jobs-long.mp4")