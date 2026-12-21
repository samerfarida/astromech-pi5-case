# Astromech Pi 5 V3 — UNTESTED

This is the third, separate design iteration generated in installed Text-to-CAD 0.11.30. The source is `astromech_v3.py`. The V3 STEP and FreeCAD inspection documents were generated separately; the Python source drives parametric regeneration. Previous CAD files and original WIP were preserved.

## Detailed openings

The right connector face was moved closer to the actual USB/Ethernet sockets and the front face moved toward USB-C and micro-HDMI. A solid enclosure wall with individual connector apertures replaces the previous broad cuts. Rectangular dimensions are nominal opening cross-sections, deliberately slightly larger than the measured metal housings so representative plug heads can enter.

| Opening | Width × height (mm) | Centre from Pi board datum |
|---|---:|---|
| RJ45 | 17.6 × 19.2 | y=10.25 mm |
| USB stacked pair A | 16.5 × 20.7 | y=29.0 mm |
| USB stacked pair B | 16.5 × 20.7 | y=47.0 mm |
| USB-C | 12.6 × 10.2 | x=11.2 mm |
| micro-HDMI 0 | 11.8 × 10.2 | x=25.8 mm |
| micro-HDMI 1 | 11.8 × 10.2 | x=39.2 mm |
| microSD extraction | 18 × 6.5 | y=28.085 mm, underside |
| Power switch finger/tool access | 16 × 12 | y=18.4 mm |

The SD and power openings are separated by a 1.2 mm web. Physical SD reach and button operation may require a nail or suitable tool because the left face is recessed relative to the board edge. Port openings represent assumed plug-head body sizes, not a guarantee for unusually large overmolds, pull tabs, or right-angle cables. Nominal RJ45 outer-face recess about 3.45 mm; micro-HDMI recess about 8.87 mm, USB-C about 9.3 mm. Check the actual cables and plug seating before full printing.

## CAD and fit checks

Locally available Raspberry Pi Ltd 2026 MIT guidance model `RP-010083-CA-1-rpi-5 3D STEP - No Graphics small file/rpi-5b_no_graphics.step` was inspected with Text-to-CAD (`2711` occurrences, overall size `88.5 × 57.63 × 18.976 mm`). The original STEP was read without edits. Headless FreeCAD/OpenCASCADE extracted measured solid and shell bounds, including the two HDMI surface shells, USB-C, Ethernet, stacked USB, microSD, button, GPIO and PCIe. Those measured bounds anchor the separate Text-to-CAD reference envelopes.

With the prescribed translation `(-42.5, -28, 13.97)`, the Pi reference lies wholly within the inner shell cavity. The closest bounding clearance to the right inner wall is nominally 0.45 mm. Conservatively filtered exact Boolean checks against the final chassis found no positive volume at the mounting bosses or seam posts, including the exact PCB solid. All 2689 closed solids were considered by bounding filter; one PCB solid required exact intersection. Surface-only shapes have no solid volume; their measured bounds were used in the envelope checks. See `vendor_STEP_clearance_check.json` and `geometry_checks.json`. Official HAT/Cooler and actual SSD/ribbon hardware still use simplified envelopes because only the Pi STEP was available. Their nominal case clearance and six plug corridors plus SD/switch access are clear in the final Text-to-CAD Boolean checks. All eight printed solids are valid and no pair overlaps.

The dome remains removable; the dark crown now has ten narrow radial ventilation slots. Dedicated front/side vents, vented rear hatch, underside slots and upper crown provide distributed air paths. Approximate opening area before minor edge/solid effects: front 247.5 mm², right 316.8 mm², left 198 mm², crown 429 mm² plus centre bore, rear hatch 697 mm², underside 820 mm². Rear-corner vents supplement these. No CFD or temperature testing has been conducted. The tapered dock foot pods and pylons were revised to eliminate the original square riser overhangs.

## Bambu Studio H2C study

The previous project's three color assignments, 0.4 mm H2C printer and 0.20 mm standard profile, 15% sparse infill, plate layout, chassis normal supports and dome tree supports were retained. All nine updated STLs passed offline Text-to-CAD PLA FDM checks. Chassis and dome retain bridge/overhang and edge warnings, addressed by per-object support generation. No DFM warnings on the other seven final parts.

Both plates sliced with Bambu Studio 02.09.02.65 and all validity checks enabled; two G-code members are embedded in `Astromech_Pi5_V3_H2C_SLICED_UNTESTED.3mf` (archive integrity passed). Final slicer result reported success and empty geometry warnings on both plates.

- Plate 1 — white chassis, dome and mounting coupon: approximately 5 h 45 min / 147.85 g.
- Plate 2 — black stand/hatch/crown and orange collar/eye/badge: approximately 1 h 58 min / 67.96 g.
- Total estimated 7 h 43 min / 215.81 g. The CLI G-code analyzer flagged stock H2C commands `T1001`, `T65535`, `T65279` from the installed machine start/end templates, also observed in the previous iteration. No custom machine G-code changes were made; firmware execution remains unverified. The project is a sliced study, and no print was started.

## Next physical checks

Test mounting pattern using the coupon first. Verify actual spacer screw lengths and thread engagement, Pi socket fit and cable heads concurrently, microSD removal, power button reach, HAT/SSD/ribbon routing, fan flow and sustained Pi/SSD temperatures, support removal, and tipping/slip under cable load. Material and thermal suitability must be evaluated; the current slices are PLA because that was the saved user filament setup. No compatibility or print-readiness claim is made without these tests.
