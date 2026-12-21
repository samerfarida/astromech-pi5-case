# Astromech Pi 5 V4 — UNTESTED

Current separate Text-to-CAD build123d study. Regenerate the printable geometry with `cad run astromech_v4.py`. The case geometry and two Bambu plates remain as sliced for V4; the accessory study is updated with manufacturer CAD.

## Hardware and port layout

Facing the decorative eye, the front has a removable vented hatch. USB-C and two micro-HDMI ports exit the rear, four USB-A and Ethernet exit left, and microSD and power button are on the right. The wider stand leaves approximately 40 mm of modeled rear straight cable travel, 44 mm at left, and 23 mm on the right for access. Actual cable boots and latch reach still vary.

Rear USB-C opening 12.6 × 10.2 mm; HDMI openings 11.8 × 10.2 mm; left RJ45 17.6 × 19.2 mm and USB pairs 16.5 × 20.7 mm. SD access 18 × 6.5 mm, switch access 16 × 12 mm. Nominal port recesses USB-C 9.3 mm, HDMI 8.87 mm, RJ45 3.45 mm. Eight assumed narrow straight heads were checked against the exact Raspberry Pi vendor model, chassis, stand and adjacent heads. Minimum stand gap 2.3471 mm, adjacent heads 0.6 mm, chassis 0.33 mm. Actual insertion, stacked USB head sizes, right-angle leads, latch, bend radius and button/card access require physical confirmation.

## Current vendor CAD audit

The Pi 5 is the Raspberry Pi Ltd RP-010083-CA-1 STEP, with 2689 closed solids. The official M.2 HAT+ Standard SC1166 STEP RP-010916-CA-1 (published 4 December 2026) contains 130 solids; its PCB is approximately 65 × 56.5 × 1.4 mm with measured 58 × 49 mm mounting-hole pattern. Both are positioned using the same Pi board datum, a nominal 16 mm spacer interval above the Pi PCB, and the enclosure's 180° port rotation. The 16 mm header is not the total assembled stack height. HAT mounting surfaces contact the four shared spacer ends without positive-volume interference.

The manufacturer lists only the Active Cooler mechanical drawing and product brief on its official information portal. The cooler remains a conservative full rectangular allowance based on the drawing's reference dimensions 63.5 × 42.5 × 13.7 mm; its interior, underside contact shape, fan orientation and local edge relief are not known from a manufacturer STEP. The drawing is referenced, not redistributed.

| Study | Result |
|---|---|
| Actual Pi to HAT | No possible solid intersections by conservative component bounding boxes |
| Actual HAT to enclosure | No positive volume; minimum chassis gap 1.3789 mm |
| Actual HAT to nominal 13.7 mm cooler allowance | No positive volume; 0.8 mm minimum gap after including underside components |
| 2230 exposed SSD allowance | No positive volume with HAT, chassis or ribbon; minimum chassis gap 20.3329 mm |
| 2242 exposed SSD allowance | No positive volume with HAT, chassis or ribbon; minimum chassis gap 18.8 mm |
| SSD exposed allowance to actual HAT | Minimum 0.5558 mm; card insertion and drive screw engagement excluded |
| Trial ribbon to actual HAT / Pi | No positive-volume interference; HAT connector gap 0.1 mm because inserted contact ends are excluded |
| Trial ribbon to enclosure | No positive volume; minimum chassis gap 12.65 mm |
| Trial ribbon to conservative cooler | **26.73 mm³ overlap with oversized rectangular reservation; actual interference unresolved** |

The SSD model is a conservative exposed body extending from the measured M.2 connector mouth to the measured 2230/2242 mounting centers, with top allowance 8 mm above the HAT surface. The actual SSD connector seating height, manufacturer card outline, component height and hardware remain unmeasured. The trial ribbon uses a 9 mm width, 0.3 mm thickness, 3 mm radius and a straight vertical segment joining the vendor Pi and HAT FFC connector locations. The ribbon end insertion, actual cable length, contact orientation, tolerances and manufacturer minimum bend radius must be verified. Raspberry Pi officially supports installing the Standard HAT with the Active Cooler, but the exact internal cooler relief and supplied ribbon routing in this case remain unverified. Do not print the full enclosure until physical fit or actual cooler geometry resolves the interference.

### Sources

- [Raspberry Pi 5 product information and STEP](https://pip.raspberrypi.com/categories/892-raspberry-pi-5)
- [Official M.2 HAT+ Standard SC1166 STEP and documents](https://pip.raspberrypi.com/categories/1000-raspberry-pi-m-2-m-key-hat)
- [Official HAT+ product brief and physical drawing](https://datasheets.raspberrypi.com/m2-hat-plus/raspberry-pi-m2-hat-plus-product-brief.pdf)
- [Official Active Cooler documentation](https://pip.raspberrypi.com/categories/993-raspberry-pi-active-cooler) and [reference drawing](https://datasheets.raspberrypi.com/cooling/raspberry-pi-active-cooler-mechanical-drawing.pdf)
- [Raspberry Pi M.2 HAT+ installation instructions](https://www.raspberrypi.com/documentation/accessories/m2-hat-plus.html)

The vendor STEP models are MIT licensed, with Raspberry Pi Ltd's original disclaimer and copyright notices retained alongside them. The actual HAT STEP is in `vendor_hat/`. The Pi STEP is in the repository's `vendor/`.

### Reproduce the study and previews

`Actual_Pi5_HAT_and_Cables_V4_UNTESTED.FCStd` combines actual Pi and HAT shapes, a view-only cutaway, stand, model cable heads, cooler allowance, SSD exposed allowance, trial ribbon, and shared spacer proxies. The input `Actual_Pi5_and_Cables_V4_UNTESTED.FCStd` holds the supporting original eight-cable audit. Run the installed FreeCAD Python interpreter with `check_actual_pi_and_cables.py` (if regenerating the base), then `check_vendor_hat_fit.py`. See `actual_pi_simultaneous_cable_check.json` and `actual_hat_ssd_ribbon_clearance.json`.

New images are in `MakerWorld_Post_Assets/`. View meshes are tessellated from vendor CAD with sub-millimetre components simplified for rendering; exact solids are retained in the FCStd and STEP. To reproduce, run `export_vendor_hat_preview_meshes.py /tmp/astromech_vendor_hat_preview_meshes` using installed FreeCAD Python, then the installed Blender in background with `--python render_vendor_hat_previews.py -- /tmp/astromech_vendor_hat_preview_meshes <V4-directory>`. Run again with an additional `ribbon-detail` argument for the detail render, then `label_vendor_hat_previews.py` with Pillow.

## Bambu Studio study

H2C 0.4 mm, 0.20 mm layers, 15% infill, two walls. White plate 1 contains chassis (normal supports), dome (tree supports) and mounting coupon. Plate 2 contains black stand, hatch and crown and orange collar, eye and badge. Nine STLs passed Text-to-CAD offline PLA FDM status checks; chassis and dome retain bridge/overhang warnings. Bambu reports both plates successfully sliced with empty geometry warning strings. 5h45m / 147.63 g plus 1h58m / 67.54 g, total about 7h43m / 215.17 g. Stock H2C commands T1001, T65535 and T65279 were flagged by the CLI analyzer; firmware execution remains unverified. The design geometry was not changed for the accessory audit, so the existing slices are retained. No print started.

Before physical use, check cooler seating, ribbon routing and bend, SSD mounting screw and spacer engagement, plug seating and simultaneous head fit, SD/button access, support removal, stand tipping under cable load, and sustained Pi/SSD temperatures. PLA thermal suitability is untested.
