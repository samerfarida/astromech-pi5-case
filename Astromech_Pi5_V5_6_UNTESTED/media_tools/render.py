import bpy,sys,json,math,os,tempfile
from mathutils import Vector
from pathlib import Path
project=Path(__file__).resolve().parents[2]
root=Path(os.environ.get('PI5_MEDIA_WORK',str(Path(tempfile.gettempdir())/'pi5-v56-media')))
scene=bpy.context.scene
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
colors={'white':(.7157,.7157,.7157),'gray':(.2502,.2502,.2502),'black':(.0212,.0212,.0212),'orange':(1,.2789,.0080),'pcb':(.055,.35,.13),'metal':(.62,.68,.72),'chip':(.055,.065,.075),'brass':(.92,.58,.13),'ribbon':(.90,.76,.42),'m3':(.24,.46,.70),'stock':(.68,.76,.83)}
materials={}
for name,col in colors.items():
 m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);materials[name]=m
groups={}
def add_group(name):
 g=bpy.data.objects.new(name,None);scene.collection.objects.link(g);groups[name]=g;return g
for item in json.loads((root/'manifest.json').read_text()):
 g=item['group'];parent=groups.get(g) or add_group(g)
 bpy.ops.wm.ply_import(filepath=item['file']);ob=bpy.context.object;ob.name=item['name'];ob.data.materials.append(materials['gray' if g in {'Chassis','Long antenna','Short antenna','Face accent'} else item['material']]);ob.parent=parent
 if item['name']=='Dome':
  for poly in ob.data.polygons:poly.use_smooth=True
N=48
def ring_mesh(name,rows,material):
 verts=[];faces=[]
 for z,r,kind in rows:
  for i in range(N):
   a=2*math.pi*i/N;radius=r
   if kind=='hex':radius=r*math.cos(math.pi/6)/math.cos((a+math.pi/6)%(math.pi/3)-math.pi/6)
   if kind=='knurl':radius=r-(.15 if i%2 else 0)
   verts.append((radius*math.cos(a),radius*math.sin(a),z))
 for j in range(len(rows)):
  k=(j+1)%len(rows)
  for i in range(N):
   ii=(i+1)%N;faces.append((j*N+i,j*N+ii,k*N+ii,k*N+i))
 mesh=bpy.data.meshes.new(name);mesh.from_pydata(verts,[],faces);mesh.update();mesh.materials.append(materials[material]);return mesh
def insert_mesh(name,r,inner,length):
 return ring_mesh(name,[(0,inner,'circle'),(0,r-.2,'circle'),(.35,r,'knurl'),(length/2-.25,r,'knurl'),(length/2,r-.15,'circle'),(length/2+.25,r,'knurl'),(length-.35,r,'knurl'),(length,r-.2,'circle'),(length,inner,'circle')],'brass')
def screw_mesh(name,d,l,head_r,head_h,mat):
 r=d/2;socket=max(.55,r*.87)
 rows=[(-head_h,head_r-.15,'circle'),(-head_h+.15,head_r,'circle'),(0,head_r,'circle'),(0,r,'circle')]
 for i in range(int((l-.25)/.5)):rows += [(i*.5+.13,r-.12,'circle'),(i*.5+.32,r,'circle')]
 rows.extend([(l-.2,r,'circle'),(l,r-.2,'circle'),(l,.03,'circle'),(-head_h+.65,.03,'circle'),(-head_h+.65,socket,'hex'),(-head_h,socket,'hex')])
 return ring_mesh(name,rows,mat)
def spacer_mesh():
 rows=[(-16,1.25,'circle'),(-16,2.5,'hex'),(-.2,2.5,'hex'),(0,2.3,'hex'),(0,1.25,'circle')]
 for i in range(11):rows.extend([(i*.5+.13,1.13,'circle'),(i*.5+.32,1.25,'circle')])
 rows.extend([(6,1.04,'circle'),(6,.03,'circle'),(-12,.03,'circle'),(-12,1.25,'circle')])
 return ring_mesh('Replacement M2.5 spacer 16 mm body / 6 mm male stud',rows,'brass')
insert3=insert_mesh('M3 insert',2.1,1.5,5)
insert25=insert_mesh('M2.5 insert',1.8,1.25,4)
m3_8=screw_mesh('M3 x 8',3,8,3,3.2,'m3');m3_10=screw_mesh('M3 x 10',3,10,3,3.2,'m3');m3_12=screw_mesh('M3 x 12',3,12,3,3.2,'m3')
pi_screw=screw_mesh('M2.5 x 6',2.5,6,2.25,2.5,'stock');upper=screw_mesh('Supplied HAT upper screw illustrative',2.5,4,2.25,1.7,'stock')
ssd=screw_mesh('Supplied drive screw illustrative',2,3,2,1.3,'stock')
positions={}
def set_fasteners(name,mesh,locations,axis):
 parent=add_group(name);direction=Vector(axis)
 for idx,p in enumerate(locations):
  ob=bpy.data.objects.new(f'{name} {idx+1}',mesh);scene.collection.objects.link(ob);ob.parent=parent;ob.location=p;ob.rotation_euler=Vector((0,0,1)).rotation_difference(direction).to_euler()
 positions[name]=direction
seam=[(28,-43),(-28,-43),(-40,34),(40,34)]
pcb=[(39,24.5),(39,-24.5),(-19,24.5),(-19,-24.5)]
front=[(x,z) for x in (-27,27) for z in (19,46)]
set_fasteners('Top inserts',insert3,[(x,y,57) for x,y in seam],(0,0,-1))
set_fasteners('Bottom inserts',insert3,[(x,y,0) for x,y in seam],(0,0,1))
set_fasteners('Front inserts',insert3,[(x,-49,z) for x,z in front],(0,1,0))
set_fasteners('Pi inserts',insert25,[(x,y,14) for x,y in pcb],(0,0,-1))
set_fasteners('Pi screws',pi_screw,[(x,y,15.276) for x,y in pcb],(0,0,-1))
set_fasteners('Pi spacers',spacer_mesh(),[(x,y,15.276) for x,y in pcb],(0,0,-1))
set_fasteners('HAT screws',upper,[(x,y,32.676) for x,y in pcb],(0,0,-1))
set_fasteners('SSD screw',ssd,[(-18.5,-.5,35.326)],(0,0,-1))
set_fasteners('Dock screws',m3_12,[(x,y,-7.1) for x,y in seam],(0,0,1))
set_fasteners('Hatch screws',m3_8,[(x,-51.6,z) for x,z in front],(0,1,0))
set_fasteners('Dome screws',m3_10,[(x,y,63) for x,y in seam],(0,0,-1))
cam_data=bpy.data.cameras.new('Camera');cam=bpy.data.objects.new('Camera',cam_data);scene.collection.objects.link(cam);scene.camera=cam;cam_data.type='ORTHO';cam_data.clip_end=2000
scene.render.engine='BLENDER_WORKBENCH'
sh=scene.display.shading;sh.light='STUDIO';sh.studio_light='paint.sl';sh.color_type='MATERIAL';sh.show_shadows=True;sh.show_cavity=True;sh.cavity_type='BOTH';sh.show_specular_highlight=True;sh.background_type='WORLD';scene.world.color=(.14,.16,.19)
scene.render.resolution_x=1280;scene.render.resolution_y=960;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='JPEG';scene.render.image_settings.quality=93;scene.view_settings.view_transform='Standard'
case_names=['Chassis','Hatch','Collar','Dome','Crown','Stand','Badge','Eye','Long antenna','Short antenna','Utility left','Utility right','Face accent','Left knee','Right knee','Left tread','Right tread']
dome=['Dome','Badge','Eye','Utility left','Utility right','Face accent']
crown=['Crown','Long antenna','Short antenna']
stand=['Stand','Left knee','Right knee','Left tread','Right tread']
all_inserts=['Top inserts','Bottom inserts','Front inserts','Pi inserts']
all_m3=['Dock screws','Hatch screws','Dome screws']
bare=['Pi','Cooler','Pi screws']
hat=['Pi','Cooler','Pi spacers','HAT','HAT screws','Ribbon','SSD','SSD screw']
def ease(v):t=max(0,min(1,v));return t*t*(3-2*t)
def stage(title,desc,note,show,target,view,scale,duration=3.5,motions=(),hide_until=(),orbit=0):
 return dict(title=title,desc=desc,note=note,show=show,target=target,view=view,scale=scale,duration=duration,motions=motions,hide_until=hide_until,orbit=orbit)
def slide(names,offset,start=.12,end=.82):
 if isinstance(names,str):names=[names]
 return (names,offset,start,end)
def fast(name,distance,start=.18,end=.82):
 return slide(name,(-positions[name]*distance)[:],start,end)
def pose(ch,p):
 for name,g in groups.items():
  g.location=(0,0,0)
  visible=name in ch['show']
  for ns,t in ch['hide_until']:
   if name in ns and p<t:visible=False
  for ob in g.children:ob.hide_render=not visible
 for names,offset,start,end in ch['motions']:
  for n in names:groups[n].location+=Vector(offset)*(1-ease((p-start)/(end-start)))
 view=Vector(ch['view'])
 if ch['orbit']:view.rotate(__import__('mathutils').Quaternion((0,0,1),math.radians(ch['orbit']*p)))
 target=Vector(ch['target']);scale=ch['scale']
 if ch['title']=='Close the enclosure':
  zoom=ease((p-.60)/.40);target.z-=38*zoom;scale-=115*zoom
 cam.location=target+view;cam.rotation_euler=(-view).to_track_quat('-Z','Y').to_euler();cam_data.ortho_scale=scale
 bpy.context.view_layer.update()
top=(25,-65,240);bot=(35,-100,-190);frontview=(75,-220,45);side=(135,-220,155)
m2insert=stage('Heat-set four M2.5 inserts','4 × M2.5 × 4 mm  •  Top-entry blind sockets in the four Pi posts','Ø3.3 mm M2.5 pilot and Ø4.0 mm M3 pilot passed the user’s coupon fit. Install inserts before electronics.',
 ['Chassis','Pi inserts'],(0,0,27),top,180,motions=[fast('Pi inserts',32)])
cooler_attach=stage('Fit the official Active Cooler','Seat its two own spring-loaded push pins, then connect the fan lead.','Optional for bare Pi. Remove pad films and follow Raspberry Pi installation instructions.',
 ['Pi','Cooler'],(8,0,26),(70,-145,150),125,motions=[slide('Cooler',(0,0,22))])
lower_pi=stage('Lower the Pi into the chassis','Rear: power and HDMI  •  Left: USB and Ethernet  •  Right: SD and power button','Four mounting holes align with the new brass insert posts. Keep the two cooler pin reliefs clear.',
 ['Chassis','Pi','Cooler','Pi inserts','Top inserts'],(0,0,29),top,185,motions=[slide(['Pi','Cooler'],(0,0,42))])
bare_mount=stage('Option A: secure the Pi from above','4 × M2.5 × 6 mm screws through the Pi PCB into the four inserts.','Verify actual head size and tip clearance; start by hand and tighten evenly.',
 ['Chassis','Pi','Cooler','Pi inserts','Pi screws','Top inserts'],(0,0,28),top,185,motions=[fast('Pi screws',28)])
hat_mount=stage('Option B: fit four male-to-female standoffs','M2.5  •  16 mm body / 6 mm male stud / max Ø5 mm body envelope','Studs pass through the Pi board into its brass inserts. Verify thread, depth and tool access.',
 ['Chassis','Pi','Cooler','Pi inserts','Pi spacers','Top inserts'],(0,0,35),top,185,motions=[fast('Pi spacers',32)])
seat_hat=stage('Seat the official M.2 HAT+ Standard','Fit its supplied GPIO stacking header and PCIe ribbon; lower onto the four standoffs.','Actual HAT CAD; header mating and ribbon insertion are simplified. Check cooler gap physically.',
 ['Chassis','Pi','Cooler','Pi inserts','Pi spacers','HAT','Top inserts'],(0,0,35),top,180,motions=[slide('HAT',(0,0,43))])
hat_screws=stage('Secure the HAT to the standoffs','4 × compatible supplied upper HAT screws  •  Tighten by hand.','Ensure the connector mates fully; 0.132–0.456 mm modeled cooler gap requires a physical check.',
 ['Pi','Cooler','Pi spacers','HAT','HAT screws'],(6,0,26),top,123,motions=[fast('HAT screws',22)])
ssd_stage=stage('Fit the SSD and route the PCIe ribbon','2230 or 2242 drive supported by the HAT; use its supplied retaining screw.','SSD, screw and ribbon shapes are illustrative. Trial ribbon bend 3.5 mm; verify real connector latches and fit.',
 ['Pi','Cooler','Pi spacers','HAT','HAT screws','SSD','SSD screw','Ribbon'],(7,0,28),(125,-150,170),130,motions=[slide('SSD',(0,0,21),.14,.44),fast('SSD screw',27,.46,.83),slide('Ribbon',(6,0,10),.12,.7)],hide_until=[(['Ribbon'],.2)])
def closing(mode):
 elec=bare if mode=='bare' else hat
 return stage('Close the enclosure','Fit stand and hatch, clamp collar and dome, then fit crown and adhesive details.','Use the separate fastener video for every M3 screw location. Check cable access and airflow physically.',
  case_names+elec+all_inserts+all_m3,(0,0,103),side,445,duration=5,
  motions=[slide(stand,(0,0,-22),.05,.25),slide('Dock screws',(0,0,-30),.12,.30),slide('Hatch',(0,-40,0),.10,.34),slide('Hatch screws',(0,-48,0),.25,.45),slide('Collar',(0,0,32),.25,.47),slide(dome,(0,0,58),.35,.60),slide('Dome screws',(0,0,110),.61,.80),slide(crown,(0,0,104),.81,.98)])
def finale(mode):
 return stage('Assembly complete — V5.6','Independent Pi mounting  •  rear power / HDMI  •  side USB / Ethernet','CAD visualization only. Physical mounting, plug fit, retention and thermal testing are pending.',
 case_names+(bare if mode=='bare' else hat)+all_inserts+all_m3,(0,0,65),side,330,duration=3,orbit=25)
videos={}
videos['bare']=[m2insert,cooler_attach,lower_pi,bare_mount,closing('bare'),finale('bare')]
videos['hat']=[m2insert,cooler_attach,lower_pi,hat_mount,seat_hat,hat_screws,ssd_stage,closing('hat'),finale('hat')]
videos['fasteners']=[
 stage('01 / 12   Heat-set four top M3 inserts','4 × M3 × 5 mm inserts  •  Four upper chassis posts','Coupon fit: Ø4.0 mm M3 and Ø3.3 mm M2.5. Install with electronics removed; cool before assembly.',
 ['Chassis','Top inserts'],(0,0,38),top,185,motions=[fast('Top inserts',24)]),
 stage('02 / 12   Heat-set four bottom M3 inserts','4 × M3 × 5 mm inserts  •  Four underside corner sockets','These receive the stand screws. Fit flush at all four locations.',
 ['Chassis','Top inserts','Bottom inserts'],(0,0,20),bot,210,motions=[fast('Bottom inserts',22)]),
 stage('03 / 12   Heat-set four front M3 inserts','4 × M3 × 5 mm inserts  •  Four front hatch sockets','Keep the opening clear and remove any melted plastic from the threads.',
 ['Chassis','Front inserts'],(0,-22,31),frontview,165,motions=[fast('Front inserts',22)]),
 dict(m2insert,title='04 / 12   Heat-set four M2.5 board inserts'),
 dict(bare_mount,title='05 / 12   Option A: four M2.5 × 6 mm screws'),
 dict(hat_mount,title='06 / 12   Option B: four male-to-female standoffs'),
 dict(hat_screws,title='07 / 12   Option B: four upper HAT screws'),
 dict(ssd_stage,title='08 / 12   Option B: one supplied SSD screw'),
 stage('09 / 12   Attach the stand','4 × M3 × 12 mm screws  •  Drive upward through the stand counterbores.','Complete the Pi mounting and test actual clearance before attaching the dock.',
 ['Chassis']+stand+['Bottom inserts','Dock screws'],(0,0,0),bot,225,motions=[slide(stand,(0,0,-18),.08,.35),fast('Dock screws',30,.35,.82)]),
 stage('10 / 12   Secure the front hatch','4 × M3 × 8 mm screws  •  Four front inserts','Seat the hatch against the chassis, then hand-tighten the screws.',
 ['Chassis']+stand+['Hatch','Front inserts','Hatch screws'],(0,-27,25),frontview,183,motions=[slide('Hatch',(0,-22,0),.08,.35),fast('Hatch screws',32,.35,.85)]),
 stage('11 / 12   Secure the dome and collar','4 × M3 × 10 mm screws  •  Drop through the four 37 mm guide tubes.','Clear support first. Use a long hand driver, shaft max Ø6.4 mm.',
 ['Chassis','Hatch','Collar']+stand+dome+['Dome screws','Hatch screws','Top inserts'],(0,0,68),(15,-60,210),240,motions=[slide('Collar',(0,0,12),.02,.22),slide(dome,(0,0,25),.1,.38),fast('Dome screws',72,.40,.88)]),
 stage('12 / 12   All fastener locations covered','16 enclosure inserts: 12 × M3 + 4 × M2.5. Twelve M3 screws, plus selected Pi hardware.','Crown and cosmetic details use removable tape/adhesive. No hinge hardware. Physical validation pending.',
 case_names+bare+all_inserts+all_m3,(0,0,65),side,330,duration=3,orbit=20)]
# Exterior is rendered in a single continuous 360-degree sequence.
explosion={
 'Chassis':(0,0,0),'Stand':(0,0,-25),'Hatch':(0,-57,0),'Collar':(0,0,29),'Dome':(0,0,61),'Crown':(0,0,90),
 'Badge':(7,-45,61),'Eye':(-8,-48,61),'Utility left':(-50,0,61),'Utility right':(50,0,61),'Face accent':(0,-43,68),
 'Long antenna':(25,0,108),'Short antenna':(-25,0,108),'Left knee':(-32,-10,-25),'Right knee':(32,-10,-25),'Left tread':(-25,8,-25),'Right tread':(25,8,-25)
}
def exterior_pose(p):
 for name,g in groups.items():
  for o in g.children:o.hide_render=name not in case_names
  g.location=Vector(explosion.get(name,(0,0,0)))*(ease(p/.2)*(1-ease((p-.8)/.2)))
 view=Vector((210,-380,185));view.rotate(__import__('mathutils').Quaternion((0,0,1),math.radians(360*p)))
 target=Vector((0,0,65+45*ease(p/.2)*(1-ease((p-.8)/.2))))
 cam.location=target+view;cam.rotation_euler=(-view).to_track_quat('-Z','Y').to_euler()
 cam_data.ortho_scale=330+120*ease(p/.2)*(1-ease((p-.8)/.2));bpy.context.view_layer.update()
def snap(path):
 scene.render.filepath=str(path);bpy.ops.render.render(write_still=True)
def overview(mode):
 elec=bare if mode=='bare' else hat
 motions=[slide(stand,(0,0,-12),1,2),slide('Hatch',(0,-63,0),1,2),slide('Collar',(-68,-43,18),1,2),
      slide(dome,(118,65,-24),1,2),slide(crown,(118,65,-10),1,2),slide('Pi inserts',(0,0,14),1,2),
      slide('Pi',(0,0,40),1,2),slide('Cooler',(0,0,59),1,2)]
 if mode=='bare':
  motions+=[slide('Pi screws',(0,0,85),1,2)]
 else:
  motions+=[slide('Pi spacers',(0,0,73),1,2),slide('HAT',(0,0,104),1,2),slide('HAT screws',(0,0,133),1,2),
      slide('SSD',(0,0,126),1,2),slide('SSD screw',(0,0,144),1,2)]
 show=case_names+elec+['Pi inserts','Top inserts','Bottom inserts','Front inserts']
 if mode=='hat':show=[n for n in show if n!='Ribbon']
 return stage('Complete exploded assembly','V5.6 new M2.5 inserts and mounting hardware','CAD illustration; check actual fit.',show,(28,0,81),(220,-380,240),405,motions=motions)
def cable_overview():
 source=project/'Hardware_References_LOCAL'/'Preview_Meshes_LOCAL'/'Plug_Heads_LOCAL'
 items=json.loads((source/'manifest.json').read_text())
 palette={'power':(.08,.12,.18),'purple':(.55,.37,.79),'amber':(.91,.58,.12),'blue':(.12,.40,.77)}
 for item in items:
  if not item['name'].startswith('Plug_'):continue
  name=item['name'];g=add_group(name);mat=bpy.data.materials.new(name);mat.diffuse_color=(*palette[item['material']],1)
  bpy.ops.wm.ply_import(filepath=str(source/item['file']));ob=bpy.context.object;ob.name=name;ob.data.materials.append(mat);ob.parent=g
  pts=[v.co for v in ob.data.vertices];xmin=min(q.x for q in pts);xmax=max(q.x for q in pts);ymin=min(q.y for q in pts);ymax=max(q.y for q in pts);zmin=min(q.z for q in pts);zmax=max(q.z for q in pts)
  rear=name.startswith(('Plug_1','Plug_2','Plug_3'));p=Vector(((xmin+xmax)/2,ymax,(zmin+zmax)/2)) if rear else Vector((xmin,(ymin+ymax)/2,(zmin+zmax)/2))
  direction=Vector((0,1,0)) if rear else Vector((-1,0,0))
  curve=bpy.data.curves.new(name+' illustrative cable','CURVE');curve.dimensions='3D';curve.bevel_depth=1.65;curve.bevel_resolution=3;curve.resolution_u=12
  sp=curve.splines.new('BEZIER');sp.bezier_points.add(2)
  for bp,co in zip(sp.bezier_points,[p,p+direction*12,p+direction*27+Vector((0,0,-4))]):bp.co=co;bp.handle_left_type='AUTO';bp.handle_right_type='AUTO'
  cable=bpy.data.objects.new(name+' illustrative cable',curve);scene.collection.objects.link(cable);cable.parent=g;cable.data.materials.append(mat)
 show=['Chassis','Hatch']+stand+hat+all_inserts+['Dock screws','Hatch screws']+[n for n in groups if n.startswith('Plug_')]
 ch=stage('All eight modeled cables','Rear USB-C and micro-HDMI; left Ethernet and USB.','Plug heads from the previous exact leg audit; cable tails illustrative.',show,(0,5,21),(-235,350,245),260)
 pose(ch,0);snap(root/'io_overview.jpg')
 show=case_names+hat+all_inserts+all_m3+[n for n in groups if n.startswith('Plug_')]
 ch=stage('Assembled rear and left IO','Rear USB-C and micro-HDMI; left Ethernet and USB.','Real cable fit depends on plug boots, latches and cable load.',show,(0,5,64),(-240,350,175),280)
 pose(ch,0);snap(root/'io_assembled.jpg')

if '--io' in sys.argv:
 cable_overview()
elif '--repair' in sys.argv:
 for name,chapters in videos.items():
  frame=0
  for ch in chapters:
   count=round(ch['duration']*10)
   if ch['title'] in ['Option A: secure the Pi from above','Option B: fit four male-to-female standoffs','Close the enclosure','05 / 12   Option A: four M2.5 × 6 mm screws','06 / 12   Option B: four male-to-female standoffs']:
    for j in range(count):
     pose(ch,j/max(1,count-1));snap(root/name/f'frame_{frame+j:04}.jpg')
   frame+=count
 for n in ['bare','hat']:
  pose(overview(n),0);snap(root/f'overview_{n}.jpg')
elif '--test' in sys.argv:
 for n,chapter in [('insert',m2insert),('pi',bare_mount),('spacer',hat_mount),('hat',seat_hat),('ssd',ssd_stage),('close',closing('hat')),('fastener_dome',videos['fasteners'][10])]:
  pose(chapter,.08);snap(root/f'test_{n}.jpg')
 exterior_pose(.40);snap(root/'test_exterior.jpg')
else:
 fps=10
 media={}
 for name,chapters in videos.items():
  folder=root/name;folder.mkdir(exist_ok=True)
  metadata=[];frame=0
  for i,ch in enumerate(chapters):
   count=round(ch['duration']*fps)
   metadata.append({k:ch[k] for k in ['title','desc','note','duration']})
   for j in range(count):
    pose(ch,j/max(1,count-1));snap(folder/f'frame_{frame:04}.jpg');frame+=1
  media[name]=metadata
 folder=root/'exterior';folder.mkdir(exist_ok=True)
 for i in range(140):exterior_pose(i/139);snap(folder/f'frame_{i:04}.jpg')
 media['exterior']=[dict(title='Exploded enclosure — all 17 printed pieces',desc='Four single-color plates: 1 white dome  •  2 black stand and vents  •  3 orange accents  •  4 gray enclosure and antennas.',note='All 17 printable parts. No coupon included. See the Pi-only, HAT and fastener videos for mounting hardware.',duration=14)]
 for n in ['bare','hat']:
  pose(overview(n),0);snap(root/f'overview_{n}.jpg')
 (root/'chapters.json').write_text(json.dumps(media,indent=2)+'\n')
