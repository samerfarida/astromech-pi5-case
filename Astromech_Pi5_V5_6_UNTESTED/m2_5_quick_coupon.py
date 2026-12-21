"""Compact V5.6 M2.5-only heat-set insert pilot calibration."""
import build123d as bd
from cad import model

def box(width, depth, height, x, y, z):
    return bd.Pos(x, y, z) * bd.Box(width, depth, height, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))

def cylinder(radius, height, x, y, z):
    return bd.Pos(x, y, z) * bd.Cylinder(radius, height, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))

@model
def m2_5_quick_coupon():
    base = box(35, 15, 2, 0, 0, 0)
    segments = {'a': (0, 1.8, 2.8, .8), 'g': (0, 0, 2.8, .8), 'd': (0, -1.8, 2.8, .8),
                'f': (-1, .9, .8, 2.1), 'b': (1, .9, .8, 2.1), 'e': (-1, -.9, .8, 2.1), 'c': (1, -.9, .8, 2.1)}
    digits = {'2': 'abdeg', '3': 'abcdg', '4': 'bcfg'}
    for x, diameter in [(-12, 3.2), (0, 3.3), (12, 3.4)]:
        # 8 mm outside diameter, 4 mm insert depth and 5.6 mm blind relief,
        # matching the case's M2.5 socket geometry.
        base += cylinder(4, 6.1, x, 2.5, 1.9)
        base -= cylinder(diameter / 2, 4.1, x, 2.5, 4)
        base -= cylinder(1.4, 5.7, x, 2.5, 2.4)
        for char, offset in [('3', -2.5), (str(diameter)[-1], 2.5)]:
            for name in digits[char]:
                dx, dy, w, h = segments[name]
                base += box(w, h, .7, x + offset + dx, -4 + dy, 1.9)
        base += box(.8, .8, .7, x, -5.8, 1.9)
    base.label = 'V5.6 M2.5 insert quick test - 3.2 / 3.3 / 3.4 mm'
    base.color = '#8C9696'
    assert len(base.solids()) == 1 and base.is_valid
    return base

if __name__ == '__main__':
    m2_5_quick_coupon()
