"""Measure V5 fastener seating and access with nominal screw/insert envelopes.
Run with installed FreeCAD Python. No document is opened in the GUI.
"""
import json,sys
from pathlib import Path
sys.path.insert(0,'/Applications/FreeCAD.app/Contents/Resources/lib')
import FreeCAD as App, Part
V=App.Vector
root=Path(__file__).resolve().parent
assembly=Part.read(str(root/'Astromech_Assembly_V5_5_UNTESTED.step'))
ch,hatch,collar,dome,crown,stand,badge,eye=assembly.Solids
z=V(0,0,1); y=V(0,1,0)
def cylinder(r,h,base,axis=z):return Part.makeCylinder(r,h,V(*base),axis)
def overlap(a,b):return round(a.common(b).Volume,6)
def ring(r0,r1,h,base,axis=z):
    return cylinder(r1,h,base,axis).cut(cylinder(r0,h,base,axis))
def fraction(material,shape):
    return round(material.common(shape).Volume/shape.Volume,4)
pcb_centres=[(39,24.5),(39,-24.5),(-19,24.5),(-19,-24.5)]
seam_centres=[(28,-43),(-28,-43),(-40,34),(40,34)]
result={'assumptions':{'pi_screw':'Stock HAT M2.5 screw, user-measured 6 mm under-head length and 5.0 mm diameter x 2.5 mm head envelope; measure actual stock screw and usable spacer depth','m3_head':'Conservative 6.0 mm diameter x 3.2 mm height for the photographed M3 cap screws; actual dimensions require measurement','insert_support':'M3 insert OD 4.2 mm, pilot 3.9 mm candidate, 5 mm length. Pilot interference is intentional for heat-setting. Check the coupon physically.'},'pcb':[],'dome':[],'dock':[],'hatch':[]}
for x0,y0 in pcb_centres:
    stem=cylinder(1.25,6,(x0,y0,13))
    head=cylinder(2.5,2.5,(x0,y0,10.5))
    result['pcb'].append({'xy':[x0,y0],'shaft_chassis_overlap_mm3':overlap(stem,ch),'head_chassis_overlap_mm3':overlap(head,ch),'driver_chassis_overlap_mm3':overlap(cylinder(2.7,27,(x0,y0,-14)),ch),'seat_material_fraction':fraction(ch,ring(1.5,2.5,1,(x0,y0,13))),'nominal_screw_protrusion_beyond_1mm_seat_and_1_6mm_board_mm':3.4, 'stock_screw_length_user_measured_mm':6})
for x0,y0 in seam_centres:
    # Dome stack grip 6 mm, head rests on pad z63; M3x10 enters top pilot 4 mm.
    stem=cylinder(1.5,10,(x0,y0,53));head=cylinder(3,3.2,(x0,y0,63))
    result['dome'].append({'xy':[x0,y0],'stem_overlap_mm3':overlap(stem,Part.makeCompound([ch,collar,dome])),'head_overlap_mm3':overlap(head,dome),'driver_overlap_mm3':overlap(cylinder(3.2,52,(x0,y0,63)),dome),'support_ring_fraction':fraction(ch,ring(2.1,3,5,(x0,y0,52))),
        'full_37mm_guide_annulus_fraction':fraction(dome,ring(3.5,5.5,37,(x0,y0,63))),
        'screw_head_swept_path_overlap_mm3':overlap(cylinder(3,40,(x0,y0,63)),dome),
        'screw_shank_swept_path_overlap_mm3':overlap(cylinder(1.5,48,(x0,y0,53)),Part.makeCompound([ch,collar,dome])),
        'head_seating_shoulder_fraction':fraction(dome,ring(1.7,3,2.8,(x0,y0,60.1)))})
    # Dock underside has 4.9 mm modeled counterbore depth, remaining grip 7.1 mm.
    stem=cylinder(1.5,12,(x0,y0,-7.1));head=cylinder(3,3.2,(x0,y0,-10.3))
    result['dock'].append({'xy':[x0,y0],'stem_overlap_mm3':overlap(stem,Part.makeCompound([ch,stand])),'head_overlap_mm3':overlap(head,stand),'driver_overlap_mm3':overlap(cylinder(3.2,12.9,(x0,y0,-20)),stand),'insert_entry_mm':4.9,'support_ring_fraction':fraction(ch,ring(2.1,3,5,(x0,y0,0)))})
for x0 in (-27,27):
    for zz in (19,46):
        stem=cylinder(1.5,8,(x0,-51.6,zz),y)
        head=cylinder(3,3.2,(x0,-54.8,zz),y)
        support=[fraction(ch,ring(2.1,3,.9,(x0,-49+depth,zz),y)) for depth in (0,1,2,3,4,5)]
        result['hatch'].append({'xz':[x0,zz],'stem_overlap_mm3':overlap(stem,Part.makeCompound([ch,hatch])),'head_overlap_mm3':overlap(head,hatch),'support_ring_fraction_at_0_to_5mm_depth':support,'comment':'Less than 1.0 indicates interrupted support around insert envelope; no strength verification.'})
(root/'fastener_geometry_report.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
