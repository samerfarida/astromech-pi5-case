# Astromech Pi 5 — V5.4 enclosed screw guides

Original upright explorer-droid-inspired Raspberry Pi 5 enclosure with rear power and HDMI, left USB/Ethernet, right SD and button access, service hatch, and the official Active Cooler and M.2 HAT+ Standard hardware space.

**Untested prototype.** V5.4 adds full-length front screw channels matching the rear guides. Angled linkage legs and rounded knee housings carry forward from V5.3. Optional orange knee inserts and foot treads allow separate colors.

![V5.4 angled legs](Astromech_Pi5_V5_4_UNTESTED/MakerWorld_Post_Assets/V5_4_Angled_Linkage_Assembly_UNTESTED.png)

## Current files

- **[Hardware shopping list](Astromech_Pi5_V5_4_UNTESTED/HARDWARE.md)** and [illustrated assembly guide](Astromech_Pi5_V5_4_UNTESTED/ASSEMBLY.md)
- [Parametric Text-to-CAD core](Astromech_Pi5_V5_4_UNTESTED/astromech_v5_4.py), [accessory and stability source](Astromech_Pi5_V5_4_UNTESTED/astromech_accessories.py), [assembly STEP](Astromech_Pi5_V5_4_UNTESTED/Astromech_Assembly_V5_4_UNTESTED.step) and [fastener geometry report](Astromech_Pi5_V5_4_UNTESTED/fastener_geometry_report.json)
- [Core STLs](Astromech_Pi5_V5_4_UNTESTED/study_STLs/) and [resliced two-plate H2C project](Astromech_Pi5_V5_4_UNTESTED/Astromech_Pi5_V5_4_H2C_SLICED_UNTESTED.3mf)
- [Optional accessory STLs](Astromech_Pi5_V5_4_UNTESTED/optional_accessory_STLs/) and [separate nine-piece H2C plate](Astromech_Pi5_V5_4_UNTESTED/Optional_Explorer_H2C_SLICED_UNTESTED.3mf)
- [Validation notes](Astromech_Pi5_V5_4_UNTESTED/README.md), [static stability report](Astromech_Pi5_V5_4_UNTESTED/stability_report.json), [exact cable and dock fit](Astromech_Pi5_V5_4_UNTESTED/leg_fit_report.json)
- [Current preview gallery](Astromech_Pi5_V5_4_UNTESTED/MakerWorld_Post_Assets)

![Four continuous screw guides](Astromech_Pi5_V5_4_UNTESTED/MakerWorld_Post_Assets/V5_4_Four_Screw_Guides_UNTESTED.png)

The 145 × 91 mm rectangular support polygon and 2,116 mm² dock intake section remain. In 32 assumed mass/distribution scenarios the minimum projected center-of-mass edge margin is 32.47 mm. Eight modeled plug heads clear the stand with minimum 2.51 mm; the lower USB head close to the leg gains clearance from 2.37 to 6.81 mm. These CAD calculations do not establish physical stability, material strength, actual plug fit or thermal performance.

The new dome checks found no errors and five warnings (overhang, narrow gap and knife edge). FreeCAD verified complete 37 mm guide walls and zero overlap for nominal screw and driver paths. The stand now requires supports at the mechanical housings; the optional details slice without support. Both core plates successfully resliced (8 h 24 min, 218.16 g); the unchanged optional plate retains its V5.3 slice. No print started.

## Licensing

Original materials under [MIT](LICENSE). Raspberry Pi vendor files include their original [Pi 5](vendor/LICENSE.txt) and [M.2 HAT+](Astromech_Pi5_V5_4_UNTESTED/vendor_hat/LICENSE.txt) licensing notices. The public cooler illustration is drawn independently; detailed third-party CAD geometry is kept local. [V5.3 baseline](https://github.com/samerfarida/astromech-pi5-case/tree/1f33299b337f0ac9ce727f7c3e3272ec9df5ea87) and older versions remain available through Git history.
