# Astromech Pi 5 Case — V4 prototype

An original droid-inspired upright enclosure for Raspberry Pi 5, developed in Text-to-CAD and FreeCAD. The front is cable-free. Power and two micro-HDMI connections exit the rear; four USB-A and Ethernet exit the left; microSD and power button are accessible at right. Separate colors, removable vent hatch, dome and dock.

**Pre-print prototype. Physical fit and thermal tests are outstanding.** The actual Pi 5 and M.2 HAT+ Standard CAD now fit digitally. The ribbon-to-cooler check is still open because an official Active Cooler STEP was not available.

![Actual Pi and official HAT assembly](Astromech_Pi5_V4_UNTESTED/MakerWorld_Post_Assets/V4_Vendor_Pi_HAT_All_8_Cables_UNTESTED.png)

## Current files

- [CAD source and dimensions](Astromech_Pi5_V4_UNTESTED/astromech_v4.py) and [design and validation notes](Astromech_Pi5_V4_UNTESTED/README.md)
- [Actual Pi and official HAT FreeCAD assembly](Astromech_Pi5_V4_UNTESTED/Actual_Pi5_HAT_and_Cables_V4_UNTESTED.FCStd)
- [Exact HAT/SSD/ribbon CAD report](Astromech_Pi5_V4_UNTESTED/actual_hat_ssd_ribbon_clearance.json), [eight-cable report](Astromech_Pi5_V4_UNTESTED/actual_pi_simultaneous_cable_check.json)
- [Printable study STLs](Astromech_Pi5_V4_UNTESTED/study_STLs), [editable Bambu project](Astromech_Pi5_V4_UNTESTED/Astromech_Pi5_V4_H2C_PREP_UNTESTED.3mf), [sliced but untested study](Astromech_Pi5_V4_UNTESTED/Astromech_Pi5_V4_H2C_SLICED_UNTESTED.3mf)
- [Current preview images](Astromech_Pi5_V4_UNTESTED/MakerWorld_Post_Assets)

| Digital check | Result |
|---|---|
| Actual HAT against case | 1.38 mm minimum clearance |
| Actual HAT against conservative cooler envelope | 0.8 mm minimum clearance |
| 2242 exposed SSD allowance | 18.8 mm minimum chassis clearance |
| Trial ribbon to chassis | 12.65 mm minimum clearance |
| Trial ribbon versus conservative cooler envelope | Overlap; actual cooler interference unresolved |
| Eight assumed plug heads versus stand | 2.35 mm minimum clearance |

The enclosure geometry and slices have not changed. Do not infer print readiness from the digital checks. Use physical measurements of the cooler, ribbon and selected SSD before printing the full case.

![Trial ribbon route](Astromech_Pi5_V4_UNTESTED/MakerWorld_Post_Assets/V4_Vendor_HAT_Ribbon_Route_UNVERIFIED.png)

## Licensing

Original project materials are under [MIT](LICENSE). Raspberry Pi Ltd's two independently licensed vendor STEP models are redistributed with their original guidance disclaimers and MIT notices: [Pi 5](vendor/LICENSE.txt), [M.2 HAT+ Standard](Astromech_Pi5_V4_UNTESTED/vendor_hat/LICENSE.txt). Raspberry Pi is a third-party trademark. This is an independent enclosure project.
