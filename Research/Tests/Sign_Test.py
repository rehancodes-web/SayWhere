from PIL import Image,ImageFont,ImageDraw,ImageFilter
from pathlib import Path
import csv
out=Path('signs');out.mkdir(exist_ok=True)
with open('Sign_Labels.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['id','group','expected'])
 for j in range(60):
  category='clear' if j<30 else 'difficult' if j<45 else 'control'
  label=['GATE','PILLAR','EXIT'][j%3]+' '+str((j*17+3)%97+1)
  bg,fg=[('#0A4637','white'),('white','#0B182E'),('#0C3277','white')][j%3]
  im=Image.new('RGB',(460,146),bg);d=ImageDraw.Draw(im)
  font=ImageFont.truetype('C:/Windows/Fonts/'+['arialbd.ttf','segoeuib.ttf','consolab.ttf'][j//3%3],62)
  if j>=45:label=['','|||','---','PARK','STOP'][j%5]
  d.text((230,68),label,font=font,fill=fg,anchor='mm')
  if category=='difficult':
   k=j%5
   if k==0:im=im.filter(ImageFilter.GaussianBlur(6))
   if k==1:im=im.rotate(23,fillcolor=bg)
   if k==2:d.rectangle((0,62,460,77),fill=bg)
   if k==3:im=im.resize((55,17)).resize((460,146))
   if k==4:im=im.filter(ImageFilter.GaussianBlur(3)).rotate(-13,fillcolor=bg)
  name=f'{j+1:02}';im.save(out/(name+'.png'));w.writerow([name,category,label if j<45 else ''])
