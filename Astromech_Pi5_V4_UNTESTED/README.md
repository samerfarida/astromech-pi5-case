# Astromech Pi 5 V4 — UNTESTED

Current separate Text-to-CAD build123d study. Regenerate the printable geometry with `cad run astromech_v4.py`. The V4 printable geometry is unchanged, the accessory study has been updated with a third-party cooler comparison and refined ribbon route, and both Bambu plates have been resliced.

## Hardware and port layout

Facing the decorative eye, the front has a removable vented hatch. USB-C and two micro-HDMI ports exit the rear, four USB-A and Ethernet exit left, and microSD and power button are on the right. The wider stand leaves approximately 40 mm of modeled rear straight cable travel, 44 mm at left, and 23 mm on the right for access. Actual cable boots and latch reach still vary.

Rear USB-C opening 12.6 × 10.2 mm; HDMI openings 11.8 × 10.2 mm; left RJ45 17.6 × 19.2 mm and USB pairs 16.5 × 20.7 mm. SD access 18 × 6.5 mm, switch access 16 × 12 mm. Nominal port recesses USB-C 9.3 mm, HDMI 8.87 mm, RJ45 3.45 mm. Eight assumed narrow straight heads were checked against the exact Raspberry Pi vendor model, chassis, stand and adjacent heads. Minimum stand gap 2.3471 mm, adjacent heads 0.6 mm, chassis 0.33 mm. Actual insertion, stacked USB head sizes, right-angle leads, latch, bend radius and button/card access require physical confirmation.

## Current vendor CAD audit

The Pi 5 is the Raspberry Pi Ltd RP-010083-CA-1 STEP, with 2689 closed solids. The official M.2 HAT+ Standard SC1166 STEP RP-010916-CA-1 (published 4 December 2026) contains 130 solids; its PCB is approximately 65 × 56.5 × 1.4 mm with measured 58 × 49 mm mounting-hole pattern. Both are positioned using the same Pi board datum, a nominal 16 mm spacer interval above the Pi PCB, and the enclosure's 180° port rotation. The 16 mm header is not the total assembled stack height. HAT mounting surfaces contact the four shared spacer ends without positive-volume interference.

The manufacturer publishes an approximate mechanical drawing for the Active Cooler. The detailed third-party Ruiz Brothers / Adafruit Pi 5 case source STEP contains a nine-solid cooler model with fan, heatsink, springs and screws. We aligned its pins to the actual Pi board hole centres and used the source assembly's PCB top datum.

| Reference dimension | Official drawing | Third-party CAD |
|---|---:|---:|
| Overall plan | 63.5 × 42.5 mm | 64.755 × 43.525 mm including hardware |
| Heatsink plan | Approximate overall plan above | 63.502 × 42.503 mm |
| Overall height including pins | 13.7 mm | 19.25 mm |
| Fan plan | 30 × 30 mm | 30 × 31 mm |

The source heatsink plan agrees closely with the official overall plan, while the complete geometry differs. Rigid pin alignment has 0.162 mm residual per pin. The source sink/fan extends 14.3 mm above the source PCB datum, and full hardware extends 15.9 mm. These are separate from the official overall-height datum. The detailed model is a useful clearance reference with dimensional uncertainty.

| Study | Result |
|---|---|
| Official Pi and HAT to enclosure | HAT minimum chassis gap 1.3789 mm |
| Detailed cooler to actual HAT | 0.4562 mm minimum gap, zero overlap |
| Cooler to chassis / shared spacer | 0.4143 / 0.3139 mm minimum gap |
| Cooler to stand | 16.926 mm minimum gap |
| 2242 exposed SSD allowance to chassis | 18.8 mm minimum gap |
| Refined ribbon to detailed cooler | 4.541 mm minimum gap, zero overlap |
| Refined ribbon to actual HAT / Pi | 0.1 / 0.144 mm minimum gaps, zero overlap |
| Refined ribbon to 2242 SSD allowance | 16.9324 mm minimum gap |
| Refined ribbon to chassis | 12.65 mm minimum gap |

The earlier 3 mm trial ribbon overlapped the rectangular cooler reservation by 26.73 mm³. Detailed geometry resolves this modeled overlap and a revised 3.5 mm trial bend maintains clearance throughout. The 9 × 0.3 mm ribbon trial has an exposed centreline length of 16.873 mm. Actual supplied cable length, minimum bend radius, connector mating, contact orientation, strain and cooler seating still require measurement. The SSD is a conservative 2230/2242 exposed-card allowance, with 8 mm height above the HAT and drive insertion and screw engagement excluded. Physical thermal testing remains outstanding. The printable enclosure needs no geometry changes to accommodate the modeled route.

### Sources

- [Raspberry Pi 5 product information and STEP](https://pip.raspberrypi.com/categories/892-raspberry-pi-5)
- [Official M.2 HAT+ Standard SC1166 STEP and documents](https://pip.raspberrypi.com/categories/1000-raspberry-pi-m-2-m-key-hat)
- [Official HAT+ product brief and physical drawing](https://datasheets.raspberrypi.com/m2-hat-plus/raspberry-pi-m2-hat-plus-product-brief.pdf)
- [Official Active Cooler documentation](https://pip.raspberrypi.com/categories/993-raspberry-pi-active-cooler) and [reference drawing](https://datasheets.raspberrypi.com/cooling/raspberry-pi-active-cooler-mechanical-drawing.pdf)
- [Ruiz Brothers / Adafruit Pi 5 case CAD archive](https://learn.adafruit.com/pi-5-case/cad-files)
- [Raspberry Pi M.2 HAT+ installation instructions](https://www.raspberrypi.com/documentation/accessories/m2-hat-plus.html)

The vendor STEP models are MIT licensed, with Raspberry Pi Ltd's original disclaimer and copyright notices retained alongside them. The actual HAT STEP is in `vendor_hat/`. The Pi STEP is in the repository's `vendor/`.

### Reproduce the study and previews

`Actual_Pi5_HAT_and_Cables_V4_UNTESTED.FCStd` combines actual Pi and HAT shapes, a view-only cutaway, stand, model cable heads, cooler allowance, SSD exposed allowance, trial ribbon, and shared spacer proxies. The input `Actual_Pi5_and_Cables_V4_UNTESTED.FCStd` holds the supporting original eight-cable audit. Run the installed FreeCAD Python interpreter with `check_actual_pi_and_cables.py` (if regenerating the base), then `check_vendor_hat_fit.py`. See `actual_pi_simultaneous_cable_check.json` and `actual_hat_ssd_ribbon_clearance.json`.

Current public assembly: `Actual_Pi5_HAT_RibbonReview_V4_UNTESTED.FCStd`. It uses actual Pi and HAT vendor models and an independently built drawing-based cooler illustration. The detailed third-party cooler model and its rendered derivatives are kept in the local study because explicit redistribution terms for the CAD archive were unavailable.

To reproduce the detailed comparison, obtain the source archive from Adafruit and extract `Pi 5 Case v20.step` into `cooler_reference/`. Run `check_cooler_reference.py` and then `check_refined_ribbon_route.py` with the installed FreeCAD Python interpreter. The published audit reports are `cooler_reference/cooler_comparison_initial.json` and `cooler_reference/refined_ribbon_clearance.json`. Run `build_drawing_cooler_illustration.py` to generate the independent public illustration. Preview scripts are `export_cooler_review_meshes.py`, `render_cooler_review.py` and `label_cooler_review.py`; see their arguments for public and local render modes. Current publication illustrations are in `MakerWorld_Post_Assets/`.

## Bambu Studio study

H2C 0.4 mm, 0.20 mm layers, 15% infill, two walls. White plate 1 contains chassis (normal supports), dome (tree supports) and mounting coupon. Plate 2 contains black stand, hatch and crown and orange collar, eye and badge. Nine STLs passed Text-to-CAD offline PLA FDM status checks; chassis and dome retain bridge/overhang warnings. Bambu reports both plates successfully sliced with empty geometry warning strings. 5h45m / 147.63 g plus 1h58m / 67.54 g, total about 7h43m / 215.17 g. Stock H2C commands T1001, T65535 and T65279 were flagged by the CLI analyzer; firmware execution remains unverified. The printable geometry was unchanged in the cooler audit. Both plates were resliced successfully and the refreshed 3MF contains both plate G-code files with valid archive integrity. See `cooler_reslice_result.json`. No print started.

Before physical use, check cooler seating, ribbon routing and bend, SSD mounting screw and spacer engagement, plug seating and simultaneous head fit, SD/button access, support removal, stand tipping under cable load, and sustained Pi/SSD temperatures. PLA thermal suitability is untested.
