"""Build clearly labeled product graphics and a teaser from the V5.6 CAD assets."""
from pathlib import Path
import subprocess
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(__file__).resolve().parent
ASSETS=ROOT/'MakerWorld_Post_Assets'
FONT='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
REG='/System/Library/Fonts/Supplemental/Arial.ttf'
def run(*args):
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y',*map(str,args)],check=True)
def draw(text,x,y,size,color='white',font=FONT):
    return f"drawtext=fontfile='{font}':text='{text}':fontcolor={color}:fontsize={size}:x={x}:y={y}"
def card(source,name,headline,sub,foot):
    vf=','.join([
        'scale=950:800:force_original_aspect_ratio=decrease',
        'pad=1440:1080:470+(950-iw)/2:140+(800-ih)/2:color=0x14202b',
        'drawbox=x=0:y=0:w=1440:h=14:color=0xf58b28:t=fill',
        draw('ASTROMECH','58','67',54,'0xf58b28'),
        draw('PI 5','58','132',94),
        draw(headline,'58','295',34),
        draw(sub,'58','352',24,'0xc7d1da',REG),
        draw(foot,'58','991',24,'0xffffff',REG),
        draw('CAD VISUALIZATION / V5.6','w-tw-55','994',19,'0xaab7c1',REG),
    ])
    run('-i',ASSETS/source,'-vf',vf,'-frames:v','1',OUT/name)
card('V5_6_Single_Color_Assembly_Front.png','01_ASTROMECH_Hero.png','MEET YOUR','new desk companion','Original droid-inspired Raspberry Pi 5 case')
card('V5_6_Single_Color_Assembly_Rear_IO.png','02_ASTROMECH_IO.png','CLEANER DESK','Rear power + HDMI','Side USB and Ethernet • Accessible SD / power button')
card('V5_6_Single_Color_Assembly_Left_IO.png','03_ASTROMECH_Customize.png','MAKE IT YOURS','Four colors, four plates','Modular details • Zero mid-print color changes')
# The launch cut uses existing verified CAD animation and source artwork.
# Identical output dimensions/frame rates for a clean splice.
segments=[]
def still(name,secs,index):
    dest=OUT/f'.segment{index}.mp4'
    run('-loop','1','-i',OUT/name,'-t',secs,'-vf','scale=1440:1080,setsar=1,fps=24','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p',dest)
    segments.append(dest)
def clip(name,start,secs,index,caption):
    dest=OUT/f'.segment{index}.mp4'
    vf=','.join(['crop=1200:900:120:95','scale=1200:900','pad=1440:1080:120:90:color=0x14202b',
      'drawbox=x=0:y=0:w=iw:h=90:color=0x14202b:t=fill',
      'drawbox=x=0:y=ih-90:w=iw:h=90:color=0x14202b:t=fill',
      draw('ASTROMECH / PI 5','40','27',29,'0xf58b28'),draw(caption,'40','h-63',32),
      draw('CAD VISUALIZATION','w-tw-40','30',19,'0xaab7c1',REG),'setsar=1','fps=24'])
    run('-ss',start,'-i',ASSETS/name,'-t',secs,'-vf',vf,'-an','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p',dest)
    segments.append(dest)
still('01_ASTROMECH_Hero.png',3,0)
clip('V5_6_Exploded_Assembly_360.mp4',3,7,1,'17 printable parts. A design with character.')
still('02_ASTROMECH_IO.png',3,2)
clip('V5_6_Exploded_HAT_Assembly.mp4',11,6,3,'Designed for Pi 5 and M.2 HAT+ Standard')
still('03_ASTROMECH_Customize.png',4,4)
concat=OUT/'.segments.txt'
concat.write_text(''.join(f"file '{p}'\n" for p in segments))
run('-f','concat','-safe','0','-i',concat,'-c','copy','-movflags','+faststart',OUT/'ASTROMECH_Launch_Teaser.mp4')
for p in segments: p.unlink()
concat.unlink()
