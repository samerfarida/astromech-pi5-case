# Astromech Pi 5 V5.1 (untested)

Current original upright droid-inspired enclosure for the Raspberry Pi 5 with its official Active Cooler and M.2 HAT+ Standard stock hardware. V5.1 fixes the asymmetric rear screw pattern, reinforces front hatch sockets and provides optional independently printable explorer-style accents.

Start with the [hardware BOM and assembly guide](ASSEMBLY.md).

## Current design

![Optional antenna and service accents](MakerWorld_Post_Assets/V5_1_Explorer_Accessories_UNTESTED.png)

Power and two micro-HDMI ports face rear, four USB-A and Ethernet face left, and SD/power-button access remain on the right. Both rear fasteners are now spread 80 mm apart, both front fasteners 56 mm apart. The rear posts and insert sockets were checked against actual vendor CAD, and the hood has integral access collars. Stock cooler-to-case local push-pin clearance remains 1.5127 mm; the tight cooler/HAT clearance is still 0.4562 mm with modeled stock spacers. Physical fit and thermal testing remain outstanding.

See [V5 cooling baseline](https://github.com/samerfarida/astromech-pi5-case/tree/79d2e89365af28192cf619b007a9d0cfd5c1e4d5) for initial source provenance, baseline detailed cooler audit and thermal discussion. The main vent section comparisons were repeated for V5.1 and remain the same. Current [boss and ventilation report](boss_airflow_report.json), [fastener report](fastener_geometry_report.json), [rear post and anchor clearance checks](reinforcement_clearance_bounds.json), [accessory fit report](accessory_fit_report.json), and [printed-part checks](geometry_checks.json) contain the results.

Run `cad run astromech_v5_1.py` and `cad run astromech_accessories.py` using installed Text-to-CAD 0.11.30. The V5.1 fit update script accepts the V5 baseline directory as its positional argument; the boss/airflow script accepts the V4 baseline directory containing the aligned local third-party cooler STEP. Both previous commits are linked in the assembly guide and prior V5 baseline. The manufacturer's Pi/HAT STEP files retain their licenses; the public FreeCAD study has independent drawing-based cooler illustration, and the third-party exact version remains local.

Two core H2C plates and a separate five-piece optional accessory plate were sliced with no Bambu geometry warnings. Core 8h06m / 213.49 g, optional about 20m / 4.01 g. No job was sent. Actual hardware dimensions, retention and thermal testing are still required.
