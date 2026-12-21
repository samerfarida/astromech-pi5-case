import sys,math,json,struct,array,shutil,tempfile,os
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App, Part
V=App.Vector
root=Path(__file__).resolve().parents[1];project=root.parent;out=Path(os.environ.get('PI5_MEDIA_WORK',str(Path(tempfile.gettempdir())/'pi5-v56-media')));out.mkdir(parents=True,exist_ok=True)
retained=project/'Hardware_References_LOCAL'/'Preview_Meshes_LOCAL'
retained.mkdir(exist_ok=True)
items=[]
def emit(name,shapes,material,group,tol=.13):
 vertices=array.array('f'); faces=bytearray();count=0
 for s in shapes:
  pts,tri=s.tessellate(tol);off=len(vertices)//3
  vertices.extend(v for p in pts for v in (p.x,p.y,p.z))
  for t in tri:faces.extend(struct.pack('<B3i',3,*(off+i for i in t)))
  count+=len(tri)
 if not count:return
 f=out/f'model_{len(items):02}.ply'
 with f.open('wb') as h:
  h.write(f'ply\nformat binary_little_endian 1.0\nelement vertex {len(vertices)//3}\nproperty float x\nproperty float y\nproperty float z\nelement face {count}\nproperty list uchar int vertex_indices\nend_header\n'.encode());vertices.tofile(h);h.write(faces)
 items.append(dict(name=name,file=str(f),material=material,group=group))
case=Part.read(str(root/'Optional_Explorer_Assembly_V5_6_UNTESTED.step'))
names=['Chassis','Hatch','Collar','Dome','Crown','Stand','Badge','Eye','Long antenna','Short antenna','Utility left','Utility right','Face accent','Left knee','Right knee','Left tread','Right tread']
groups=['Chassis','Hatch','Collar','Dome','Crown','Stand','Badge','Eye','Long antenna','Short antenna','Utility left','Utility right','Face accent','Left knee','Right knee','Left tread','Right tread']
colors=['white','black','orange','white','black','black','orange','orange','black','black','orange','orange','black','orange','orange','orange','orange']
assert len(case.Solids)==17,len(case.Solids)
for s,n,c,g in zip(case.Solids,names,colors,groups):emit(n,[s],c,g);print(n,s.BoundBox,flush=True)
hat=Part.read(str(root/'vendor_hat/rpi_m2-m-key-hat.step'))
hat.translate(V(-42.5,-28,31.276));hat.rotate(V(0,0,0),V(0,0,1),180)
hs={'pcb':[],'chip':[],'metal':[]}
for s in hat.Solids:
 b=s.BoundBox
 if b.XLength>60 and b.YLength>50 and b.ZLength<3:hs['pcb'].append(s)
 elif sorted([b.XLength,b.YLength,b.ZLength])[1]>.35:hs['metal' if b.ZLength>4 else 'chip'].append(s)
for c,s in hs.items():emit('Official HAT+ '+c,s,c,'HAT')
delta=-.324
emit('Illustrative SSD PCB',[Part.makeBox(38,22,1.1,V(-18.5,-11.5,34.55+delta))],'pcb','SSD')
emit('Illustrative SSD chips',[Part.makeBox(12,14,1.1,V(x,-7.5,35.65+delta)) for x in [-16,0]],'chip','SSD')
x0=40.2;z0=19.4;r=3.5;zend=33.9+delta;zt=zend-r;mouth=36.325;t=.3;y=-2
outer=[(x0+t/2,z0),(x0+t/2,zt)];inner=[(x0-t/2,z0),(x0-t/2,zt)]
for i in range(1,25):
 a=math.pi/2*i/24
 outer.append((x0-r+(r+t/2)*math.cos(a),zt+(r+t/2)*math.sin(a)))
 inner.append((x0-r+(r-t/2)*math.cos(a),zt+(r-t/2)*math.sin(a)))
outer.append((mouth,zend+t/2));inner.append((mouth,zend-t/2))
poly=[V(x,y-4.5,z) for x,z in outer+inner[::-1]];poly.append(poly[0])
emit('Trial PCIe ribbon',[Part.Face(Part.makePolygon(poly)).extrude(V(0,9,0))],'ribbon','Ribbon')
# Use the retained display-only hardware meshes when available.
if (retained/'mesh_manifest.json').exists():
 for item in json.loads((retained/'mesh_manifest.json').read_text()):
  item=dict(item)
  item['file']=str(retained/item['file'])
  items.append(item)
else:
 # Regenerate from local aligned references; no network download is performed.
 vendor=project/'open_source_repo'/'vendor'/'rpi-5b_no_graphics.step'
 if not vendor.exists():vendor=project/'vendor'/'rpi-5b_no_graphics.step'
 pi=Part.read(str(vendor));pi.translate(V(-42.5,-28,13.97));pi.rotate(V(0,0,0),V(0,0,1),180)
 cool=Part.read(str(project/'Hardware_References_LOCAL'/'Adafruit_Cooler_aligned_LOCAL_REFERENCE.step'))
 board_index=next(i for i,s in enumerate(pi.Solids) if s.BoundBox.XLength>84 and s.BoundBox.YLength>55 and s.BoundBox.ZLength<3)
 emit('Official Raspberry Pi 5 PCB',[pi.Solids[board_index]],'pcb','Pi')
 large={'metal':[],'chip':[]}
 for i,s in enumerate(pi.Solids):
  if i==board_index:continue
  b=s.BoundBox
  if sorted((b.XLength,b.YLength,b.ZLength))[1]<.8:continue
  large['metal' if b.XMin<-41 or b.YMax>27.5 else 'chip'].append(s)
 for color,shapes in large.items():emit('Vendor Pi '+color,shapes,color,'Pi',.22)
 emit('Detailed cooler sink',cool.Solids[:1],'metal','Cooler')
 emit('Detailed cooler fan',cool.Solids[1:4],'chip','Cooler')
 emit('Detailed cooler hardware',[s for i,s in enumerate(cool.Solids) if i>=6],'metal','Cooler')
 emit('Actual cooler push-pin A',[cool.Solids[4]],'orange','Cooler')
 emit('Actual cooler push-pin B',[cool.Solids[5]],'orange','Cooler')
(out/'manifest.json').write_text(json.dumps(items,indent=2))
