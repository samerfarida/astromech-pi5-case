"""Blender offline render of meshes generated from exact-vendor FCStd assembly."""
import bpy, sys, gzip, json, math
from mathutils import Vector
from pathlib import Path
args=sys.argv[sys.argv.index('--')+1:]
source=Path(args[0]); root=Path(args[1])
root.mkdir(parents=True,exist_ok=True)
data=json.loads((source/'manifest.json').read_text())
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
scene=bpy.context.scene
def mat(name,rgb,metal=0,rough=.52):
    m=bpy.data.materials.new(name);m.diffuse_color=(*rgb,1);m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
    return m
colors={
 'white':((.75,.81,.82),0,.48),'dark':((.035,.063,.076),0,.46),'orange':((.95,.32,.038),0,.40),
 'pcb':((.042,.27,.105),.1,.48),'hat':((.053,.41,.19),.1,.51),'metal':((.58,.64,.68),.64,.34),
 'chip':((.055,.06,.07),.05,.49),'solder':((.69,.62,.46),.6,.34),'component':((.20,.20,.19),.15,.53),
 'brass':((.72,.47,.16),.65,.34),'ribbon':((.72,.42,.11),.10,.49),
 'power':((.05,.075,.09),0,.50),'purple':((.24,.10,.55),0,.45),'blue':((.035,.26,.62),0,.42),'amber':((.85,.49,.035),0,.44)}
materials={n:mat(n,*v) for n,v in colors.items()}
groups={}
for item in data:
    bpy.ops.wm.ply_import(filepath=str(source/item['file']))
    obj=bpy.context.object;obj.name=item['name'];obj.data.materials.append(materials[item['material']]);groups.setdefault(item['group'],[]).append(obj)
# Ground and studio lighting, dimensions in CAD millimetres.
bpy.ops.mesh.primitive_plane_add(size=1000,location=(0,0,-10.1));ground=bpy.context.object;ground.data.materials.append(mat('studio floor',(.73,.78,.83),0,.8))
world=bpy.data.worlds.new('Studio');scene.world=world;world.use_nodes=True;world.node_tree.nodes['Background'].inputs[0].default_value=(.48,.53,.63,1);world.node_tree.nodes['Background'].inputs[1].default_value=.40
def aim(obj,target):obj.rotation_euler=(Vector(target)-obj.location).to_track_quat('-Z','Y').to_euler()
def area(name,loc,power,size,target):
    light=bpy.data.lights.new(name,'AREA');light.energy=power*.48;light.shape='DISK';light.size=size
    ob=bpy.data.objects.new(name,light);scene.collection.objects.link(ob);ob.location=loc;aim(ob,target)
area('Key',(-130,-140,250),3600000,180,(0,0,25))
area('Fill',(160,90,200),2500000,170,(0,0,30))
area('Rim',(-60,200,160),1900000,120,(0,0,35))
cam_data=bpy.data.cameras.new('Camera');cam=bpy.data.objects.new('Camera',cam_data);scene.collection.objects.link(cam);scene.camera=cam;cam_data.type='ORTHO';cam_data.clip_end=2000
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=24;scene.cycles.use_denoising=True
scene.render.resolution_x=1500;scene.render.resolution_y=1100;scene.render.resolution_percentage=100
scene.view_settings.view_transform='AgX';scene.view_settings.look='AgX - Medium High Contrast';scene.render.image_settings.file_format='PNG'
def render(filename,loc,target,scale,visible):
    for name,objects in groups.items():
        for obj in objects:obj.hide_render=name not in visible
    cam.location=loc;aim(cam,target);cam_data.ortho_scale=scale
    scene.render.filepath=str(root/filename)
    bpy.ops.render.render(write_still=True)
if len(args)>2 and args[2]=='ribbon-detail':
    # Separate the illustrative cooler mesh for the diagnostic view. The trial ribbon
    # intersects the full cooler reservation; suppress the cooler and shell for visibility.
    cooler=[o for o in groups['electronics'] if o.name.startswith('Cooler illustrative')]
    groups['electronics']=[o for o in groups['electronics'] if o not in cooler]
    groups['cooler']=cooler
    render('Actual_Pi_HAT_Ribbon_Detail_raw.png',(180,70,110),(8,0,24),126,{'electronics'})
else:
    render('Actual_Pi_HAT_Cutaway_raw.png',(-215,190,145),(-8,12,18),218,{'common','electronics','cutaway'})
    render('Actual_Pi_HAT_Stack_raw.png',(-210,-156,95),(-10,5,19),201,{'common','electronics','cutaway'})
    render('Actual_Pi_HAT_Exterior_raw.png',(-240,210,177),(-8,11,48),255,{'common','exterior'})
    render('Actual_Pi_HAT_Ribbon_raw.png',(215,160,160),(7,3,22),210,{'common','electronics','cutaway'})
