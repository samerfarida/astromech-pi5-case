# Astromech Pi 5 V5 — cooling geometry prototype (UNTESTED)

This original upright droid-inspired case targets Raspberry Pi 5, the official Active Cooler and the standard M.2 HAT+ with its supplied 16 mm stacking hardware. V5 preserves a cable-free front: USB-C and two micro-HDMI ports face rear, four USB-A and Ethernet face left, microSD and power-button access face right. All nine print parts remain individually selectable; the removable front hatch and crown are vented.

## Changes and measured clearances

The previous detailed cooler model measured a minimum 0.4143 mm to the two PCB mounting bosses. V5 cuts a 1.1 mm local flat on the cooler-facing side of each boss between z=10 and z=15, preserving the screw axis and base. The closest cooler/chassis gap is now **1.5127 mm**, with zero modeled overlap. The modified mounting coupon includes these same reliefs. The minimum nominal radial material at the top flat is 1.4 mm (4 mm boss radius minus 1.1 mm relief minus 1.5 mm screw bore); physical screw retention remains untested.

| Model check | V4 | V5 stock hardware |
|---|---:|---:|
| Cooler to chassis | 0.4143 mm | 1.5127 mm |
| Cooler to stand | 16.926 mm | 18.926 mm |
| Cooler to official HAT CAD | 0.4562 mm | 0.4562 mm |
| Cooler to modeled shared spacers | 0.3139 mm | 0.3139 mm |
| 3.5 mm trial bend ribbon to cooler | 4.541 mm | 4.541 mm |
| Eight modeled plugs to stand | 2.3471 mm | 2.3741 mm |
| Model cable heads to chassis | 0.33 mm | 0.33 mm |

The unchanged electronics stack inherits the V4 internal distances. Chassis alterations remove material, so the previous 1.3789 mm HAT, 12.65 mm ribbon and 18.8 mm SSD minimum chassis clearances also bound the new chassis. The exact cooler/chassis, stand and individual plug checks report zero solid overlap. The port, microSD and button access envelopes also have zero positive-volume intersections with any printable part. Plug shapes represent narrow straight heads; actual boots, connector insertion and SD/button reach remain untested.

### Optional taller stack study

An 18 mm stacking configuration with modeled 4 mm OD metal standoffs offers 2.4562 mm cooler-to-HAT clearance and 0.9139 mm minimum spacer clearance. Its minimum fan-cover-to-HAT vertical proxy is 2.824 mm versus 0.824 mm stock. The revised 3.5 mm bend maintains 4.541 mm cooler clearance and needs 18.873 mm exposed ribbon centerline versus 16.873 mm stock. However the raised HAT reaches zero modeled chassis separation (zero reported positive-volume overlap). The optional assembly is therefore **not qualified for use**. A compatible taller stacking header, correctly threaded slim metal spacers, cable seating/length and additional local housing clearance must be verified. The supplied official 16 mm hardware remains the prototype's default.

## Air paths

The front grille now has 4.3 mm high slots, side slots are 4.5 mm wide, seven 5 mm wide floor slots replace five 4 mm slots, the lower dock has a 46 × 46 mm opening aligned with the floor, and the gap between the chassis and top of the bridge is 7 mm instead of 5 mm. The top crown slots are now 16 × 4.5 mm. The front hatch portal width was reduced to 44 mm to retain material near the screw pilots after a thin-wall finding. The ports and fastener axes retain their original locations.

B-rep planar sections through the same vent bands in both designs show:

| Selected vent opening | V4 (mm²) | V5 (mm²) | Change |
|---|---:|---:|---:|
| Floor slots | 820 | 1,435 | +75% |
| Left vent band | 316.8 | 576 | +82% |
| Right vent band | 198 | 638 | +222% |
| Front hatch slots | 697 | 924.5 | +33% |
| Crown vent region | 448.635 | 739.635 | +65% |

The dock opening is above a desk in use and air must reach the bottom slots laterally through the underbody gap. The blower draws through its inlet and directs air through its heatsink. Exterior side/front openings support exchange near the cooler, and the crown offers a high-level path. The official blower's maximum free-air specification is 1.09 CFM; actual flow depends on fan speed, pressure drop, HAT obstruction, cables and recirculation. The CAD analysis measures clear geometry and compares opening areas. No CFD or physical air velocity, pressure or temperature tests were run. A nominal 30 mm diameter ideal perimeter gap illustration yields 77.7 mm² stock and 266.2 mm² with the optional elevation; the actual fan inlet area and pressure-flow behavior are unknown.

## Reproduction and sources

- Run `cad run astromech_v5.py` using installed Text-to-CAD 0.11.30 to rebuild the parametric parts, assembly and fit studies. Export individual print-oriented STLs, assembled STEP and chassis STEP. The Text-to-CAD assembly check found eight valid single-solid printed assembly parts with zero mutual intersection volume.
- `check_thermal_geometry.py` and `measure_boss_airflow.py` run in installed FreeCAD Python. Both accept the V4 baseline directory as an optional command-line argument. Obtain the prior version at [V4 baseline commit](https://github.com/samerfarida/astromech-pi5-case/tree/24b534ff36890845c92937b6e7dbfb9eb95fa1c6/Astromech_Pi5_V4_UNTESTED), including the reference FCStd, V4 assembly STEP, and comparison reports. Reproduce the aligned cooler STEP with the baseline `check_cooler_reference.py` and Adafruit source archive; its third-party geometry and exact local FCStd are intentionally local because archive redistribution terms are unresolved. Public review FCStd uses an independently drawn cooler illustration.
- `export_thermal_review_meshes.py`, `render_thermal_review.py` and `label_airflow_preview.py` create the current preview assets. The latter uses actual V5 CAD screenshots and measured sections.
- [Raspberry Pi Active Cooler product details](https://www.raspberrypi.com/products/active-cooler/) and [official mechanical drawing](https://datasheets.raspberrypi.com/cooling/raspberry-pi-active-cooler-mechanical-drawing.pdf).
- [Official HAT+ installation guidance](https://www.raspberrypi.com/documentation/accessories/m2-hat-plus.html) and [Raspberry Pi cooling tests with HAT](https://www.raspberrypi.com/news/heating-and-cooling-raspberry-pi-5/).
- [Ruiz Brothers / Adafruit Pi 5 case CAD](https://learn.adafruit.com/pi-5-case/cad-files). Source heatsink plan is about 63.502 × 42.503 mm, consistent with drawing overall reference 63.5 × 42.5 mm; full assembly including hardware differs (64.755 × 43.525 × 19.25 mm versus drawing height 13.7 mm). Rigid pin fit residual is 0.162 mm. Thus cooler internal geometry and actual thermal pad seating remain uncertain.

See `geometry_checks.json`, `thermal_geometry_report.json`, `boss_airflow_report.json`, and `DFM/` for digital checks. All nine final print STLs passed Text-to-CAD's PLA FDM geometry rules; chassis and dome have overhang/bridge/knife-edge warnings and retain their existing support settings. The printed boss reliefs and taller dock still need mechanical tests.

## Bambu H2C study

Both H2C 0.4 mm plates resliced with 0.20 mm layers, white/black/orange filament assignments, normal chassis supports and dome tree supports. The full archive contains both plate G-code files with successful CRC integrity; Bambu CLI returned 0 and empty plate warning strings. Combined material estimate 210.56 g. The previous stock H2C firmware commands T1001, T65535 and T65279 were flagged by the CLI analyzer; firmware execution remains unverified. The prepared and sliced 3MF files are separate. Nothing was sent to the printer.

Before full printing, fit the inexpensive mounting coupon with the actual cooler seated on the Pi and confirm official HAT/spacer clearance, thermal pad seating, correct ribbon bend/strain and SSD seating. Check cable insertion and support removal, screw retention and stand stability. For thermal validation compare open-bench and enclosed CPU and NVMe temperatures at the same ambient under sustained CPU and SSD load, fan speed and throttling, and inspect for air recirculation or enclosure deformation. PLA thermal suitability remains untested.

Original project materials are MIT licensed. Vendor Pi and HAT STEP files keep Raspberry Pi Ltd's original licenses.
