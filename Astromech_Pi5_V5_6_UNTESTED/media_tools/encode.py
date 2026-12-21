"""Encode V5.6 stage animations and cover images using installed ffmpeg."""
from pathlib import Path
import subprocess,json,os,tempfile
root=Path(os.environ.get('PI5_MEDIA_WORK',str(Path(tempfile.gettempdir())/'pi5-v56-media')))
out=Path(__file__).resolve().parents[1]/'MakerWorld_Post_Assets'
meta=json.loads((root/'chapters.json').read_text())
font="/System/Library/Fonts/Supplemental/Arial Bold.ttf"
regular="/System/Library/Fonts/Supplemental/Arial.ttf"
files={
 'bare':('V5_6_Exploded_Pi_Only_Assembly_UNTESTED','PI-ONLY INSTALLATION',10.9),
 'hat':('V5_6_Exploded_HAT_Assembly_UNTESTED','M.2 HAT+ STANDARD INSTALLATION',10.9),
 'fasteners':('V5_6_Exploded_Fastener_Assembly_UNTESTED','ALL 16 INSERTS AND FASTENERS',10.9),
 'exterior':('V5_6_Exploded_Assembly_360_UNTESTED','360° PRINTABLE PARTS',11.1),
}
textdir=root/'titles';textdir.mkdir(exist_ok=True)
def draw(label,stem,x,y,size,color='white',bold=False,enable=None):
 file=textdir/f'{stem}.txt';file.write_text(label)
 result=f"drawtext=fontfile='{font if bold else regular}':textfile='{file}':x={x}:y={y}:fontsize={size}:fontcolor={color}:expansion=none"
 if enable:result+=f":enable='{enable}'"
 return result
def ffmpeg(*args):subprocess.run(['ffmpeg','-v','error','-y',*args],check=True)
for name,(stem,subhead,cover_time) in files.items():
 chapters=meta[name]
 filters=['scale=1200:900','pad=1440:1080:120:95:color=0x646A73',
  'drawbox=x=0:y=0:w=iw:h=95:color=0x121A23:t=fill','drawbox=x=0:y=ih-85:w=iw:h=85:color=0x121A23:t=fill',
  draw('ASTROMECH / PI 5  •  V5.6',f'{name}_project','35','14',24,'0xF5A341',True),
  draw(subhead+'  |  UNTESTED',f'{name}_subhead','w-tw-35','16',18)]
 start=0
 for i,ch in enumerate(chapters):
  end=start+ch['duration'];enable=f'gte(t,{start})*lt(t,{end})'
  filters.extend([draw(ch['title'],f'{name}_{i}_title','35','46',30,bold=True,enable=enable),
   draw(ch['desc'],f'{name}_{i}_desc','35','h-69',20,bold=True,enable=enable),
   draw(ch['note'],f'{name}_{i}_note','35','h-36',18,'0xC2CAD2',enable=enable)])
  start=end
 filters.append('fps=24')
 src=root/name/'frame_*.jpg';video=out/f'{stem}.mp4'
 ffmpeg('-framerate','10','-pattern_type','glob','-i',str(src),'-vf',','.join(filters),'-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart',str(video))
 ffmpeg('-ss',str(cover_time),'-i',str(video),'-frames:v','1',str(out/f'{stem}_Cover.png'))
 print(name,video.stat().st_size,start,flush=True)
# Labeled complete exploded views: user can use these as thumbnail / gallery images.
for mode,title,desc in [
 ('bare','Pi-only exploded assembly','Four M2.5 heat-set inserts and four M2.5 × 6 mm screws; optional Active Cooler.'),
 ('hat','M.2 HAT+ exploded assembly','Four M2.5 heat-set inserts, four 16 mm male-to-female standoffs, HAT, SSD and upper screws.')]:
 filters=['scale=1200:900','pad=1440:1080:120:95:color=0x646A73','drawbox=x=0:y=0:w=iw:h=95:color=0x121A23:t=fill','drawbox=x=0:y=ih-85:w=iw:h=85:color=0x121A23:t=fill',
  draw('ASTROMECH / PI 5  •  V5.6',f'{mode}_overview_project','35','14',24,'0xF5A341',True),
  draw('CAD VISUALIZATION  |  UNTESTED',f'{mode}_overview_right','w-tw-35','16',18),
  draw(title,f'{mode}_overview_title','35','46',30,bold=True),
  draw(desc,f'{mode}_overview_desc','35','h-69',20,bold=True),
  draw('Pi / HAT: Raspberry Pi vendor CAD  •  Active Cooler: Ruiz Brothers / Adafruit reference  •  Fasteners illustrative',f'{mode}_overview_note','35','h-36',18,'0xC2CAD2')]
 filename='V5_6_Pi_Only_Complete_Exploded_UNTESTED.png' if mode=='bare' else 'V5_6_HAT_Complete_Exploded_UNTESTED.png'
 ffmpeg('-i',str(root/f'overview_{mode}.jpg'),'-vf',','.join(filters),'-frames:v','1',str(out/filename))
