# Astromech Pi 5 Case — V4 prototype

An original droid-inspired upright enclosure for Raspberry Pi 5, developed in Text-to-CAD and FreeCAD. The front is cable-free. Power and two micro-HDMI connections exit the rear; four USB-A and Ethernet exit the left; microSD and power button are accessible at right. Separate colors, removable vent hatch, dome and dock.

**Pre-print prototype. Physical fit and thermal tests are outstanding.** The actual Pi 5 and M.2 HAT+ Standard CAD and a detailed third-party Active Cooler model now have a digitally clear trial ribbon route. The cooler model differs from the official reference drawing and physical fit remains unverified.

![Actual Pi and official HAT assembly](Astromech_Pi5_V4_UNTESTED/MakerWorld_Post_Assets/V4_Cooler_Reviewed_All_8_Cables_UNTESTED.png)

## Current files

- [CAD source and dimensions](Astromech_Pi5_V4_UNTESTED/astromech_v4.py) and [design and validation notes](Astromech_Pi5_V4_UNTESTED/README.md)
- [Current Pi and official HAT FreeCAD assembly with drawing-based cooler illustration](Astromech_Pi5_V4_UNTESTED/Actual_Pi5_HAT_RibbonReview_V4_UNTESTED.FCStd)
- [Exact HAT/SSD/ribbon CAD report](Astromech_Pi5_V4_UNTESTED/actual_hat_ssd_ribbon_clearance.json), [eight-cable report](Astromech_Pi5_V4_UNTESTED/actual_pi_simultaneous_cable_check.json)
- [Printable study STLs](Astromech_Pi5_V4_UNTESTED/study_STLs), [editable Bambu project](Astromech_Pi5_V4_UNTESTED/Astromech_Pi5_V4_H2C_PREP_UNTESTED.3mf), [sliced but untested study](Astromech_Pi5_V4_UNTESTED/Astromech_Pi5_V4_H2C_RECHECKED_UNTESTED.3mf)
- [Current preview images](Astromech_Pi5_V4_UNTESTED/MakerWorld_Post_Assets)

| Digital check | Result |
|---|---|
| Actual HAT against case | 1.38 mm minimum clearance |
| Actual HAT against third-party cooler CAD | 0.46 mm minimum clearance |
| Cooler to chassis / shared spacer | 0.41 / 0.31 mm minimum clearance |
| 2242 exposed SSD allowance | 18.8 mm minimum chassis clearance |
| Trial ribbon to chassis | 12.65 mm minimum clearance |
| Refined 3.5 mm trial ribbon to third-party cooler CAD | 4.54 mm minimum clearance, zero overlap |
| Eight assumed plug heads versus stand | 2.35 mm minimum clearance |

The enclosure geometry is unchanged and both Bambu H2C plates were resliced successfully (7h43m, 215.17 g estimated). The detailed cooler reference has a heatsink measuring 63.502 × 42.503 mm, close to the official drawing’s 63.5 × 42.5 mm overall plan dimensions. The complete source assembly measures 64.755 × 43.525 × 19.25 mm including hardware, versus the official overall height of 13.7 mm. Physical mounting, thermal contact and cable insertion remain unverified. Review the [source comparison](Astromech_Pi5_V4_UNTESTED/cooler_reference/cooler_comparison_initial.json) and [refined ribbon clearance](Astromech_Pi5_V4_UNTESTED/cooler_reference/refined_ribbon_clearance.json). The public cooler illustration is independently modeled from the drawing, and the third-party CAD can be obtained from the [Adafruit source](https://learn.adafruit.com/pi-5-case/cad-files). No print has been started.

![Trial ribbon route](Astromech_Pi5_V4_UNTESTED/MakerWorld_Post_Assets/V4_Cooler_Reviewed_Ribbon_UNTESTED.png)

## Licensing

Original project materials are under [MIT](LICENSE). Raspberry Pi Ltd's two independently licensed vendor STEP models are redistributed with their original guidance disclaimers and MIT notices: [Pi 5](vendor/LICENSE.txt), [M.2 HAT+ Standard](Astromech_Pi5_V4_UNTESTED/vendor_hat/LICENSE.txt). Raspberry Pi is a third-party trademark. This is an independent enclosure project.
