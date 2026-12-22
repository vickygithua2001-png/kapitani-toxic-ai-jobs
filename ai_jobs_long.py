import math, os, subprocess
from PIL import Image, ImageDraw, ImageFont
W,H=1280,720
FPS=24
os.makedirs("frames",exist_ok=True)
os.makedirs("audio",exist_ok=True)
def font(s):
    try: return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",s)
    except: return ImageFont.load_default()
scenes=[
("KAPITANI","AI jobs Kenya today! Not a scam, real jobs!","AI JOBS KENYA TODAY"),
("TOXIC","Listen to the full list, choose your job!","12 JOBS - LONG VIDEO"),
("KAPITANI","Number 1, CloudFactory, Appen and Welo Data!","AI TRAINING - BEGINNER"),
("TOXIC","You label data and check Swahili for AI!","CloudFactory Nairobi / Appen / Welo"),
("KAPITANI","Number 2, Swahili AI Trainer!","SWAHILI AI TRAINER - 40 DOLLARS PER HOUR"),
("TOXIC","Your Kiswahili is money now!","Remote - Global"),
("KAPITANI","Number 3, Data Labeler Nairobi!","DATA LABELER - 30000 DOLLARS PER YEAR"),
("TOXIC","Number 4, Remote AI Specialist, Kenya only!","REMOTE AI SPECIALIST 9 TO 10 DOLLARS PER HOUR"),
("KAPITANI","Number 5, AI Specialist Excelon Nairobi!","KES 200K-300K PER MONTH"),
("TOXIC","Number 6, AI Engineer Spoon Consulting!","AI ENGINEER - NAIROBI"),
("KAPITANI","Number 7, Machine Learning Specialist!","ML SPECIALIST - NAIROBI"),
("TOXIC","Number 8, Senior Data Scientist Pezesha!","PEZESHA - HYBRID REMOTE"),
("KAPITANI","Number 9, Data Scientist Yassir AI team!","YASSIR - NAIROBI"),
("TOXIC","Number 10, AI Orchestrator remote Kenya!","AI ORCHESTRATOR - DEADLINE 31 JAN"),
("KAPITANI","Number 11, UNEP AI Consultant Nairobi!","UNEP - APPLY BY 26 DEC"),
("TOXIC","Number 12, Data AI Lead Chancen!","CHANCEN - DEADLINE 30 DEC"),
("KAPITANI","Warning! Never pay a fee to get a job!","NEVER PAY FOR A JOB = SCAM"),
("TOXIC","Comment your job, links in description!","COMMENT YOUR JOB"),
("KAPITANI","Subscribe, new jobs tomorrow!","DOBA NOMA CREW"),
]
def wrap(d,text,f,maxw):
    words,lines,line=text.split(),[],""
    for w in words:
        t=line+" "+w
        if d.textlength(t,font=f)>maxw and line:
            lines.append(line); line=w
        else: line=t
    if line: lines.append(line)
    return lines
def character(d,x,y,color,name,t,talking):
    bounce=abs(math.sin(t*6))*45 if talking else abs(math.sin(t*3))*15
    x+=math.sin(t*4)*18; y-=bounce
    leg=math.sin(t*8)*35
    d.line([x,y+150,x-45+leg,y+230],fill=color,width=18)
    d.line([x,y+150,x+45-leg,y+230],fill=color,width=18)
    d.rounded_rectangle([x-65,y,x+65,y+160],30,fill=color)
    arm=math.sin(t*8)*55
    d.line([x-60,y+40,x-130,y-20+arm],fill=color,width=16)
    d.line([x+60,y+40,x+130,y-20-arm],fill=color,width=16)
    d.ellipse([x-55,y-115,x+55,y-5],fill=(255,205,160),outline=(0,0,0),width=4)
    d.pieslice([x-58,y-125,x+58,y-35],180,360,fill=(20,20,20) if name=="KAPITANI" else (180,0,80))
    d.ellipse([x-28,y-70,x-12,y-54],fill=(0,0,0))
    d.ellipse([x+12,y-70,x+28,y-54],fill=(0,0,0))
    mh=28 if talking and int(t*8)%2==0 else 8
    d.ellipse([x-22,y-42,x+22,y-42+mh],fill=(120,0,0))
    d.text((x,y+245),name,font=font(34),fill=(255,255,255),anchor="ma",stroke_width=2,stroke_fill=(0,0,0))
frame_no=0; audio_files=[]
for i,(speaker,line,title) in enumerate(scenes):