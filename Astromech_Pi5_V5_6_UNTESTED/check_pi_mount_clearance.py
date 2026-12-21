"""Exact local B-rep audit of V5.6 mounting changes with vendor Pi/HAT and aligned cooler CAD.
Run with installed FreeCAD Python. Third-party Cooler STEP is obtained separately; no GUI document changes.
"""
import json, math, sys, subprocess, tempfile
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App, Part
V=App.Vector
root=Path(__file__).resolve().parent
project=root.parent
old=project/'Astromech_Pi5_V5_5_UNTESTED'
repo=project/'open_source_repo'
if not (repo/'.git').exists():repo=project
baseline_commit='75c9e415e5949ef0ab43b223fb82df869fdf6bbc'
def read_baseline(name):
    # Recover the historical comparison shape from local Git history after the old project is removed.
    existing=old/name
    if existing.exists():return Part.read(str(existing))
    with tempfile.TemporaryDirectory(prefix='pi5-mount-baseline-') as folder:
        target=Path(folder)/name
        with target.open('wb') as file:
            subprocess.run(['git','-C',str(repo),'show',f'{baseline_commit}:Astromech_Pi5_V5_5_UNTESTED/{name}'],stdout=file,check=True)
        return Part.read(str(target))

vendor=project/'open_source_repo'/'vendor'/'rpi-5b_no_graphics.step'
if not vendor.exists():
    vendor=project/'vendor'/'rpi-5b_no_graphics.step'
reference=project/'Hardware_References_LOCAL'/'Adafruit_Cooler_aligned_LOCAL_REFERENCE.step'
chassis=Part.read(str(root/'Chassis_V5_6_UNTESTED.step'))
coupon=Part.read(str(root/'Mounting_coupon_V5_6_UNTESTED.step'))
previous=read_baseline('Chassis_V5_5_UNTESTED.step')
parts=Part.read(str(root/'Astromech_Assembly_V5_6_UNTESTED.step')).Solids
hat=Part.read(str(root/'vendor_hat'/'rpi_m2-m-key-hat.step'))
hat.translate(V(-42.5,-28,31.6));hat.rotate(V(0,0,0),V(0,0,1),180)
cooler=Part.read(str(reference))
pi=Part.read(str(vendor))
pi.translate(V(-42.5,-28,13.97));pi.rotate(V(0,0,0),V(0,0,1),180)
print('Loaded',len(pi.Solids),'vendor Pi solids and',len(cooler.Solids),'cooler reference solids',flush=True)
pi_solids=pi.Solids; cool_solids=cooler.Solids
board=next(s for s in pi_solids if s.BoundBox.XLength>84 and s.BoundBox.YLength>55 and s.BoundBox.ZLength<3)
board_top=board.BoundBox.ZMax
positions=[(39,24.5),(39,-24.5),(-19,24.5),(-19,-24.5)]
def cylinder(radius,height,x,y,z):
    return Part.makeCylinder(radius,height,V(x,y,z))
def volume(shape):
    return 0.0 if shape.isNull() else shape.Volume
def boxgap(a,b):
    return math.sqrt(sum(max(0,lo1-hi2,lo2-hi1)**2 for lo1,hi1,lo2,hi2 in [(a.XMin,a.XMax,b.XMin,b.XMax),(a.YMin,a.YMax,b.YMin,b.YMax),(a.ZMin,a.ZMax,b.ZMin,b.ZMax)]))
def compare(a,shapes):
    distance=float('inf'); hits=[]; nearest=None
    for lower,i,b in sorted((boxgap(a.BoundBox,b.BoundBox),i,b) for i,b in enumerate(shapes)):
        if lower>distance and lower>1e-7:break
        gap,points,_=a.distToShape(b)
        if gap<distance:distance=gap;nearest=i
        if gap<1e-7:
            overlap=volume(a.common(b))
            if overlap>1e-7:hits.append({'solid':i,'volume_mm3':round(overlap,6)})
    return {'gap_mm':round(distance,6),'overlap_mm3':round(sum(h['volume_mm3'] for h in hits),6),'hits':hits,'nearest_solid':nearest}
def simple(a,b):
    gap=a.distToShape(b)[0]
    return {'gap_mm':round(gap,6),'overlap_mm3':round(volume(a.common(b)),6) if gap<1e-7 else 0}
report={'source':{'pi':'Official Raspberry Pi 5 STEP, rotated 180° using V5.5 datum',
 'cooler':'Ruiz Brothers / Adafruit detailed third-party model aligned to Pi; prior 0.162 mm pin residual; not official cooler CAD',
 'hat':'Official M.2 HAT+ Standard STEP'},'assumptions':{'insert':'M2.5 × 4 mm long, assumed Ø3.6 mm body, Ø3.3 mm pilot. Nominal interference intentional for heat setting.',
 'screws':'M2.5×6 mm under-head length; conservative Ø4.5 mm head, 2.5 mm high; 6 mm standoff male thread, 16 mm body, max Ø5.0 mm across corners. Actual dimensions must be measured.'},
 'board_bottom_mm':board.BoundBox.ZMin,'board_top_mm':board_top,'board_thickness_mm':board.BoundBox.ZLength,
 'nominal_1_6mm_PCB_tip_to_blind_floor_mm':round(14+1.6-6-(14-5.6),4),
 'actual_vendor_PCB_tip_to_blind_floor_mm':round(board_top-6-(14-5.6),4),'posts':[]}
added=chassis.cut(previous);removed=previous.cut(chassis)
local_allowed=Part.makeCompound([cylinder(4.05,14.02,x,y,-.01) for x,y in positions])
report['change_containment']={'added_volume_mm3':round(volume(added),6),'removed_volume_mm3':round(volume(removed),6),'added_outside_four_posts_mm3':round(volume(added.cut(local_allowed)),6),'removed_outside_four_posts_mm3':round(volume(removed.cut(local_allowed)),6),'chassis_valid':chassis.isValid(),'coupon_valid':coupon.isValid(),'chassis_solids':len(chassis.Solids),'coupon_solids':len(coupon.Solids)}
report['added_material_vs_actual_pi']=compare(added,pi_solids)
report['added_material_vs_detailed_cooler']=compare(added,cool_solids)
for x,y in positions:
    post=cylinder(4,14,x,y,0).common(chassis)
    coupon_post=cylinder(4,14,x,y,0).common(coupon)
    # Brass body is a ring. Its outer interference with printed pilot is deliberate.
    insert=cylinder(1.8,4,x,y,10).cut(cylinder(1.25,4,x,y,10))
    insert_support=cylinder(2.2,4,x,y,10).cut(cylinder(1.8,4,x,y,10))
    bore=cylinder(1.25,6,x,y,board_top-6)
    head=cylinder(2.25,2.5,x,y,board_top)
    spacer=cylinder(2.5,16,x,y,board_top).cut(cylinder(1.25,16,x,y,board_top))
    driver=cylinder(2.25,57-board_top,x,y,board_top)
    spacer_sweep=cylinder(2.5,57-board_top,x,y,board_top)
    # Verify shaft and heat-set insertion path prior to installing electronics.
    pilot=cylinder(1.65,4,x,y,10)
    result={'center_xy_mm':[x,y],
      'coupon_post_difference_above_floor_mm3':round(volume(post.common(cylinder(4,11,x,y,3)).cut(coupon_post))+volume(coupon_post.common(cylinder(4,11,x,y,3)).cut(post)),6),
      'support_annulus_1_8_to_2_2mm_fraction':round(volume(insert_support.common(chassis))/insert_support.Volume,6),
      'pilot_obstruction_mm3':round(volume(pilot.common(chassis)),6),
      'post_vs_actual_pi':compare(post,pi_solids),'post_vs_detailed_cooler':compare(post,cool_solids),
      'insert_vs_actual_pi':compare(insert,pi_solids),'insert_vs_detailed_cooler':compare(insert,cool_solids),
      'bare_screw_shank_vs_chassis':simple(bore,chassis),'bare_screw_shank_vs_actual_pi':compare(bore,pi_solids),
      'bare_screw_head_vs_actual_pi':compare(head,pi_solids),'bare_screw_head_vs_detailed_cooler':compare(head,cool_solids),
      'top_driver_vs_detailed_cooler':compare(driver,cool_solids),'top_driver_vs_chassis':simple(driver,chassis),
      'replacement_spacer_vs_actual_pi':compare(spacer,pi_solids),'replacement_spacer_vs_cooler':compare(spacer,cool_solids),'replacement_spacer_vs_chassis':simple(spacer,chassis),
      'vertical_spacer_insertion_vs_cooler':compare(spacer_sweep,cool_solids)}
    report['posts'].append(result);print(json.dumps(result),flush=True)
# HAT sits on replacement spacer top. Check actual board model thickness and nominal PCB stack datum independently.
for name,hatz in [('vendor_pcb_plus_16mm',board_top+16),('nominal_1_6mm_pcb_plus_16mm',31.6)]:
    shifted=hat.copy();shifted.translate(V(0,0,hatz-31.6))
    report[name]={'hat_PCB_bottom_mm':hatz,'hat_vs_cooler':compare(shifted,cool_solids),
       'hat_vs_chassis':compare(shifted,[chassis]),'hat_vs_pi':compare(shifted,pi_solids),
       'hat_vs_dome':compare(shifted,[parts[3]])}
report['stand_and_shell_geometry_unchanged']=all(round(volume(a.cut(b))+volume(b.cut(a)),5)==0 for a,b in zip(parts[1:],read_baseline('Astromech_Assembly_V5_5_UNTESTED.step').Solids[1:]))
(root/'pi_mount_clearance_report.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='posts'},indent=2),flush=True)
