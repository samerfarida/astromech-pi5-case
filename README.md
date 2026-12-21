# Astromech Pi 5 — V5.2

An original upright droid-inspired Raspberry Pi 5 enclosure with rear power and dual micro-HDMI, left-side USB/Ethernet, right SD and power-button access, removable vent grille and room for an official Active Cooler and M.2 HAT+ Standard.

**Untested prototype.** V5.2 removes four redundant front wing openings, uses slimmer separately printable antennas and adds optional mechanical leg and dock detailing. The balanced four-corner fastener layout and primary cooling geometry remain.

![V5.2 with thin antennas, leg actuator panels, and foot treads](Astromech_Pi5_V5_2_UNTESTED/MakerWorld_Post_Assets/V5_2_Explorer_Assembly_UNTESTED.png)

## Build files

- [Hardware list and illustrated assembly guide](Astromech_Pi5_V5_2_UNTESTED/ASSEMBLY.md)
- [Parametric CAD source](Astromech_Pi5_V5_2_UNTESTED/astromech_v5_2.py), [accessory source](Astromech_Pi5_V5_2_UNTESTED/astromech_accessories.py), [assembly STEP](Astromech_Pi5_V5_2_UNTESTED/Astromech_Assembly_V5_2_UNTESTED.step), [FreeCAD hardware study](Astromech_Pi5_V5_2_UNTESTED/Actual_Pi5_HAT_HardwareReview_V5_2_UNTESTED.FCStd)
- [Core STLs](Astromech_Pi5_V5_2_UNTESTED/study_STLs) and [resliced H2C core project](Astromech_Pi5_V5_2_UNTESTED/Astromech_Pi5_V5_2_H2C_SLICED_UNTESTED.3mf)
- [Optional STLs](Astromech_Pi5_V5_2_UNTESTED/optional_accessory_STLs) and [separate nine-detail H2C plate](Astromech_Pi5_V5_2_UNTESTED/Optional_Explorer_H2C_SLICED_UNTESTED.3mf)
- [Clearance and validation notes](Astromech_Pi5_V5_2_UNTESTED/README.md), [measured vent sections and collision audit](Astromech_Pi5_V5_2_UNTESTED/v5_2_fit_report.json)
- [Preview gallery](Astromech_Pi5_V5_2_UNTESTED/MakerWorld_Post_Assets)

![Front with provisional wing vents removed](Astromech_Pi5_V5_2_UNTESTED/MakerWorld_Post_Assets/V5_2_Closed_Wing_Openings_UNTESTED.png)

CAD remeasurement confirms that the five primary vent group section areas remain unchanged and the four redundant openings are effectively closed. All nine nominal cosmetic pieces have zero positive-volume intersection with the enclosure, modeled electronics or cable access. Fastener and driver paths still pass the modeled checks. The new chassis and six distinct accessory STLs pass Text-to-CAD PLA FDM geometry checks. Both core plates and the separate nine-piece accessory plate sliced successfully, with no geometry warnings. No print was started.

The prototype still requires physical fit, hardware and adhesive retention, antenna strength and thermal tests.

## Licensing

Original files are provided under [MIT](LICENSE). Raspberry Pi vendor files retain the official [Pi 5](vendor/LICENSE.txt) and [M.2 HAT+](Astromech_Pi5_V5_2_UNTESTED/vendor_hat/LICENSE.txt) licensing notices and disclaimers. Detailed third-party cooler CAD stays local; public fit model contains an independent drawing-based cooler illustration. Prior versions remain in Git history, including [V5.1 hardware baseline](https://github.com/samerfarida/astromech-pi5-case/tree/b618ff996e79ba51ecbd09117820e3c128fc0eff).
