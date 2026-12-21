"""View-only visual guides. Proxy electronics and example plug heads are not print geometry."""
import build123d as bd
from cad import model
from astromech_v4 import (
    box, cylinder, labeled, chassis, stand, assembled, hardware_envelopes,
    FRONT_PORTS, RIGHT_PORTS, X0, Y0, BOARD_Z, PCB_T, HAT_Z, SSD_Z,
)

def electronics(explode=0):
    refs = hardware_envelopes()
    parts=[]
    for name, shape in refs.items():
        if name in ('Active Cooler envelope','2242 SSD allowance','PCIe ribbon sweep'):
            continue
        color = '#9CA7B0'
        if name=='Pi 5 PCB':
            color='#186B49'
        elif name=='M.2 HAT+ Standard envelope':
            color='#3F946B'
            shape=bd.Pos(0,0,explode)*shape
        elif name.startswith('Shared spacer'):
            color='#D2A75F'
        elif 'GPIO' in name:
            color='#24292E'
        parts.append(labeled(shape,name,color))
    # Illustrative fin stack, constrained within the modeled cooler envelope.
    bb=refs['Active Cooler envelope'].bounding_box()
    x,y,z=bb.center().X,bb.center().Y,bb.min.Z
    w,d,h=bb.size.X,bb.size.Y,bb.size.Z
    cooler=box(w,d,2,x,y,z)
    for i in range(12):
        cooler+=box(w/23,d, h-2,x-w/2+w/23*(.5+i*2),y,z+2)
    parts.append(labeled(cooler,'Active Cooler — illustrative fin envelope','#8F9DA8'))
    # Illustrative SSD PCB with component blocks within the 2242 allowance.
    bb=refs['2242 SSD allowance'].bounding_box()
    x,y,z=bb.center().X,bb.center().Y,bb.min.Z+explode
    parts.append(labeled(box(42,22,1.5,x,y,z),'2242 SSD illustrative PCB','#20644F'))
    for i in range(3):
        parts.append(labeled(box(9,14,4,x-12+i*12,y,z+1.5),'SSD component proxy','#343A42'))
    # Ribbon envelope remains in nominal installed position; omit for exploded view.
    if explode==0:
        parts.append(labeled(refs['PCIe ribbon sweep'],'PCIe ribbon bend allowance','#DCA74D'))
    return parts

def cut_base():
    # Remove the viewer-facing front and left wall above the floor solely for this illustration.
    s=chassis().shape
    s=s-box(130,45,70,0,-54,5)-box(45,120,70,-65,0,5)
    return labeled(s,'Cutaway chassis — visualization only','#DCE1E0')

def cables():
    parts=[]
    # Power and HDMI: rear (+Y); plug sizes are representative head envelopes.
    for name,x,w,z,h in FRONT_PORTS:
        cx=-(X0+x); cz=z+h/2
        color='#434D59' if name=='USB-C' else '#7656B1'
        parts.append(labeled(box(w-1,18,h-1,cx,38,cz-(h-1)/2),name+' illustrative plug',color))
        cable=bd.Pos(cx,47,cz)*bd.Rot(-90,0,0)*bd.Cylinder(2.5,43,align=(bd.Align.CENTER,bd.Align.CENTER,bd.Align.MIN))
        parts.append(labeled(cable,name+' cable direction',color))
    # Ethernet and four USB plugs: left (-X), two tiers per stack.
    for name,y,w,z,h in RIGHT_PORTS:
        cy=-(Y0+y); color='#DBA42F' if name=='RJ45' else '#317DB5'
        heights=[z+h/2] if name=='RJ45' else [BOARD_Z+4,BOARD_Z+12]
        for i,cz in enumerate(heights):
            depth=16 if name=='RJ45' else 7.4
            parts.append(labeled(box(18,w-1,depth,-49,cy,cz-depth/2),name+f' plug {i+1}',color))
            cable=bd.Pos(-58,cy,cz)*bd.Rot(0,-90,0)*bd.Cylinder(2.4,39,align=(bd.Align.CENTER,bd.Align.CENTER,bd.Align.MIN))
            parts.append(labeled(cable,name+f' cable {i+1}',color))
    return parts

@model
def mounted_cutaway():
    return bd.Compound(children=[cut_base(),stand().shape]+electronics()+cables(),label='V4 mounted Pi stack cutaway — illustrative, untested')

@model
def hat_lifted():
    return bd.Compound(children=[cut_base(),stand().shape]+electronics(28),label='V4 HAT lifted for cooler visibility — illustrative, untested')

@model
def exterior_cables():
    return bd.Compound(children=[assembled().shape]+cables(),label='V4 cable exit visualization — illustrative, untested')

if __name__=='__main__':
    mounted_cutaway();hat_lifted();exterior_cables()
