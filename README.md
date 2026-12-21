# Astromech Pi 5 — V5.5 existing hardware edition

Original upright explorer-droid-inspired Raspberry Pi 5 enclosure with rear power and HDMI, left USB/Ethernet, right SD and button access, service hatch, and the official Active Cooler and M.2 HAT+ Standard hardware space.

**Untested prototype.** V5.5 adapts to M3×8, M3×10 and M3×12 socket cap screws, M3×5 brass inserts and the user-measured 6 mm official HAT spacer screws. The four full-length dome screw guides remain. Angled linkage legs and rounded knee housings carry forward from V5.3. Optional orange knee inserts and foot treads allow separate colors.

![V5.5 angled legs](Astromech_Pi5_V5_5_UNTESTED/MakerWorld_Post_Assets/V5_5_Angled_Linkage_Assembly_UNTESTED.png)

## Current files

- **[Coupon-only H2C project](Astromech_Pi5_V5_5_UNTESTED/Fastener_Test_Coupon_H2C_SLICED_UNTESTED.3mf)** (29 minutes, 8.71 g) for initial fastener fit testing.
- **[Hardware shopping list](Astromech_Pi5_V5_5_UNTESTED/HARDWARE.md)** and [illustrated assembly guide](Astromech_Pi5_V5_5_UNTESTED/ASSEMBLY.md)
- [Parametric Text-to-CAD core](Astromech_Pi5_V5_5_UNTESTED/astromech_v5_5.py), [accessory and stability source](Astromech_Pi5_V5_5_UNTESTED/astromech_accessories.py), [assembly STEP](Astromech_Pi5_V5_5_UNTESTED/Astromech_Assembly_V5_5_UNTESTED.step) and [fastener geometry report](Astromech_Pi5_V5_5_UNTESTED/fastener_geometry_report.json)
- [Core STLs](Astromech_Pi5_V5_5_UNTESTED/study_STLs/) and [resliced two-plate H2C project](Astromech_Pi5_V5_5_UNTESTED/Astromech_Pi5_V5_5_H2C_SLICED_UNTESTED.3mf)
- [Optional accessory STLs](Astromech_Pi5_V5_5_UNTESTED/optional_accessory_STLs/) and [separate nine-piece H2C plate](Astromech_Pi5_V5_5_UNTESTED/Optional_Explorer_H2C_SLICED_UNTESTED.3mf)
- [Validation notes](Astromech_Pi5_V5_5_UNTESTED/README.md), [static stability report](Astromech_Pi5_V5_5_UNTESTED/stability_report.json), [exact cable and dock fit](Astromech_Pi5_V5_5_UNTESTED/leg_fit_report.json)
- [Current preview gallery](Astromech_Pi5_V5_5_UNTESTED/MakerWorld_Post_Assets)
- [Exploded enclosure 360° video](Astromech_Pi5_V5_5_UNTESTED/MakerWorld_Post_Assets/V5_5_Exploded_Assembly_360_UNTESTED.mp4), [hardware installation video](Astromech_Pi5_V5_5_UNTESTED/MakerWorld_Post_Assets/V5_5_Exploded_Hardware_Installation_UNTESTED.mp4) and [fastener assembly video](Astromech_Pi5_V5_5_UNTESTED/MakerWorld_Post_Assets/V5_5_Exploded_Fastener_Assembly_UNTESTED.mp4), with [CAD source credits](Astromech_Pi5_V5_5_UNTESTED/MakerWorld_Post_Assets/VIDEO_CREDITS.md).

![Four continuous screw guides](Astromech_Pi5_V5_5_UNTESTED/MakerWorld_Post_Assets/V5_5_Four_Screw_Guides_UNTESTED.png)

The 145 × 91 mm rectangular support polygon and 2,116 mm² dock intake section remain. In 32 assumed mass/distribution scenarios the minimum projected center-of-mass edge margin is 32.45 mm. Eight modeled plug heads clear the stand with minimum 2.51 mm; the lower USB head close to the leg gains clearance from 2.37 to 6.81 mm. These CAD calculations do not establish physical stability, material strength, actual plug fit or thermal performance.

The modified chassis, stand and coupon passed Text-to-CAD geometry checks with warnings for bridges, overhangs and knife edges. The new pilot and stock-screw seat require physical calibration. FreeCAD verified complete 37 mm guide walls and zero overlap for nominal screw and driver paths. The stand has normal supports at the mechanical housings; the optional details slice without support. Both core plates successfully resliced (8 h 21 min, 218.39 g); the unchanged optional plate retains its prior slice. No print started.

## Licensing

Original materials under [MIT](LICENSE). Raspberry Pi vendor files include their original [Pi 5](vendor/LICENSE.txt) and [M.2 HAT+](Astromech_Pi5_V5_5_UNTESTED/vendor_hat/LICENSE.txt) licensing notices. The public static cooler illustration is drawn independently. The hardware installation video credits the aligned Ruiz Brothers / Adafruit cooler reference; the underlying third-party CAD geometry is kept local. [V5.4 baseline](https://github.com/samerfarida/astromech-pi5-case/tree/cdbffd790d397bd50b146690166064e4722a5e25) and older versions remain available through Git history.
