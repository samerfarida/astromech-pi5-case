import bpy, json, math, os, tempfile
from pathlib import Path
from mathutils import Vector
work=Path(os.environ.get('PI5_MEDIA_WORK',str(Path(tempfile.gettempdir())/'pi5-v56-media')))
out=Path(os.environ.get('PI5_GUIDE_IMAGES',str(Path(__file__).resolve().parents[1]/'MakerWorld_Post_Assets'/'Guide_Illustrations')))
out.mkdir(parents=True,exist_ok=True)
scene=bpy.context.scene
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
colors={'white':(.7157,.7157,.7157),'gray':(.2502,.2502,.2502),'black':(.0212,.0212,.0212),'orange':(1,.2789,.0080),'pcb':(.055,.35,.13),'metal':(.62,.68,.72),'chip':(.055,.065,.075),'target':(.08,.92,.57)}
materials={}
for name,col in colors.items():
 m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);materials[name]=m
groups={}
def group(name):
 if name not in groups:
  g=bpy.data.objects.new(name,None);scene.collection.objects.link(g);groups[name]=g
 return groups[name]
for item in json.loads((work/'manifest.json').read_text()):
 name=item['group']
 if name in ['Pi','Cooler','HAT','SSD','Ribbon']:continue
 bpy.ops.wm.ply_import(filepath=item['file']);ob=bpy.context.object;ob.name=item['name'];ob.data.materials.append(materials['gray' if name in {'Chassis','Long antenna','Short antenna','Face accent'} else item['material']]);ob.parent=group(name)
 if name=='Dome':
  for poly in ob.data.polygons:poly.use_smooth=True
def rectangle(name,center,dimensions):
 bpy.ops.mesh.primitive_cube_add(size=1,location=center);ob=bpy.context.object;ob.dimensions=dimensions;ob.data.materials.append(materials['target']);ob.parent=group(name)
def disk(name,center,radius,depth,axis):
 bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=radius,depth=depth,location=center)
 ob=bpy.context.object;ob.rotation_euler=Vector((0,0,1)).rotation_difference(Vector(axis)).to_euler();ob.data.materials.append(materials['target']);ob.parent=group(name)
# Green marks are illustrative footprint locations within exact glue faces, not physical parts.
for x in [-30,30]:rectangle('Crown target',(x,0,114.86),(5,10,.12))
rectangle('Badge target',(17,-49.08,74),(20,.12,10))
disk('Eye target',(-8,-49.13,74),9,.12,(0,-1,0))
rectangle('Stripe target',(0,-49.08,90),(18,.12,3.4))
rectangle('Left utility target',(-49.05,0,76),(.1,19,10))
rectangle('Right utility target',(56.05,0,75),(.1,19,10))
disk('Left knee target',(-71.45,-42,14),2.5,.1,(-1,0,0));disk('Right knee target',(71.45,-42,14),2.5,.1,(1,0,0))
rectangle('Left tread target',(-62,-12,-4.94),(10,18,.12));rectangle('Right tread target',(62,-12,-4.94),(10,18,.12))
cam_data=bpy.data.cameras.new('Camera');cam=bpy.data.objects.new('Camera',cam_data);scene.collection.objects.link(cam);scene.camera=cam;cam_data.type='ORTHO';cam_data.clip_end=2000
scene.render.engine='BLENDER_WORKBENCH'
sh=scene.display.shading;sh.light='STUDIO';sh.studio_light='paint.sl';sh.color_type='MATERIAL';sh.show_shadows=True;sh.show_cavity=True;sh.cavity_type='BOTH';sh.show_specular_highlight=True;sh.background_type='WORLD';scene.world.color=(.15,.17,.20)
scene.render.resolution_x=1600;scene.render.resolution_y=1200;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.view_settings.view_transform='Standard'
def render(name,show,target,view,scale,offsets):
 for key,g in groups.items():
  g.location=offsets.get(key,(0,0,0))
  for ob in g.children:ob.hide_render=key not in show
 cam.location=Vector(target)+Vector(view);cam.rotation_euler=(-Vector(view)).to_track_quat('-Z','Y').to_euler();cam_data.ortho_scale=scale
 bpy.context.view_layer.update();scene.render.filepath=str(out/name);bpy.ops.render.render(write_still=True)
render('Antenna_Locations.png',['Crown','Crown target','Long antenna','Short antenna'],(0,0,136),(30,-105,140),110,{'Long antenna':(0,0,15),'Short antenna':(0,0,15)})
render('Front_Face_Bonding.png',['Dome','Eye','Badge','Face accent','Eye target','Badge target','Stripe target'],(0,-15,85),(25,-190,90),140,
 {'Eye':(0,-13,0),'Badge':(0,-13,0),'Face accent':(0,-13,0)})
render('Left_Utility_Panel_Bonding.png',['Dome','Utility left','Left utility target'],(-15,0,82),(-160,-90,95),142,{'Utility left':(-20,0,0)})
render('Right_Utility_Panel_Bonding.png',['Dome','Utility right','Right utility target'],(20,0,82),(160,-90,95),142,{'Utility right':(20,0,0)})
render('Left_Knee_Tread_Bonding.png',['Stand','Left knee','Left tread','Left knee target','Left tread target'],(-62,-21,12),(-185,-100,105),87,{'Left knee':(-14,0,0),'Left tread':(0,0,17)})
render('Right_Knee_Tread_Bonding.png',['Stand','Right knee','Right tread','Right knee target','Right tread target'],(62,-21,12),(185,-100,105),87,{'Right knee':(14,0,0),'Right tread':(0,0,17)})
render('Crown_Underside.png',['Crown'],(0,0,112),(30,-90,-150),95,{})
render('Accessory_Complete.png',['Dome','Chassis','Hatch','Collar','Crown','Stand','Badge','Eye','Long antenna','Short antenna','Utility left','Utility right','Face accent','Left knee','Right knee','Left tread','Right tread'],(0,0,63),(190,-380,175),240,{})
