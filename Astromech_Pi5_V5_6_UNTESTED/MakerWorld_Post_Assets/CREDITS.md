# V5.6 MakerWorld media — untested prototype

## Illustrated assembly manual

[MakerWorld / Bambu purchasing BOM](../MAKERWORLD_BOM.md) and [CSV worksheet](../MAKERWORLD_BOM.csv) link manufacturer listings and identify hardware that needs a new socket check.

- [23-page printable PDF](../V5_6_Assembly_Technical_Guide_UNTESTED.pdf)
- [Optional accessory bonding instructions](../OPTIONAL_ACCESSORIES.md) and [guide illustrations](Guide_Illustrations/). Green CAD overlays show intended adhesive contact zones; they are illustrative markers. The guide includes stills from the current assembly animations.

## Latest four-color assembly views

- [Front assembled view](V5_6_Single_Color_Assembly_Front_UNTESTED.png)
- [Left I/O](V5_6_Single_Color_Assembly_Left_IO_UNTESTED.png)
- [Rear I/O](V5_6_Single_Color_Assembly_Rear_IO_UNTESTED.png)
- [Four single-color print plates](V5_6_Single_Color_Print_Plates.png)

The three assembled pictures are renders of the existing V5.6 printable CAD parts with white dome, gray lower enclosure and antenna details, black stand and vents, and orange accents. Colors are approximate visual representations of the sliced filament swatches. The four animation guides and the PDF guide (revision 1.3) use the current color scheme, including the four single-color plate layout.

## Assembly animations

- [Exploded enclosure 360°](V5_6_Exploded_Assembly_360_UNTESTED.mp4) — 18 seconds, all 17 core and optional printable pieces.
- [Exploded Pi-only installation](V5_6_Exploded_Pi_Only_Assembly_UNTESTED.mp4) — 26 seconds, four new M2.5 blind-socket inserts, optional Active Cooler and four top-entry M2.5 × 6 mm mounting screws.
- [Exploded M.2 HAT+ Standard installation](V5_6_Exploded_HAT_Assembly_UNTESTED.mp4) — 36.5 seconds, same inserts, 16 mm male-to-female standoffs with 6 mm studs, actual vendor HAT CAD, supplied upper HAT screws, illustrative SSD and PCIe ribbon routing.
- [Exploded complete fastener guide](V5_6_Exploded_Fastener_Assembly_UNTESTED.mp4) — 45.5 seconds, twelve M3 and four M2.5 brass inserts, both board mounting options, four M3 × 12 stand screws, four M3 × 8 hatch screws and four M3 × 10 dome screws. Upper HAT and SSD screw meshes are illustrative; check and use the appropriate supplied hardware.

All four are silent H.264 MP4 videos at 1440 × 1080 with labeled stages. Each has a matching poster image and a four-second final screen with the four sliced plates. [Complete exploded Pi-only overview](V5_6_Pi_Only_Complete_Exploded_UNTESTED.png) and [complete exploded HAT overview](V5_6_HAT_Complete_Exploded_UNTESTED.png) are the current case-and-hardware gallery images. Other current gallery pictures include [all 16 insert locations](V5_6_All_16_Insert_Locations_UNTESTED.png), [screw directions](V5_6_Screw_Locations_UNTESTED.png), [eight modeled plug heads with the HAT inside](V5_6_All_8_Cable_Heads_Cutaway_UNTESTED.png), and [assembled rear/left IO](V5_6_Complete_Rear_IO_UNTESTED.png).

## CAD credits and assumptions

- Case, coupon and option-specific mounting envelopes are from the current V5.6 Text-to-CAD build and [exact fastener audit](../pi_mount_clearance_report.json).
- Raspberry Pi Ltd — [Pi 5 vendor STEP (RP-010083-CA-1)](https://pip.raspberrypi.com/categories/892-raspberry-pi-5) and [M.2 HAT+ Standard vendor STEP (RP-010916-CA-1)](https://pip.raspberrypi.com/categories/1000-raspberry-pi-m-2-m-key-hat), under their supplied MIT licenses.
- Ruiz Brothers / Adafruit — [Raspberry Pi 5 3D Printed Case CAD source](https://learn.adafruit.com/pi-5-case/cad-files), detailed third-party Active Cooler CAD reference aligned to the vendor Pi. Its dimensions differ from the [official Active Cooler drawing](https://datasheets.raspberrypi.com/cooling/raspberry-pi-active-cooler-mechanical-drawing.pdf). The original third-party geometry and local display meshes are retained locally; original project materials use the project's MIT license.
- Cable heads use the unchanged narrow modeled plug envelopes from the leg/cable fit audit. Curved cable tails are illustrative. Brass, screw and standoff shapes are nominal illustrative envelopes. The HAT is depicted on the actual vendor PCB thickness datum with a 16 mm spacer body. The adjusted ribbon and SSD allowance are illustrative; the separate supplied GPIO stacking header and contact insertion are simplified in the animation.

The staged movement illustrates intended installation directions. The visualizations and static CAD checks do not establish actual assembly motion, insert strength, fastener engagement, header mating depth, physical fit or thermal performance. Check the coupon, [hardware list](../HARDWARE.md), [assembly guide](../ASSEMBLY.md), and manufacturer's [HAT instructions](https://www.raspberrypi.com/documentation/accessories/m2-hat-plus.html).
