# Astromech Pi 5 V5.3 — untested prototype

Original upright droid-inspired Pi 5 enclosure. V5.3 replaces the block-shaped dock uprights with fixed swept upper and lower links, rounded mechanical knee and shoulder housings, and removable color knee inserts. The original broad dock footprint and underbody intake are preserved.

![Current angled legs with optional decorative details](MakerWorld_Post_Assets/V5_3_Angled_Linkage_Assembly_UNTESTED.png)

- [Hardware quantities and illustrated assembly](ASSEMBLY.md)
- [Text-to-CAD core and dock source](astromech_v5_3.py), [accessory and stability-study source](astromech_accessories.py)
- [Static stability assumptions/results](stability_report.json), [exact stand-to-cable and intake checks](leg_fit_report.json), [core part checks](geometry_checks.json), [accessory fits](accessory_fit_report.json), [FDM reports](DFM/)
- [Core STEP](Astromech_Assembly_V5_3_UNTESTED.step), [decorated STEP](Optional_Explorer_Assembly_V5_3_UNTESTED.step), [public FreeCAD vendor fit study](Actual_Pi5_HAT_HardwareReview_V5_3_UNTESTED.FCStd)
- [Core STLs](study_STLs/) and [optional STLs](optional_accessory_STLs/)
- [Two core H2C plates](Astromech_Pi5_V5_3_H2C_SLICED_UNTESTED.3mf) and [nine-piece optional detail plate](Optional_Explorer_H2C_SLICED_UNTESTED.3mf)
- [Preview gallery](MakerWorld_Post_Assets/)

The new dock keeps the 145 × 91 mm conservative support polygon, measured contact area 10,928 mm², and 2,116 mm² intake section. In 32 explicitly assumed mass/distribution scenarios, projected center of mass remains within the support polygon with minimum 32.69 mm edge margin; minimum ideal tipping force 1.62 N applied 45 mm above the desk, dependent on assumptions. None of the eight modeled plug heads has positive-volume overlap with the new stand. Minimum plug clearance is 2.51 mm, and the lower rear USB stack head clearance improves from 2.37 to 6.81 mm. All four dock screw envelopes clear. Physical stand strength, sliding, actual cable force, adhesive fit, and thermal suitability remain untested.

New stand and knee insert meshes passed Text-to-CAD general PLA geometry rules. The stand retains overhang and knife edge warnings and now has generated automatic normal supports. Both core H2C plates resliced with no geometry warnings (8h13m, 214.66 g). The separate nine-piece optional black/orange plate resliced in about 22m, 4.62 g without generated supports. CLI retained known stock H2C T-command notices. Fresh Bambu CLI geometry previews replace stale template thumbnails; G-code bytes are preserved. No print was started.

Regenerate `cad run astromech_v5_3.py` and `cad run astromech_accessories.py` with Text-to-CAD 0.11.30. `check_leg_fit.py` runs with installed FreeCAD Python and accepts the V5.2 baseline directory as an optional argument. The [V5.2 baseline](https://github.com/samerfarida/astromech-pi5-case/tree/b65ad71df663db911f003906b132b9944f35442c/Astromech_Pi5_V5_2_UNTESTED) contains the previous dock and public hardware study, hardware provenance and retained main vent geometry. Local third-party cooler fit study remains local due unclear redistribution terms; public study uses independently modeled cooler illustration.
