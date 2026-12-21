# Astromech Pi 5 — V5.3 angled linkage dock

Original upright explorer-droid-inspired Raspberry Pi 5 enclosure with rear power and HDMI, left USB/Ethernet, right SD and button access, service hatch, and the official Active Cooler and M.2 HAT+ Standard hardware space.

**Untested prototype.** V5.3 replaces the plain dock uprights with angled fixed upper and lower links and rounded mechanical knee housings. Optional orange knee inserts and foot treads allow separate colors.

![V5.3 angled legs](Astromech_Pi5_V5_3_UNTESTED/MakerWorld_Post_Assets/V5_3_Angled_Linkage_Assembly_UNTESTED.png)

## Current files

- [Hardware list and assembly guide](Astromech_Pi5_V5_3_UNTESTED/ASSEMBLY.md)
- [Parametric Text-to-CAD core](Astromech_Pi5_V5_3_UNTESTED/astromech_v5_3.py), [accessory and stability source](Astromech_Pi5_V5_3_UNTESTED/astromech_accessories.py), [assembly STEP](Astromech_Pi5_V5_3_UNTESTED/Astromech_Assembly_V5_3_UNTESTED.step) and [FreeCAD hardware review](Astromech_Pi5_V5_3_UNTESTED/Actual_Pi5_HAT_HardwareReview_V5_3_UNTESTED.FCStd)
- [Core STLs](Astromech_Pi5_V5_3_UNTESTED/study_STLs/) and [resliced two-plate H2C project](Astromech_Pi5_V5_3_UNTESTED/Astromech_Pi5_V5_3_H2C_SLICED_UNTESTED.3mf)
- [Optional accessory STLs](Astromech_Pi5_V5_3_UNTESTED/optional_accessory_STLs/) and [separate nine-piece H2C plate](Astromech_Pi5_V5_3_UNTESTED/Optional_Explorer_H2C_SLICED_UNTESTED.3mf)
- [Validation notes](Astromech_Pi5_V5_3_UNTESTED/README.md), [static stability report](Astromech_Pi5_V5_3_UNTESTED/stability_report.json), [exact cable and dock fit](Astromech_Pi5_V5_3_UNTESTED/leg_fit_report.json)
- [Current preview gallery](Astromech_Pi5_V5_3_UNTESTED/MakerWorld_Post_Assets)

![Static support polygon and cable fit](Astromech_Pi5_V5_3_UNTESTED/MakerWorld_Post_Assets/V5_3_Stability_Cable_Study_UNTESTED.png)

The 145 × 91 mm rectangular support polygon and 2,116 mm² dock intake section remain. In 32 assumed mass/distribution scenarios the minimum projected center-of-mass edge margin is 32.69 mm. Eight modeled plug heads clear the stand with minimum 2.51 mm; the lower USB head close to the leg gains clearance from 2.37 to 6.81 mm. These CAD calculations do not establish physical stability, material strength, actual plug fit or thermal performance.

The changed stand and knee inserts pass Text-to-CAD's PLA FDM geometry rules. The stand now requires supports at the mechanical housings; the optional details slice without support. Both core plates and the optional plate successfully resliced. No print started.

## Licensing

Original materials under [MIT](LICENSE). Raspberry Pi vendor files include their original [Pi 5](vendor/LICENSE.txt) and [M.2 HAT+](Astromech_Pi5_V5_3_UNTESTED/vendor_hat/LICENSE.txt) licensing notices. The public cooler illustration is drawn independently; detailed third-party CAD geometry is kept local. [V5.2 baseline](https://github.com/samerfarida/astromech-pi5-case/tree/b65ad71df663db911f003906b132b9944f35442c) and older versions remain available through Git history.
