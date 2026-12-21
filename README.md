# Astromech Pi 5 — V5.1

Original upright droid-inspired Raspberry Pi 5 enclosure with rear power/dual micro-HDMI, left USB/Ethernet, right SD and button access, vented removable hatch and stock M.2 HAT+ Standard and Active Cooler space.

**Untested prototype.** Current V5.1 corrects rear screw spacing, reinforces the four hatch fasteners, and offers separately printable optional explorer-inspired details.

![Current case with optional accessories](Astromech_Pi5_V5_1_UNTESTED/MakerWorld_Post_Assets/V5_1_Explorer_Accessories_UNTESTED.png)

## Build

- [Hardware list and illustrated assembly guide](Astromech_Pi5_V5_1_UNTESTED/ASSEMBLY.md)
- [Text-to-CAD parametric source](Astromech_Pi5_V5_1_UNTESTED/astromech_v5_1.py), [optional accessory source](Astromech_Pi5_V5_1_UNTESTED/astromech_accessories.py), [assembly STEP](Astromech_Pi5_V5_1_UNTESTED/Astromech_Assembly_V5_1_UNTESTED.step), [FreeCAD hardware fit study](Astromech_Pi5_V5_1_UNTESTED/Actual_Pi5_HAT_HardwareReview_V5_1_UNTESTED.FCStd)
- [Core printable STLs](Astromech_Pi5_V5_1_UNTESTED/study_STLs) and [two sliced H2C plates](Astromech_Pi5_V5_1_UNTESTED/Astromech_Pi5_V5_1_H2C_SLICED_UNTESTED.3mf)
- [Optional antenna and panel STLs](Astromech_Pi5_V5_1_UNTESTED/optional_accessory_STLs) and [separately sliced optional plate](Astromech_Pi5_V5_1_UNTESTED/Optional_Explorer_H2C_SLICED_UNTESTED.3mf)
- [Latest CAD and validation notes](Astromech_Pi5_V5_1_UNTESTED/README.md) and [preview gallery](Astromech_Pi5_V5_1_UNTESTED/MakerWorld_Post_Assets)

![Five accessories are optional; core assembly uses twelve M3 inserts](Astromech_Pi5_V5_1_UNTESTED/MakerWorld_Post_Assets/V5_1_Assembly_Hardware_UNTESTED.png)

The four-corner rear mounting correction has zero tested modeled intersections with the actual board, HAT, detailed reference cooler and eight assumed cable heads. New rear driver-access collars passed PLA FDM geometry checks. Both core plates and the optional accessory plate sliced successfully. Actual fastener threads, insert pullout, cooler fit, ribbon strain, adhesive strength and thermal behavior remain outstanding. No print was started.

## Licensing

Original project materials use the [MIT license](LICENSE). Raspberry Pi vendor models retain their own original [Pi 5](vendor/LICENSE.txt) and [HAT+](Astromech_Pi5_V5_1_UNTESTED/vendor_hat/LICENSE.txt) notices. The detailed third-party cooler CAD is retained locally; the public fit study uses independent drawing-based illustration. Previous versions, including the [V5 cooling baseline](https://github.com/samerfarida/astromech-pi5-case/tree/79d2e89365af28192cf619b007a9d0cfd5c1e4d5), are preserved in Git history.
