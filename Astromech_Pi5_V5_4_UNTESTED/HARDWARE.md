# V5.4 hardware shopping list — untested prototype

Print the mounting coupon and check the hardware before committing the case. The screw specifications below are nominal CAD-checked purchase candidates. Measure the actual HAT spacer thread and available depth and test the heat-set inserts in the printed material. Screw lengths are measured from beneath the head.

## Enclosure fasteners

| Quantity | Hardware | Where it goes |
|---:|---|---|
| 4 | M2.5 × 16 mm low-profile machine screws, head maximum Ø5 × 1.7 mm high | Pi mounting bosses and PCB into the four supplied HAT spacers. Candidate length only; verify spacer depth. |
| 4 | M3 × 10 mm machine screws, head maximum Ø6 × 2.5 mm high | Dome and orange collar, through all four 37 mm screw guides into top chassis inserts. |
| 4 | M3 × 14 mm machine screws, head maximum Ø6 × 2.5 mm high | Stand into the lower chassis inserts, from the underside. |
| 4 | M3 × 8 mm machine screws, head maximum Ø6 × 2.5 mm high | Removable front hatch. |
| 12 | M3 brass through-thread heat-set inserts, nominal 5 mm long; choose a manufacturer's insert intended for a Ø4.2 mm pilot hole | Four dome, four stand and four hatch. Test the actual insert before use. |
| 1 roll | Thin removable double-sided adhesive tape | Crown fit shims, eye, badge and optional mechanical accents. |
| 4 (optional) | Thin self-adhesive rubber feet | Under the stand, outside the intake. |

**Total for the printed case: 16 machine screws and 12 heat-set inserts.** The HAT's supplied upper screws and spacers are reused in addition to these. No nuts or moving leg hinge hardware are required by the current design. Buying a few extra screws and inserts is useful for testing.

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
- White/light shell filament, black structural/detail filament and orange accent filament, following the current sliced project. Estimates from the saved H2C slice include support and purge: core approximately 154.47 g light, 57.37 g black, 6.32 g orange; optional details approximately 1.65 g black and 2.96 g orange. Total approximately 222.78 g with all optional parts. Confirm actual spool capacity and filament settings before printing.
- Remove support and debris, test screw drop and driver access through the four dome guides, and confirm insert depth and physical fit before tightening hardware.

See [illustrated assembly instructions](ASSEMBLY.md), [nominal screw-path checks](fastener_geometry_report.json), [core sliced Bambu project](Astromech_Pi5_V5_4_H2C_SLICED_UNTESTED.3mf) and [optional accessory plate](Optional_Explorer_H2C_SLICED_UNTESTED.3mf).
