# Astromech Pi 5 — V5 cooling geometry prototype

Original upright droid-inspired case with rear USB-C and two micro-HDMI, side Ethernet and four USB-A, right-hand SD/button access, vented service hatch, separate printable colors and a wide dock. It targets the official Raspberry Pi 5 Active Cooler and M.2 HAT+ Standard with the stock stacking hardware.

**Untested prototype — physical fit, thermal behavior and actual cable access are outstanding.**

![V5 cooling geometry](Astromech_Pi5_V5_UNTESTED/MakerWorld_Post_Assets/V5_Airflow_Geometry_UNTESTED.png)

## Current files

- [Design and verification notes](Astromech_Pi5_V5_UNTESTED/README.md) and [parametric Text-to-CAD source](Astromech_Pi5_V5_UNTESTED/astromech_v5.py)
- [Current enclosure STEP](Astromech_Pi5_V5_UNTESTED/Astromech_Assembly_V5_UNTESTED.step), [FreeCAD hardware review](Astromech_Pi5_V5_UNTESTED/Actual_Pi5_HAT_ThermalReview_V5_UNTESTED.FCStd) and [print-part STLs](Astromech_Pi5_V5_UNTESTED/study_STLs)
- [Detailed clearance report](Astromech_Pi5_V5_UNTESTED/thermal_geometry_report.json), [vent section and boss checks](Astromech_Pi5_V5_UNTESTED/boss_airflow_report.json)
- [Editable H2C project](Astromech_Pi5_V5_UNTESTED/Astromech_Pi5_V5_H2C_PREP_UNTESTED.3mf) and [two resliced H2C plates](Astromech_Pi5_V5_UNTESTED/Astromech_Pi5_V5_H2C_SLICED_UNTESTED.3mf)
- [Current preview gallery](Astromech_Pi5_V5_UNTESTED/MakerWorld_Post_Assets)

V5 improves the closest detailed cooler-to-chassis clearance from 0.4143 to 1.5127 mm. Its seven floor slots provide 75% more measured opening area and larger side/hatch/crown openings provide additional geometric airflow routes. These are CAD measurements; real airflow, pressure and cooling performance require physical testing. The stock HAT and spacer gaps remain 0.4562 and 0.3139 mm; the separate hypothetical taller hardware study improves these gaps but has unresolved chassis contact and hardware requirements.

![Current cutaway with actual Pi and HAT vendor CAD and modeled cooler/cables](Astromech_Pi5_V5_UNTESTED/MakerWorld_Post_Assets/V5_Cutaway_All_8_Cables_UNTESTED.png)

Nine final STLs passed Text-to-CAD PLA geometry rules; chassis and dome require supports and retain overhang/bridge warnings. Both H2C plates resliced successfully with combined estimate approximately 7h57m and 210.56 g. No print started.

## Licensing

Original project materials use the [MIT license](LICENSE). The official vendor STEP files retain their original Raspberry Pi Ltd MIT notices and disclaimers ([Pi 5](vendor/LICENSE.txt), [M.2 HAT+](Astromech_Pi5_V5_UNTESTED/vendor_hat/LICENSE.txt)). The detailed third-party cooler reference was used in local CAD checks; the public assembly uses an independent drawing-based cooler illustration. The [previous V4 baseline](https://github.com/samerfarida/astromech-pi5-case/tree/24b534ff36890845c92937b6e7dbfb9eb95fa1c6) is available in Git history.
