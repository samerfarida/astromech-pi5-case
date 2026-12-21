"""Report the twelve production insert pockets after M3 coupon calibration."""
from astromech_v5_6 import chassis, DOME_SCREWS, HEIGHT, BACK_Y, cylinder, side_cylinder, io_turn
from cad import model
import json

@model
def m3_pilot_check():
    shape = chassis().shape
    checks = []
    def verify(group, center, core, annulus):
        blockage = sum(s.volume for s in (shape & core).solids()) if shape & core else 0
        surrounding = sum(s.volume for s in (shape & annulus).solids()) if shape & annulus else 0
        coverage = surrounding / annulus.volume
        checks.append({'group': group, 'center_mm': center, 'pilot_diameter_mm': 4.0,
                       'core_blockage_mm3': round(blockage, 8), 'wall_coverage': round(coverage, 6)})
        assert blockage < 1e-6 and coverage > .999, checks[-1]
    for x, y in DOME_SCREWS:
        for group, z in [('dome', HEIGHT-5), ('stand', .4)]:
            core = io_turn(cylinder(1.999, 4, x, y, z))
            annulus = io_turn(cylinder(2.05, 4, x, y, z) - cylinder(2, 4, x, y, z))
            verify(group, [-x, -y, z], core, annulus)
    for x in (-27, 27):
        for z in (19, 46):
            core = io_turn(side_cylinder(1.999, 4, x, BACK_Y-.4, z))
            annulus = io_turn(side_cylinder(2.05, 4, x, BACK_Y-.4, z) - side_cylinder(2, 4, x, BACK_Y-.4, z))
            verify('hatch', [-x, -BACK_Y+.4, z], core, annulus)
    assert shape.is_valid and len(shape.solids()) == 1 and len(checks) == 12
    print('M3_CHECKS '+json.dumps({'valid_single_solid':True,'checks':checks}))
    return shape

if __name__ == '__main__':
    m3_pilot_check()
