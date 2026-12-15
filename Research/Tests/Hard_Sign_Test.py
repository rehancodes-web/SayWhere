from PIL import Image,ImageDraw,ImageFont,ImageFilter
from pathlib import Path
import csv,random
rng=random.Random(15122026)
dest=Path('challenge');dest.mkdir(exist_ok=True)
with open('Hard_Sign_Labels.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['id','group','printed','relevant'])
 for j in range(180):
  kind=['clear','stress','other','decoy'][j//60 if j<120 else 2+(j-120)//30]
  a=['EXIT','GATE','PILLAR'][j%3];k=str(rng.randint(10,999));label=a+' '+k
  if kind=='other':label=['BUS '+k,'ROUTE '+k,'STOP','GATEWAY '+k,'P '+k][j%5]
  bg,fg=rng.choice([('#213F72','white'),('#0C4037','white'),('#F9D752','black'),('#EEEEEE','#203040')])
  im=Image.new('RGB',(430,128),bg);d=ImageDraw.Draw(im)
  font=ImageFont.truetype('C:/Windows/Fonts/'+rng.choice(['tahomabd.ttf','arial.ttf','segoeui.ttf']),rng.randint(35,55))
  d.text((215,62),label,font=font,fill=fg,anchor='mm')
  if kind=='stress':
   if j%4==0:im=im.filter(ImageFilter.GaussianBlur(rng.uniform(2,5)))
   if j%4==1:im=im.rotate(rng.choice([-21,19]),fillcolor=bg)
   if j%4==2:im=im.resize((rng.randint(42,82),17)).resize((430,128))
   if j%4==3:
    end=215+font.getlength(label)/2;d.rectangle((end-font.getlength(k[-1]),0,430,128),fill=bg)
  name=f'{j+1:03}';im.save(dest/(name+'.png'));w.writerow([name,kind,label,int(kind in ['clear','stress'])])
