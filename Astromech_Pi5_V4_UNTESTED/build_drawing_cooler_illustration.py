"""Replace the gross cooler allowance with an independent, drawing-based display model."""
import sys
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App,Part
ROOT=Path(__file__).resolve().parent
V=App.Vector
D=App.openDocument(str(ROOT/'Actual_Pi5_HAT_RibbonReview_V4_UNTESTED.FCStd'))
def box(cx,cy,z,w,d,h):return Part.makeBox(w,d,h,V(cx-w/2,cy-d/2,z))
def add(name,shape):
    obj=D.addObject('Part::Feature',name);obj.Shape=shape
    obj.Label=name.replace('_',' ')+' / illustration only'
if D.getObject('Active_Cooler_envelope') is not None:
    D.removeObject('Active_Cooler_envelope')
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
    add('Cooler_drawing_based_heatsink',Part.makeCompound(fins))
    cover=plan([(400,289),(578,289),(578,467),(400,467)],21.95,7.0)
    cx,cy=xy(489,378)
    cover=cover.cut(Part.makeCylinder(10.35,12,V(cx,cy,20.9)))
    add('Cooler_drawing_based_blower',cover)
    rotor=[Part.makeCylinder(4,1.4,V(cx,cy,27.1))]
    for i in range(7):
        blade=box(cx+5.7,cy,27.0,7,2.0,1.2)
        blade.rotate(V(cx,cy,27),V(0,0,1),i*360/7);rotor.append(blade)
    add('Cooler_drawing_based_blower_vanes',Part.makeCompound(rotor))
    pins=[]
    for x,y in [(39,18.5),(-19,-18.5)]:
        pins.append(Part.makeCylinder(2.5,1.4,V(x,y,28.95)))
    add('Cooler_drawing_based_mounting_heads',Part.makeCompound(pins))

D.recompute();D.saveAs(str(ROOT/'Actual_Pi5_HAT_RibbonReview_V4_UNTESTED.FCStd'));App.closeDocument(D.Name)
