# Astromech Pi 5 — V5.6 independent Pi mounting

Original upright explorer-droid-inspired Raspberry Pi 5 enclosure with rear power and HDMI, left USB/Ethernet, right microSD and button access, a vented service hatch, and separate printable parts. **Untested prototype.**

![V5.6 enclosure](Astromech_Pi5_V5_6_UNTESTED/MakerWorld_Post_Assets/V5_6_Complete_Case_UNTESTED.png)

V5.6 adds four independent top-entry M2.5 brass-insert sockets. Install a bare Pi with four M2.5 × 6 mm screws, or use four compatible 16 mm male-to-female M2.5 standoffs for the official M.2 HAT+ Standard. The two cooler pin reliefs remain. Physical hardware dimensions must be checked against the coupon before assembly.

## Current files

- [Hardware shopping list](Astromech_Pi5_V5_6_UNTESTED/HARDWARE.md) and [assembly guide](Astromech_Pi5_V5_6_UNTESTED/ASSEMBLY.md)
- [Coupon-only sliced H2C project](Astromech_Pi5_V5_6_UNTESTED/Fastener_Test_Coupon_H2C_SLICED_UNTESTED.3mf) (34 min 22 s, 11.56 g)
- [Text-to-CAD source](Astromech_Pi5_V5_6_UNTESTED/astromech_v5_6.py), [accessory source](Astromech_Pi5_V5_6_UNTESTED/astromech_accessories.py), [assembly STEP](Astromech_Pi5_V5_6_UNTESTED/Astromech_Assembly_V5_6_UNTESTED.step), [core STLs](Astromech_Pi5_V5_6_UNTESTED/study_STLs/)
- [Two-plate sliced H2C project](Astromech_Pi5_V5_6_UNTESTED/Astromech_Pi5_V5_6_H2C_SLICED_UNTESTED.3mf) and [optional nine-piece detail plate](Astromech_Pi5_V5_6_UNTESTED/Optional_Explorer_H2C_SLICED_UNTESTED.3mf)
- [Validation and source notes](Astromech_Pi5_V5_6_UNTESTED/README.md), [actual Pi, cooler and HAT fit report](Astromech_Pi5_V5_6_UNTESTED/pi_mount_clearance_report.json), [current media gallery](Astromech_Pi5_V5_6_UNTESTED/MakerWorld_Post_Assets)

![New bare Pi mount](Astromech_Pi5_V5_6_UNTESTED/MakerWorld_Post_Assets/V5_6_Bare_Pi_Mount_Exploded_UNTESTED.png)

The changed chassis and coupon passed Text-to-CAD general PLA FDM checks with warnings. Exact CAD found zero positive-volume interference for the new posts, M2.5 inserts, direct screw and replacement spacer envelopes with the Raspberry Pi vendor geometry and aligned detailed cooler reference. HAT vertical clearance depends on the actual PCB thickness: the refined solid-by-solid CAD check finds 0.132 mm at the thinner vendor-board datum and 0.456 mm at the nominal 1.6 mm PCB datum, with zero positive-volume overlap. The modeled ribbon clears the detailed cooler by at least 4.337 mm. Confirm actual component dimensions, header/ribbon engagement, fastener retention, plug fit, stability and thermals before full use.

The two core plates and standalone coupon sliced successfully in Bambu Studio. No print was started by this revision.

## Licensing and prior revisions

Original materials under [MIT](LICENSE). Raspberry Pi vendor STEP files retain their original [Pi 5](vendor/LICENSE.txt) and [M.2 HAT+](Astromech_Pi5_V5_6_UNTESTED/vendor_hat/LICENSE.txt) notices. The aligned Ruiz Brothers / Adafruit cooler CAD appears in attributed rendered previews; the underlying third-party CAD source is retained locally. [Preview credits](Astromech_Pi5_V5_6_UNTESTED/MakerWorld_Post_Assets/CREDITS.md).

The [V5.5 media gallery](https://github.com/samerfarida/astromech-pi5-case/tree/75c9e415e5949ef0ab43b223fb82df869fdf6bbc/Astromech_Pi5_V5_5_UNTESTED/MakerWorld_Post_Assets) includes all three prior assembly videos. The hardware and fastener videos depict the previous underside Pi mounting. The current V5.6 assembly guide describes the new system. Older revisions remain available through Git history.
