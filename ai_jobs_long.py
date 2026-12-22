import os,subprocess,textwrap
from PIL import Image,ImageDraw,ImageFont
S=[
("KAPITANI","12 AI JOBS","AI will take jobs? No. Listen, these 12 jobs pay in 2026."),
("TOXIC","WAKE UP","AI does not replace people. People using AI replace you."),
("KAPITANI","1 VIDEO EDITOR","Brands need videos daily. Edit with AI captions and voice."),
("TOXIC","2 THUMBNAILS","One good thumbnail can pay more than casual work."),
("KAPITANI","3 CONTENT WRITER","WhatsApp shops need posts, ads and replies every day."),
("TOXIC","4 AI DESIGNER","Logos, posters and flyers. Businesses always need design."),
("KAPITANI","5 CHATBOTS","Shops lose customers at night. A bot replies instantly."),
("TOXIC","6 VOICEOVER","AI voice for ads, TikTok and YouTube. No studio needed."),
("KAPITANI","7 SOCIAL MEDIA","Manage pages for businesses too busy to post."),
("TOXIC","8 AI TUTOR","Teach others what you learn. Knowledge is money."),
("KAPITANI","9 TRANSCRIPTION","Turn audio and meetings into text with AI."),
("TOXIC","10 DATA ENTRY","Clean lists, spreadsheets and customer records faster."),
("KAPITANI","11 ONLINE ADS","Make ad images and words that bring customers."),
("TOXIC","12 AUTOMATION","Connect WhatsApp, forms and sheets. Save businesses time."),
("KAPITANI","PICK ONE","Pick one job. Practice 30 days. Post your work daily."),
("TOXIC","YOUR PHONE","Your phone is your office. Follow Kapitani Toxic part two."),
]os.makedirs("p",exist_ok=True)
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
ft=lambda s:ImageFont.truetype(F,s)
exec("def make(i,who,title,line):\n img=Image.new('RGB',(1280,720),(12,12,20))\n d=ImageDraw.Draw(img)\n col=(255,180,0) if who=='KAPITANI' else (0,220,180)\n d.rectangle([0,0,1280,110],fill=col)\n d.text((640,55),who,font=ft(52),fill=(0,0,0),anchor='mm')\n d.ellipse([90,220,330,460],fill=(245,200,160),outline=col,width=8)\n d.ellipse([155,300,185,330],fill=(0,0,0))\n d.ellipse([235,300,265,330],fill=(0,0,0))\n y=180\n for t in textwrap.wrap(title,22):\n  d.text((820,y),t,font=ft(64),fill=(255,255,255),anchor='mm');y+=75\n y+=30\n for t in textwrap.wrap(line,34):\n  d.text((820,y),t,font=ft(38),fill=(220,220,220),anchor='mm');y+=50\n d.text((640,670),'KAPITANI TOXIC',font=ft(34),fill=col,anchor='mm')\n png=f'p/{i:02d}.png';wav=f'p/{i:02d}.wav';mp4=f'p/{i:02d}.mp4';img.save(png)\n v='en+m3' if who=='KAPITANI' else 'en+f3'\n subprocess.run(['espeak-ng','-v',v,'-s','140','-w',wav,line],check=True)\n subprocess.run(['ffmpeg','-y','-loop','1','-i',png,'-i',wav,'-c:v','libx264','-tune','stillimage','-c:a','aac','-pix_fmt','yuv420p','-shortest','-r','30',mp4],check=True)\n return mp4")
files=[make(i,*s) for i,s in enumerate(S)]
open("list.txt","w").write(chr(10).join("file "+chr(39)+x+chr(39) for x in files))
subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i","list.txt","-c","copy","kapitani-toxic-ai-jobs-long.mp4"],check=True)
print("DONE")