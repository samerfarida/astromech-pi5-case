# Astromech Pi 5 Case (prototype)

An original droid-inspired upright desktop enclosure for Raspberry Pi 5, developed in parametric Text-to-CAD and FreeCAD. The front is cable-free, rear USB-C power and two micro-HDMI ports exit behind the enclosure, four USB-A and Ethernet exit to the left, and power button and microSD are accessible on the right. Separate colors, vented hatch, removable dome and upright dock.

**Untested prototype.** CAD and slicer studies are available for evaluation; physical installation, connector fit, cooling, tipping resistance, and FDM material suitability have not been confirmed.

![Astromech V4 assembled](Astromech_Pi5_V4_UNTESTED/Front_Quarter_V4_UNTESTED.png)

## Current V4

- [Parametric CAD source](Astromech_Pi5_V4_UNTESTED/astromech_v4.py) — regenerate with installed Text-to-CAD and build123d using `cad run Astromech_Pi5_V4_UNTESTED/astromech_v4.py`.
- [Design, parameters and experimental limitations](Astromech_Pi5_V4_UNTESTED/README.md)
- [Printable study meshes](Astromech_Pi5_V4_UNTESTED/study_STLs)
- [Editable Bambu Studio project](Astromech_Pi5_V4_UNTESTED/Astromech_Pi5_V4_H2C_PREP_UNTESTED.3mf) and [sliced study](Astromech_Pi5_V4_UNTESTED/Astromech_Pi5_V4_H2C_SLICED_UNTESTED.3mf)
- [Actual vendor Pi installed in the FreeCAD cutaway](Astromech_Pi5_V4_UNTESTED/Actual_Pi5_and_Cables_V4_UNTESTED.FCStd), [simultaneous cable check](Astromech_Pi5_V4_UNTESTED/actual_pi_simultaneous_cable_check.json) and [reproduction script](Astromech_Pi5_V4_UNTESTED/check_actual_pi_and_cables.py).
- [Post illustrations](Astromech_Pi5_V4_UNTESTED/MakerWorld_Post_Assets), based on simplified electronic envelopes.

Eight representative straight cable heads and leads passed the digital interference tests against the actual Pi STEP, chassis, stand and one another. Smallest modeled stand gap 2.35 mm, smallest adjacent plug gap 0.60 mm. These are slender assumed plug profiles. Actual insertion, head geometry and cable bend radii require physical testing. HAT+, Active Cooler, SSD, ribbon, and fasteners use nominal envelopes. Both plates sliced with successful return code and no plate geometry warnings; the G-code analyzer flagged stock machine commands. No print has been started.

## Actual Pi 5 assembly previews

![Actual Pi 5 with all eight cables](Astromech_Pi5_V4_UNTESTED/MakerWorld_Post_Assets/V4_Actual_Pi_All_8_Cables_Cutaway_UNTESTED.png)

[Installed cooler and HAT](Astromech_Pi5_V4_UNTESTED/MakerWorld_Post_Assets/V4_Actual_Pi_Cooler_HAT_Installed_UNTESTED.png) · [All eight exterior cable exits](Astromech_Pi5_V4_UNTESTED/MakerWorld_Post_Assets/V4_Actual_Pi_Exterior_All_8_Cables_UNTESTED.png). Actual Pi CAD, illustrative accessory envelopes and assumed plug geometry.

## Earlier concepts

Earlier iterations are included as archived studies in [Starship](Starship_Prototype_UNTESTED), [Astromech](Astromech_Pi5_UNTESTED) and [V3](Astromech_Pi5_V3_UNTESTED). The current generated V4 enclosure is the design to evaluate. Embedded toolpaths live in the sliced Bambu projects.

## Licensing

The original project materials are MIT-licensed under [LICENSE](LICENSE). The Raspberry Pi Ltd vendor [STEP](vendor/rpi-5b_no_graphics.step) is redistributed under its own [MIT license and guidance disclaimer](vendor/LICENSE.txt), retained verbatim. Raspberry Pi is a third-party trademark; this is an independent case project.
