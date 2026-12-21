# V5.5 hardware shopping list — untested prototype

Print the mounting coupon and check the hardware before committing the case. The screw specifications below are drawn from the photographed fastener kits and nominal CAD checks. Measure the actual HAT spacer thread and available depth and test the heat-set inserts in the printed material. Screw lengths are measured from beneath the head.

## Hardware already on hand

The photographs identify the Fgruh socket-cap assortment (M3×6, ×8, ×10, ×12), FFVRVSS heat-set kit (M3×5 inserts, labeled Ø4.2 mm body / Ø3.8 mm entry), Zuorery M2 assortment, and IEXCELL M3×5 flanged buttons. This version uses the Fgruh M3×8, ×10 and ×12 socket caps and the FFVRVSS M3×5 inserts. The M2 assortment and short flanged buttons are not needed for the enclosure joints. The user confirmed the official HAT kit is available and measured the supplied lower screw under-head length as 6 mm. Head diameter and usable spacer thread depth remain to be checked. The M3 cap-head nominal envelope is based on [ISO 4762 dimensions](https://eshop.wurth.de/Hexagon-Socket-Head-Cap-Screw-full-thread-ISO-4762-DIN-912-steel-129-plain-with-full-thread-SCR-CYL-ISO4762-129-HS25-M3X25-25/008393%2025.sku/en/US/EUR/) (Ø5.5 × 3 mm) and the CAD allows Ø6 × 3.2 mm.

## Enclosure fasteners

| Quantity | Hardware | Where it goes |
|---:|---|---|
| 4 | Stock M2.5 × 6 mm lower HAT spacer screws, assumed head maximum Ø5 × 2.5 mm high | Pi mounting bosses and PCB into the four supplied HAT spacers. Verify actual screw length and spacer depth using the coupon; 6 mm under-head length was user-measured; verify actual head diameter and spacer depth. |
| 4 | M3 × 10 mm machine screws, head maximum Ø6 × 3.2 mm high | Dome and orange collar, through all four 37 mm screw guides into top chassis inserts. |
| 4 | M3 × 12 mm machine screws, head maximum Ø6 × 3.2 mm high | Stand into the lower chassis inserts, from the underside. |
| 4 | M3 × 8 mm machine screws, head maximum Ø6 × 3.2 mm high | Removable front hatch. |
| 12 | M3 brass through-thread heat-set inserts, nominal 5 mm long; kit OD Ø4.2 mm and entry Ø3.8 mm; default pilot Ø3.9 mm pending calibration | Four dome, four stand and four hatch. Test the actual insert before use. |
| 1 roll | Thin removable double-sided adhesive tape | Crown fit shims, eye, badge and optional mechanical accents. |
| 4 (optional) | Thin self-adhesive rubber feet | Under the stand, outside the intake. |

**Total for the printed case: 12 M3 machine screws plus 4 stock HAT lower screws and 12 heat-set inserts.** The HAT's supplied upper and lower screws and spacers are reused; the photographed kits provide the 12 M3 screws and 12 inserts. No nuts or moving leg hinge hardware are required by the current design. The pictured kits contain sufficient labeled quantities for the twelve enclosure screws and twelve inserts; count the actual remaining stock.

## Raspberry Pi components

| Quantity | Item |
|---:|---|
| 1 | [Raspberry Pi 5](https://www.raspberrypi.com/products/raspberry-pi-5/) |
| 1 | [Official Raspberry Pi Active Cooler](https://www.raspberrypi.com/products/active-cooler/) with its thermal pads and two push pins |
| 1 | [Official Raspberry Pi M.2 HAT+ Standard](https://www.raspberrypi.com/products/m2-hat-plus/) including its PCIe ribbon, 16 mm GPIO stacking header, threaded spacers, HAT screws and SSD attachment screw |
| 1 | M-key NVMe SSD, 2230 or 2242 form factor (verify actual thickness and component clearance) |
| 1 | [Official 27 W USB-C power supply](https://www.raspberrypi.com/products/27w-power-supply/) |
| 1 (as needed) | microSD card for setup or boot |
| As needed | Micro-HDMI display cables, USB peripherals and Ethernet cable; check actual plug-head and cable clearance |

The official Standard HAT supports 2230 and 2242 form factors and includes the spacer and stacking hardware. See the [manufacturer assembly instructions](https://www.raspberrypi.com/documentation/accessories/m2-hat-plus.html). The enclosure geometry has not been physically fit-tested.

## Tools and printing supplies

- Calipers, a screwdriver or long bit that matches the selected screw heads (shaft maximum Ø6.4 mm for dome access), and a temperature-controlled heat-set insert tool with compatible tip.
- Light-grey PLA shell filament, black PLA structural/detail filament and orange PLA accent filament, following the current sliced project. Estimates from the saved H2C slice include support and purge: core approximately 154.70 g light, 57.34 g black, 6.36 g orange; optional details approximately 1.65 g black and 2.96 g orange. Total approximately 223.01 g with all optional parts. Confirm actual spool capacity and filament settings before printing.
- Remove support and debris, test screw drop and driver access through the four dome guides, and confirm insert depth and physical fit before tightening hardware.

See [illustrated assembly instructions](ASSEMBLY.md), [nominal screw-path checks](fastener_geometry_report.json), [core sliced Bambu project](Astromech_Pi5_V5_5_H2C_SLICED_UNTESTED.3mf) and [optional accessory plate](Optional_Explorer_H2C_SLICED_UNTESTED.3mf).

## First physical test

Use the revised 70 × 67 mm mounting coupon before the full case. The three insert test holes have raised diameter labels on the front shelf: from left to right, 4.0, 3.9 and 3.8 mm. The 1 mm wide markings are 0.8 mm high, with a corresponding post directly behind each label. The four board screw posts retain the original test dimensions. Select the snug pilot after trying your actual inserts in the same material and settings. The current parameter `m3_insert_pilot_diameter` is 3.9 mm. The printed Pi seats are 1.0 mm thick with a Ø6.0 mm head/driver bore; test all four stock screws through the coupon and PCB into the actual supplied spacers. The user-measured 6 mm under-head screw leaves 3.4 mm nominal engagement; the real stock head diameter and spacer thread depth are unverified. Never force a shallow or bottoming screw; update `stock_screw_seat_web` or select a suitable screw after measurement.

The exact solid comparison found zero added stand material and zero added chassis material outside the existing fastener recesses. See [clearance containment audit](change_containment_report.json). [Stock screw section](MakerWorld_Post_Assets/V5_5_Stock_Screw_Cutaway_UNTESTED.png) and [stand screw section](MakerWorld_Post_Assets/V5_5_Stand_Screw_Cutaway_UNTESTED.png) illustrate the nominal fastener paths.

**First print option:** [coupon-only sliced H2C project](Fastener_Test_Coupon_H2C_SLICED_UNTESTED.3mf) (approximately 29 minutes and 8.71 g of light PLA). The core project also includes the same coupon.
