"""View-only assembly guides for Astromech V3. These are not printable models."""
import build123d as bd
from cad import model
from astromech_v3 import chassis, hardware_envelopes, HOLES, BOARD_Z, PCB_T, cylinder, labeled

def board_parts(lift=0):
    refs=hardware_envelopes()
    parts=[]
    for name,shape in refs.items():
        if name in ('Active Cooler envelope','M.2 HAT+ Standard envelope','2242 SSD allowance','PCIe ribbon sweep','GPIO stacking header allowance') or name.startswith('Shared spacer'):
            continue
        part=bd.Pos(0,0,lift)*shape
        parts.append(labeled(part,name,'#358C54' if name=='Pi 5 PCB' else '#A3A9B0'))
    # Highlight the 4 screw axes, shown as orange rings for visualization only.
    for i,(x,y) in enumerate(HOLES):
        ring=cylinder(2.9,.5,x,y,BOARD_Z+PCB_T+lift)-cylinder(1.4,2,x,y,BOARD_Z+PCB_T+lift-.5)
        parts.append(labeled(ring,f'Pi mounting hole {i+1} — visual marker only','#FF9D38'))
    return parts

@model
def pi_seated_view():
    return bd.Compound(children=[chassis().shape]+board_parts(),label='Pi 5 on four mounting bosses — view only')

@model
def pi_exploded_view():
    parts=[chassis().shape]+board_parts(60)
    for i,(x,y) in enumerate(HOLES):
        marker=cylinder(3.8,.4,x,y,BOARD_Z)-cylinder(1.5,1.4,x,y,BOARD_Z-.5)
        parts.append(labeled(marker,f'Mounting boss {i+1} — visual marker only','#FF9D38'))
    return bd.Compound(children=parts,label='Pi 5 lowered onto four highlighted bosses — view only')

if __name__=='__main__':
    pi_seated_view();pi_exploded_view()
