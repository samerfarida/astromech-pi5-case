"""Compare third-party Adafruit cooler CAD with manufacturer dimensions and fit it to the actual Pi."""
import json,math,sys
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App,Part,Import
ROOT=Path(__file__).resolve().parent
V=App.Vector
source=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'cooler_reference/Pi 5 Case v20.step'
ref=App.newDocument('LocalCoolerReference')
Import.insert(str(source.resolve()),ref.Name);ref.recompute()
D=App.openDocument(str(ROOT/'Actual_Pi5_HAT_and_Cables_V4_UNTESTED.FCStd'))
orig=ref.getObject('Heatsink_Fan_RPi_5_v4').Shape.copy()
pi=D.getObject('Actual_Raspberry_Pi_5_vendor_STEP').Shape
hat=D.getObject('Actual_Raspberry_Pi_M2_HAT_Standard_vendor_STEP').Shape
ribbon=D.getObject('Trial_PCIe_ribbon_route').Shape
case=Part.read(str(ROOT/'Astromech_Assembly_V4_UNTESTED.step'))
spacers=[o.Shape for o in D.Objects if o.Name.startswith('Shared_HAT_spacer')]
def bounds(s):
 b=s.BoundBox;return [round(v,4) for v in (b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax)]
def boxgap(a,b):
    return math.sqrt(sum(max(0,lo-hi,lo2-hi2)**2 for lo,hi,lo2,hi2 in (
        (a.XMin,b.XMax,b.XMin,a.XMax),(a.YMin,b.YMax,b.YMin,a.YMax),(a.ZMin,b.ZMax,b.ZMin,a.ZMax))))
def calc(a,b):
    # Filter by bounding boxes. Exact closest distance only for candidates that
    # can improve the current best; exact Boolean for overlapping boxes.
    A=[(s,s.BoundBox) for s in a.Solids];B=[(s,s.BoundBox) for s in b.Solids]
    pairs=sorted(((boxgap(ab,bb),i,j) for i,(_,ab) in enumerate(A) for j,(_,bb) in enumerate(B)))
    gap=float('inf');overlap=0.
    for lower,i,j in pairs:
        if lower>gap and lower>0:break
        s,t=A[i][0],B[j][0]
        if lower<1e-7:
            overlap+=s.common(t).Volume
        if lower<=gap:
            gap=min(gap,s.distToShape(t)[0])
    return {'overlap_mm3':round(overlap,6),'gap_mm':round(gap,4)}
def near(a,b):
 return not any((a.XMax<b.XMin,b.XMax<a.XMin,a.YMax<b.YMin,b.YMax<a.YMin,a.ZMax<b.ZMin,b.ZMax<a.ZMin))
def candidate_hits(a,b):
 A=[(i,s,s.BoundBox) for i,s in enumerate(a.Solids)];B=[(j,t,t.BoundBox) for j,t in enumerate(b.Solids)]
 candidates=[(i,j,s,t) for i,s,ab in A for j,t,tb in B if near(ab,tb)]
 hits={}
 for i,j,s,t in candidates:
  v=s.common(t).Volume
  if v>1e-5:hits[f'{i}/{j}']=round(v,6)
 return {'candidates':len(candidates),'hits':hits}
# The source assembly's PCB is in global X=[-32.5,52.5], Y=[-28,28], top Z=6.3.
# Align the cooler's modeled mounting pins to actual official PCB holes with a rigid, best-fit transform.
source_centres=[(-29.,-19.),(29.,18.6)]
target_centres=[(39.,18.5),(-19.,-18.5)]
sx=(source_centres[0][0]+source_centres[1][0])/2;sy=(source_centres[0][1]+source_centres[1][1])/2
tx=(target_centres[0][0]+target_centres[1][0])/2;ty=(target_centres[0][1]+target_centres[1][1])/2
sangle=math.atan2(source_centres[1][1]-source_centres[0][1],source_centres[1][0]-source_centres[0][0])
tangle=math.atan2(target_centres[1][1]-target_centres[0][1],target_centres[1][0]-target_centres[0][0])
angle=math.degrees(tangle-sangle)
cool=orig.copy();cool.translate(V(-sx,-sy,0));cool.rotate(V(0,0,0),V(0,0,1),angle);cool.translate(V(tx,ty,15.276-6.3))
pinerrors=[]
for x,y in source_centres:
 rad=math.radians(angle);xx=tx+(x-sx)*math.cos(rad)-(y-sy)*math.sin(rad);yy=ty+(x-sx)*math.sin(rad)+(y-sy)*math.cos(rad)
 target=target_centres[len(pinerrors)]
 pinerrors.append({'mapped_centre_mm':[xx,yy],'target_mm':target,'error_mm':math.hypot(xx-target[0],yy-target[1])})
solids=cool.Solids
body=Part.makeCompound(solids[:4])
print('Aligned cooler. Beginning case/HAT interferences.',flush=True)
report={'source':'Ruiz Brothers / Adafruit, Pi 5 Case v20.step, Heatsink Fan RPi 5 assembly (2023)',
        'source_url':'https://learn.adafruit.com/pi-5-case/cad-files',
        'drawing_url':'https://datasheets.raspberrypi.com/cooling/raspberry-pi-active-cooler-mechanical-drawing.pdf',
        'official_drawing_mm':{'width':63.5,'depth':42.5,'height':13.7,'fan_section_width':30,'fan_section_depth':30},
        'source_heat_sink_bounds':bounds(orig.Solids[0]),'source_fan_cover_bounds':bounds(orig.Solids[3]),
        'source_complete_bounds':bounds(orig),'source_board_top_z':6.3,
        'source_sink_fan_max_height_above_board_mm':round(max(s.BoundBox.ZMax for s in orig.Solids[:4])-6.3,4),
        'source_with_fasteners_max_height_above_board_mm':round(orig.BoundBox.ZMax-6.3,4),
        'mounted_bounds':bounds(cool),'pin_alignment':pinerrors,'rotation_deg':angle,
        'actual_hat_to_cooler':calc(cool,hat),'body_to_hat':calc(body,hat),
        'cooler_to_case':{n:calc(cool,s) for n,s in zip(['chassis','hatch','collar','dome','crown','stand','badge','eye'],case.Solids)},
        'cooler_to_pi':{'status':'mounting axes compared; entire physical thermal contact, pins and pad compression not certified'},'cooler_to_shared_spacers':[calc(cool,s) for s in spacers],
        'initial_ribbon_to_cooler':calc(ribbon,cool),'initial_ribbon_by_solid':{str(i):calc(ribbon,s) for i,s in enumerate(solids) if near(ribbon.BoundBox,s.BoundBox)}}
(ROOT/'cooler_reference'/'cooler_comparison_initial.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2),flush=True)
# Keep exact third-party reference locally, separate from published original case.
cool.exportStep(str(ROOT/'cooler_reference'/'Adafruit_Cooler_aligned_LOCAL_REFERENCE.step'))
def add(name,shape):
 o=D.addObject('Part::Feature',name);o.Shape=shape;return o
D.removeObject('Active_Cooler_envelope')
add('Third_party_Cooler_aligned_reference',cool)
D.recompute();D.saveAs(str(ROOT/'Actual_Pi5_HAT_CoolerReference_V4_LOCAL_UNTESTED.FCStd'))
App.closeDocument(D.Name);App.closeDocument(ref.Name)
