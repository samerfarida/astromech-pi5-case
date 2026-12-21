# Astromech Pi 5 V4 — UNTESTED

Separate prototype generated using the installed Text-to-CAD build123d workflow. Edit and regenerate using `UV_OFFLINE=1 cad run astromech_v4.py`. V3 and the original FreeCAD WIP are preserved.

## Desk orientation and access

Facing the decorative eye and orange badge, the front has a removable vented hatch and no external cable connectors. Rotate the Pi and its mechanical interfaces 180° in plan relative to V3.

| Face | Access | Modeled free straight access beyond case |
|---|---|---:|
| Rear | USB-C power and two micro-HDMI | ~40 mm |
| Left | Four USB-A sockets and Ethernet | ~44 mm |
| Right | microSD and power button | ~23 mm |
| Front | Vent hatch and decorative sensor | — |

These access envelopes are assumptions for plug heads and fingers, not cable-bend tests. Rear USB-C opening is 12.6 × 10.2 mm; HDMI openings are 11.8 × 10.2 mm each. Left RJ45 opening is 17.6 × 19.2 mm and USB pair openings are 16.5 × 20.7 mm each. The side SD access is 18 × 6.5 mm and power-switch access is 16 × 12 mm. Nominal port recesses retained from V3 are USB-C 9.3 mm, HDMI 8.87 mm and RJ45 3.45 mm. Check actual cable boot reach; stacked USB's assumed 10 mm plug heads at 8 mm pitch overlap by 2 mm. Check SD/button finger reach, including with the dock and cables installed. The front stand pylons clear the modeled access volumes.

## Digital evidence

The bundled Raspberry Pi vendor STEP was measured for the socket bounds and mounting relationships. The current exact audit is in `actual_pi_simultaneous_cable_check.json`. V4's eight solids are valid and have no positive-volume mutual, hardware-envelope or modeled access-volume clashes. All twelve modeled driver paths are clear and no cable corridor exits the front. The Pi PCB and actual vendor source were checked in V3; the rigid rotation preserves its mating geometry. HAT+ Standard, Active Cooler, SSD, mounting hardware and ribbon use simplified nominal envelopes; the 16 mm header parameter describes board spacing, not total stack height. See `geometry_checks.json` and `actual_pi_simultaneous_cable_check.json` for fit-check evidence. Side/rear slots, underside vents, front hatch and vented crown remain open. Airflow and tipping resistance require physical tests.

## Bambu Studio study

H2C 0.4 mm, 0.20 mm layers, 15% infill, two walls. White plate 1 has chassis (normal supports), dome (tree supports) and mounting coupon. Plate 2 has black stand, hatch and crown, and orange collar, eye and badge; these have no generated supports. Nine STLs passed Text-to-CAD's offline PLA FDM status checks; chassis (17 warnings) and dome (4 warnings) still need support-removal and bridge/overhang inspection. 

Bambu Studio returned Success with both plate warning strings empty; the sliced 3MF archive passes integrity and contains both G-code members. Plate 1 estimates 5h45m / 147.63 g; plate 2 estimates 1h58m / 67.54 g; total approximately 7h43m / 215.17 g. Stock H2C commands T1001, T65535 and T65279 were flagged by the CLI analyzer as in V3; actual firmware execution remains unverified. No print started.

Physical confirmation remains necessary for port seating and simultaneous cable heads, SD and switch access, mounting coupon/spacers, HAT and ribbon routing, sustained Pi/SSD temperatures, support removal, and stand stability under cable load. PLA material suitability is untested. No compatibility or print-readiness claim.

## Actual Pi 5 STEP and simultaneous cables

`Actual_Pi5_and_Cables_V4_UNTESTED.FCStd` contains the actual Raspberry Pi Ltd STEP geometry (all 2689 closed solids), aligned to the V4 mounting bosses, with a display-only cutaway of the chassis, the stand, HAT/cooler/SSD/ribbon allowances, shared spacer proxies and eight simultaneous straight-plug representations. The mounted cutaway is for viewing only. Reproduce the exact Boolean and minimum-distance audit using the installed FreeCAD Python interpreter and `check_actual_pi_and_cables.py [path-to-vendor-step]`. The Pi reference is from Raspberry Pi Ltd's RP-010083-CA-1 release, revision dated May 27, 2026, MIT with the supplied guidance disclaimer.

`actual_pi_simultaneous_cable_check.json` reports zero positive volume against the chassis, stand, adjacent sample plugs or candidate vendor Pi closed solids for each of the eight slim straight cable proxies. The minimum stand clearance is 2.3471 mm at USB-A stack B lower, chassis clearance 0.33 mm at the HDMI plug heads and neighboring plug clearance 0.6 mm between vertically stacked slim USB-A heads. This compares assumed rectangular molded plug heads and cylindrical leads, beginning at the vendor socket mating face. It does not model the actual inserted metal tongue, boot, RJ45 latch, cable bends or manufacturing variation; thicker heads may collide. The official cooler/HAT geometry is still represented by envelopes and must be checked with the physical components. The print and thermal tests are outstanding.

The six labeled/post images in `MakerWorld_Post_Assets/` are illustrations saved for future posts. No MakerWorld listing was published.

### Actual vendor CAD previews

Three annotated renders show the actual Pi 5 board and connector CAD in the case with the same eight slender cable models as the clearance report. The cooler fins, HAT board, SSD, and PCIe ribbon allowance remain illustrative envelopes. The cutaway removes shell walls only in the render; the closed case design is unchanged. The render mesh is tessellated from the saved actual-vendor FreeCAD document and suppresses sub-millimetre detail for visibility and rendering efficiency; its underlying 2689-solid vendor shape and exact fit study remain intact.

- [Rear-left cutaway with all eight leads](MakerWorld_Post_Assets/V4_Actual_Pi_All_8_Cables_Cutaway_UNTESTED.png)
- [Installed cooler and HAT](MakerWorld_Post_Assets/V4_Actual_Pi_Cooler_HAT_Installed_UNTESTED.png)
- [Assembled exterior and cable exits](MakerWorld_Post_Assets/V4_Actual_Pi_Exterior_All_8_Cables_UNTESTED.png)

Reproduce with the existing FreeCAD Python interpreter, Blender and Pillow: run `export_actual_preview_meshes.py /tmp/astromech_preview_meshes`, then Blender in background with `--python render_actual_previews.py -- /tmp/astromech_preview_meshes <V4-directory>`, then `label_actual_previews.py`. No physical or thermal testing was performed.
