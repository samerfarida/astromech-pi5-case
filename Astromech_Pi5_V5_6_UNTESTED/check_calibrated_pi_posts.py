"""Exact V5.6 calibrated M2.5 socket and local mount checks in Text-to-CAD."""
import json
from pathlib import Path
import build123d as bd
from cad import model, step
from astromech_v5_6 import chassis, cylinder, BOARD_Z, PCB_INSERT_PILOT, PCB_INSERT_LENGTH, PCB_SCREW_RELIEF_DEPTH, HOLES

ROOT = Path(__file__).resolve().parent

def volume(shape):
    return sum(s.volume for s in shape.solids()) if shape else 0.0

@model
def calibrated_pi_posts():
    shape = chassis().shape
    exported = step.read(ROOT / 'Chassis_V5_6_UNTESTED.step')
    cooler = step.read(ROOT.parent / 'Hardware_References_LOCAL' / 'Adafruit_Cooler_aligned_LOCAL_REFERENCE.step')
    assert float(PCB_INSERT_PILOT) == 3.3
    assert shape.is_valid and len(shape.solids()) == 1
    assert volume(shape - exported) < 1e-5 and volume(exported - shape) < 1e-5
    results = []
    board_top = 15.276
    for old_x, old_y in HOLES:
        x, y = -old_x, -old_y
        post = shape & cylinder(4, BOARD_Z, x, y, 0)
        pilot = cylinder(1.65, PCB_INSERT_LENGTH, x, y, BOARD_Z - PCB_INSERT_LENGTH)
        annulus = cylinder(2.2, PCB_INSERT_LENGTH, x, y, BOARD_Z - PCB_INSERT_LENGTH) - cylinder(1.8, PCB_INSERT_LENGTH, x, y, BOARD_Z - PCB_INSERT_LENGTH)
        relief = cylinder(1.4, PCB_SCREW_RELIEF_DEPTH, x, y, BOARD_Z - PCB_SCREW_RELIEF_DEPTH)
        floor = cylinder(1.4, .2, x, y, BOARD_Z - PCB_SCREW_RELIEF_DEPTH - .2)
        head = cylinder(2.25, 2.5, x, y, board_top)
        spacer = cylinder(2.5, 16, x, y, board_top) - cylinder(1.25, 16, x, y, board_top)
        driver = cylinder(2.25, 57 - board_top, x, y, board_top)
        screw = cylinder(1.25, 6, x, y, board_top - 6)
        def gap_to_cooler(item):
            distance = min(item.distance_to(s) for s in cooler.solids())
            return round(distance, 6)
        record = {
            'center_xy_mm': [x, y],
            'pilot_diameter_mm': 3.3,
            'pilot_depth_mm': float(PCB_INSERT_LENGTH),
            'pilot_obstruction_mm3': round(volume(shape & pilot), 8),
            'relief_obstruction_mm3': round(volume(shape & relief), 8),
            'insert_support_fraction': round(volume(shape & annulus) / annulus.volume, 6),
            'blind_floor_support_fraction': round(volume(shape & floor) / floor.volume, 6),
            'screw_shank_to_chassis_mm': round(screw.distance_to(shape), 6),
            'post_to_detailed_cooler_mm': gap_to_cooler(post),
            'screw_head_to_detailed_cooler_mm': gap_to_cooler(head),
            'driver_to_detailed_cooler_mm': gap_to_cooler(driver),
            'spacer_to_detailed_cooler_mm': gap_to_cooler(spacer),
            'screw_tip_to_blind_floor_mm': round(board_top - 6 - (BOARD_Z - PCB_SCREW_RELIEF_DEPTH), 6),
        }
        assert record['pilot_obstruction_mm3'] == record['relief_obstruction_mm3'] == 0
        assert record['insert_support_fraction'] == record['blind_floor_support_fraction'] == 1
        assert min(record[k] for k in ('screw_shank_to_chassis_mm','post_to_detailed_cooler_mm','screw_head_to_detailed_cooler_mm','driver_to_detailed_cooler_mm','spacer_to_detailed_cooler_mm','screw_tip_to_blind_floor_mm')) > 0
        results.append(record)
    print('CALIBRATED_POSTS '+json.dumps({'valid_single_solid':True,'export_matches_parametric_model':True,'posts':results,'cooler_reference':'Aligned third-party detailed Active Cooler STEP; physical cooler fit remains pending'}))
    return shape

if __name__ == '__main__':
    calibrated_pi_posts()
