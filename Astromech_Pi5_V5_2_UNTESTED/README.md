# Astromech Pi 5 V5.2 — untested prototype

Original upright droid-inspired Raspberry Pi 5 enclosure, with the official Active Cooler and M.2 HAT+ Standard stock hardware. V5.2 closes four provisional front wing vents, trims the two removable antennas, and adds two mechanical leg fascias and two dock tread accents as separately printable optional parts.

![Current explorer-style case](MakerWorld_Post_Assets/V5_2_Explorer_Assembly_UNTESTED.png)

- [Hardware quantities and illustrated assembly guide](ASSEMBLY.md)
- [Text-to-CAD parametric core](astromech_v5_2.py) and [accessories](astromech_accessories.py)
- [Clearance and ventilation remeasurement](v5_2_fit_report.json), [core geometry checks](geometry_checks.json), [accessory fit checks](accessory_fit_report.json), [manufacturability reports](DFM/)
- [Actual vendor Pi/HAT CAD fit study](Actual_Pi5_HAT_HardwareReview_V5_2_UNTESTED.FCStd), with independent cooler illustration
- [Text-to-CAD assembly STEP](Astromech_Assembly_V5_2_UNTESTED.step) and [decorated STEP](Optional_Explorer_Assembly_V5_2_UNTESTED.step)
- [Core print STLs](study_STLs/) and [optional accessory STLs](optional_accessory_STLs/)
- [Two core H2C plates](Astromech_Pi5_V5_2_H2C_SLICED_UNTESTED.3mf) and [optional nine-piece accessory plate](Optional_Explorer_H2C_SLICED_UNTESTED.3mf)

The V5.1 balanced four-corner fastener axes, screw quantities, reinforced insert sockets, port positions, dock footprint and main vent groups are retained. The new closures reduce the four wing sampling sections from approximately 193 mm² to effectively zero while all five dedicated vent sampling sections remain identical. Conservative clearance to vendor hardware and cable proxies is at least 16.49 mm for the new wall material and 16.5 mm for the accessories. There are no intersections in the modeled enclosure, accessory or access-envelope checks.

All newly changed meshes pass the Text-to-CAD general PLA FDM check. Chassis and existing dome retain supports. Bambu CLI returned success with empty geometry warning strings for both core plates and the optional plate; core approximately 8h02m/212.72 g, optional 25m/5.60 g. The optional plate uses black and orange and no generated supports. Fresh previews exported with Bambu's own CLI replace stale template plate thumbnails, with all embedded G-code bytes unchanged. The existing stock H2C analyzer notices remain. No print was sent.

Rebuild using installed Text-to-CAD 0.11.30 (`cad run astromech_v5_2.py`, then `cad run astromech_accessories.py`). `check_v5_2_fit.py` uses the [V5.1 baseline](https://github.com/samerfarida/astromech-pi5-case/tree/b618ff996e79ba51ecbd09117820e3c128fc0eff/Astromech_Pi5_V5_1_UNTESTED) and can take the baseline directory as an argument. The fastener geometry check was rerun after closing the apertures and confirms the retained fastening arrangement; the new closure check compares detailed existing local CAD against added wall material. The balanced rear-post report is retained from V5.1 because its geometry is unchanged. See the prior [V5 thermal baseline](https://github.com/samerfarida/astromech-pi5-case/tree/79d2e89365af28192cf619b007a9d0cfd5c1e4d5) for official source provenance and the reference cooler dimensional uncertainties.

Physical fit, screw and adhesive retention, antenna durability, plug access, cooling and thermal suitability require testing. Manufacturer Pi and HAT STEP licenses are retained. The exact detailed cooler reference remains local because third-party redistribution terms were unresolved.
