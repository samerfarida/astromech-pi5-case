"""Export triangulated view geometry from the separate, exact-vendor FreeCAD study."""
import json,sys,struct,array
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App, Part
ROOT=Path(__file__).resolve().parent
OUT=Path(sys.argv[1]);OUT.mkdir(parents=True,exist_ok=True)
mode=sys.argv[2] if len(sys.argv)>2 else 'public'
D=App.openDocument(str(ROOT/('Actual_Pi5_HAT_CoolerReference_RibbonReview_V4_LOCAL_UNTESTED.FCStd' if mode=='local' else 'Actual_Pi5_HAT_RibbonReview_V4_UNTESTED.FCStd')))
V=App.Vector

def leaves(shape):
    if shape.ShapeType in ('Compound','CompSolid'):
        for child in shape.childShapes():yield from leaves(child)
    else:yield shape

meshes=[]
def emit(name, shapes, material, group, tol=.20):
    # Binary PLY avoids a very large intermediate JSON representation.
    vertices=array.array('f');faces=bytearray();counts=[0,0]
    for shape in shapes:
        pts, triangles=shape.tessellate(tol)
        offset=counts[0]
        for p in pts:vertices.extend((p.x,p.y,p.z))
        for t in triangles:faces.extend(struct.pack('<B3i',3,*(offset+i for i in t)))
        counts[0]+=len(pts);counts[1]+=len(triangles)
    if counts[1]:
        path=OUT/f"mesh_{len(meshes):03}.ply"
        header=f"ply\nformat binary_little_endian 1.0\nelement vertex {counts[0]}\nproperty float x\nproperty float y\nproperty float z\nelement face {counts[1]}\nproperty list uchar int vertex_indices\nend_header\n"
        with path.open('wb') as f:
            f.write(header.encode());vertices.tofile(f);f.write(faces)
        meshes.append(dict(name=name,file=path.name,material=material,group=group,vertices=counts[0],triangles=counts[1]))

# The vendor model is generic-colored; infer an illustrative color from the actual leaf bounds.
pi=D.getObject('Actual_Raspberry_Pi_5_vendor_STEP').Shape
buckets={}
for s in leaves(pi):
    b=s.BoundBox
    # Suppress sub-millimetre details for the image only; the FCStd retains every solid.
    if sorted((b.XLength,b.YLength,b.ZLength))[1]<0.8:
        continue
    if b.XLength>80 and b.YLength>50 and b.ZLength<3: mat='pcb'
    elif b.XMin<-41 or b.YMax>27.5:mat='metal'
    elif b.ZLength<.7 or max(b.XLength,b.YLength)<2.2:mat='solder'
    elif b.ZMin>15.6 and max(b.XLength,b.YLength)>5:mat='chip'
    else:mat='component'
    buckets.setdefault(mat,[]).append(s)
for mat,shapes in buckets.items():emit('Actual Pi 5 '+mat,shapes,mat,'electronics',.35)

# Official HAT+ vendor geometry. Its major board and connector shapes are retained,
# with sub-millimetre display details suppressed using the same criterion as the Pi.
hat=D.getObject('Actual_Raspberry_Pi_M2_HAT_Standard_vendor_STEP').Shape
hat_groups={}
for shape in leaves(hat):
    b=shape.BoundBox
    if sorted((b.XLength,b.YLength,b.ZLength))[1]<.8:continue
    if b.XLength>60 and b.YLength>50 and b.ZLength<3:material='hat'
    elif max(b.XLength,b.YLength)>10:material='chip'
    elif b.ZMin<31.6:material='metal'
    else:material='component'
    hat_groups.setdefault(material,[]).append(shape)
for material,shapes in hat_groups.items():emit('Actual M.2 HAT+ '+material,shapes,material,'electronics',.25)

# The rear and left are opened only for visibility, retaining the original floor and mounting posts.
ch=Part.read(str(ROOT/'Chassis_V4_UNTESTED.step'))
# Most of each rear/left outer wall is removed in the view, leaving upright internal mounting bosses.
cut=ch.cut(Part.makeBox(130,15,70,V(-65,29,5))).cut(Part.makeBox(13,120,70,V(-55,-60,5)))
# The view-specific cut intersects the perimeter only, not the actual electronics.
emit('Cutaway shell',[cut],'white','cutaway')
emit('Stand',[D.getObject('Stand').Shape],'dark','common')
# Full exterior as-exported assembled case, split by each top-level solid. Material inferred from bounds.
a=Part.read(str(ROOT/'Astromech_Assembly_V4_UNTESTED.step'))
for i,s in enumerate(a.Solids):
    b=s.BoundBox
    if b.ZMin < -9: continue  # stand already present
    # Exported solid order follows the Text-to-CAD component order.
    mat={0:'white',1:'dark',2:'orange',3:'white',4:'dark',6:'orange',7:'orange'}[i]
    emit('Exterior part '+str(i),[s],mat,'exterior')
# HAT and SSD proxy boards within nominal allowances, actual FreeCAD plug meshes and spacers.
for obj in D.Objects:
    n=obj.Name
    if n.startswith('Plug_'):
        mat='purple' if 'HDMI' in n else 'amber' if 'Ethernet' in n else 'blue' if 'USB_A' in n else 'power'
        emit(n,[obj.Shape],mat,'common')
    elif n.startswith('Shared_HAT_spacer'):emit(n,[obj.Shape],'brass','electronics')
    elif n=='Trial_PCIe_ribbon_route':emit(n,[obj.Shape],'ribbon','electronics')
# Visible fin/SSD representations intentionally respect the saved reference envelope.
def box(cx,cy,z,w,d,h):return Part.makeBox(w,d,h,V(cx-w/2,cy-d/2,z))
if mode=='local':
    cooler=D.getObject('Third_party_Cooler_aligned_reference').Shape
    emit('Cooler detailed heatsink reference',[cooler.Solids[0]],'metal','electronics',.20)
    emit('Cooler detailed blower reference',cooler.Solids[1:4],'dark','electronics',.20)
    emit('Cooler detailed fasteners reference',cooler.Solids[4:],'metal','electronics',.20)
else:
    # Original display-only drawing-based silhouette, independent of third-party geometry.
    # Calibrated to the official 63.5 x 42.5 plan drawing and aligned with the Pi mounting holes.
    def xy(u,v):
        return (39-(u-259)*63.5/375,18.5+(v-517)*42.5/251)
    def plan(points,z,h):
        p=[V(*xy(u,v),z) for u,v in points];p.append(p[0]);return Part.Face(Part.makePolygon(p)).extrude(V(0,0,h))
    outline=[(279,283),(407,283),(418,289),(579,289),(578,284),(601,280),(616,290),(616,449),(610,464),(579,466),(510,466),(462,517),(449,520),(278,520),(265,534),(250,532),(241,518),(248,504),(279,469)]
    base=plan(outline,20.15,1.8)
    fins=[base]
    for u in range(283,400,18):
        edge=plan([(u,286),(u+4,286),(u+4,518),(u,518)],21.95,6.9)
        fins.append(edge.common(plan(outline,21.95,6.9)))
    emit('Cooler illustration independent drawing profile',fins,'metal','electronics')
    cover=plan([(400,289),(578,289),(578,467),(400,467)],21.95,7.0)
    cx,cy=xy(489,378)
    cover=cover.cut(Part.makeCylinder(10.35,12,V(cx,cy,20.9)))
    emit('Cooler illustration blower housing',[cover],'dark','electronics')
    rotor=[Part.makeCylinder(4,1.4,V(cx,cy,27.1))]
    for i in range(7):
        blade=box(cx+5.7,cy,27.0,7,2.0,1.2)
        blade.rotate(V(cx,cy,27),V(0,0,1),i*360/7);rotor.append(blade)
    emit('Cooler illustration blower vanes',rotor,'dark','electronics')
    pins=[]
    for x,y in [(39,18.5),(-19,-18.5)]:
        pins.append(Part.makeCylinder(2.5,1.4,V(x,y,28.95)))
    emit('Cooler illustration mounting heads',pins,'metal','electronics')
ssd=D.getObject('SSD_2242_exposed_allowance').Shape.BoundBox
cx=(ssd.XMin+ssd.XMax)/2;cy=(ssd.YMin+ssd.YMax)/2
emit('SSD illustrative board',[box(cx,cy,ssd.ZMin,ssd.XLength,ssd.YLength,.8)],'pcb','electronics')
emit('SSD illustrative chips',[box(cx+dx,cy,ssd.ZMin+.8,9,14,4) for dx in (-12,0,12)],'chip','electronics')
(OUT/'manifest.json').write_text(json.dumps(meshes,indent=2))
print('mesh groups:',len(meshes),'vertices:',sum(m['vertices'] for m in meshes),'triangles:',sum(m['triangles'] for m in meshes))
App.closeDocument(D.Name)
