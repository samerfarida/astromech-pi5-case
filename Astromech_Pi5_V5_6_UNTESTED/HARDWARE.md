# V5.6 hardware list

**Build status.** The M2.5 and M3 insert coupons passed physical fit checks (3.3 mm and 4.0 mm pilots). The first enclosure print run is underway, with the black and orange jobs accepted by the A2L and H2C. Assembly, screw retention, cable fit and powered thermal validation are still pending.

The Pi board mounts to four independent top-entry M2.5 brass inserts. Choose screws for a bare Pi (with or without the Active Cooler), or compatible male-to-female spacers for a HAT+ build. Both use the same four mounting posts and 58 × 49 mm mounting pattern. Watch the [Pi-only installation](MakerWorld_Post_Assets/V5_6_Exploded_Pi_Only_Assembly.mp4), [HAT installation](MakerWorld_Post_Assets/V5_6_Exploded_HAT_Assembly.mp4), and [complete fastener guide](MakerWorld_Post_Assets/V5_6_Exploded_Fastener_Assembly.mp4) for the mounting locations and installation directions.

[Download the 23-page illustrated assembly and validation manual (PDF)](V5_6_Assembly_Technical_Guide.pdf) includes the installation sequence, tool list and calibration record.

The twelve M3 enclosure insert pilots are now Ø4.0 mm based on the user’s coupon fit. All four M2.5 Pi-post pilots are Ø3.3 mm based on the user’s [three-post calibration coupon](M2_5_Quick_Coupon_V5_6_H2C_SLICED.3mf) fit. Confirm personal insert retention and thread depth after cooling.

## Purchasing sources

Use the [MakerWorld and Bambu Maker’s Supply purchasing BOM](MAKERWORLD_BOM.md) and [shopping worksheet](MAKERWORLD_BOM.csv) for exact screw SKUs, filament colors, tools, required equipment and quantities. The Bambu AB011/AB012 heat-set insert sizes differ from the V5.6 calibrated insert bodies. They require a separate socket design and coupon check before use. For the current chassis use existing matching hardware. No compatible US catalog insert was found.

## Hardware for both configurations

| Qty | Specification | Location |
|---:|---|---|
| 4 | M2.5 × 4 mm-long brass heat-set inserts, assumed Ø3.6 mm body, Ø3.3 mm pilot (user coupon fit) | Four tall Pi mounting posts. Buy spares to calibrate. Measure the particular insert before printing. |
| 12 | M3 × 5 mm-long brass heat-set inserts, kit Ø4.2 mm OD, Ø4.0 mm pilot (user coupon fit) | Four top, four dock and four front chassis sockets |
| 4 | M3 × 10 mm socket-cap machine screws (Bambu AA159 candidate), head ≤Ø6 mm × 3.2 mm | Dome and orange collar, dropped through the four 37 mm screw guides |
| 4 | M3 × 12 mm socket-cap machine screws (Bambu AA038 candidate), same head envelope | Stand, from underside |
| 4 | M3 × 8 mm socket-cap machine screws (Bambu AA037 candidate), same head envelope | Front removable hatch |
| As needed | Thin removable double-sided adhesive/tape shims | Vent crown, eye, badge, optional antennas, utility panels, knee details and treads |
| 4 optional | Thin adhesive rubber feet | Under dock, clear of intake |

**Total enclosure inserts: 16** (12 M3 and 4 M2.5). Purchase additional sacrificial inserts to test each candidate diameter. The previously photographed M3 screw assortment and M3 insert kit cover the enclosure hardware. The user has physically tested M2.5 inserts in the compact calibration coupon.

## Option A — Raspberry Pi 5 only or Pi 5 + Active Cooler

| Qty | Specification |
|---:|---|
| 4 | M2.5 × 6 mm machine screws (Bambu AA029 candidate; under-head length), head ≤Ø4.5 × 2.5 mm in the checked envelope |
| 1 | Raspberry Pi 5 |
| 1 optional | Official Active Cooler, retaining its supplied spring-loaded mounting pins and thermal pads |

Reuse existing 6 mm lower HAT screws only if measured thread, head size and engagement match. Four screws go down through the PCB from above into the flush M2.5 inserts. The pilot depth is 4 mm with a 5.6 mm total blind tip relief. A 6 mm screw through nominal 1.6 mm PCB enters 4.4 mm; the actual vendor CAD PCB thickness measures 1.276 mm, producing 4.724 mm modeled penetration and 0.876 mm bottom clearance. Physical grip and screw travel remain to be verified.

## Option B — Raspberry Pi 5 + official M.2 HAT+ Standard

| Qty | Specification |
|---:|---|
| 4 | M2.5 male-to-female threaded standoffs, nominal 16 mm body, 6 mm male threaded stud, maximum Ø5.0 mm across corners (checked envelope) |
| 4 | Compatible short upper M2.5 HAT screws; use manufacturer's supplied screws only if they match the replacement female thread and usable depth |
| 1 | Official M.2 HAT+ Standard kit, including supplied 16 mm GPIO stacking header, PCIe ribbon, SSD drive screw |
| 1 | 2230 or 2242 NVMe M-key SSD |

The official kit provides threaded spacers with separate mounting screws. V5.6 uses male-to-female replacements with studs long enough to pass through the Pi PCB into the brass inserts. A 16 mm body matches the nominal official board spacing. The refined CAD solid-pair audit measured 0.132–0.456 mm cooler-to-HAT clearance at two PCB thickness datums. The optional 0.5 mm shim study is sensitivity only; verify actual header mating and screw depth before considering any shim. Verify actual part body size, male stud length, thread pitch, upper female depth, tool access and GPIO header seating. The exact reference model has a tight HAT/cooler gap with the vendor PCB thickness, so measure real parts before use. See [official HAT installation](https://www.raspberrypi.com/documentation/accessories/m2-hat-plus.html).

## Test coupon and tools

Print the [coupon-only sliced Bambu project](Fastener_Test_Coupon_H2C_SLICED_UNTESTED.3mf), 34 min 22 s and 11.56 g predicted. Its four tall posts replicate the mounting sockets, including the two reliefs. The front M3 row has 4.0, 3.9 and 3.8 mm pilots. The rear M2.5 row has 3.4, 3.3 and 3.2 mm pilots. Read the raised labels directly. Install inserts only when electronics are removed. Let the plastic cool and clean out debris before fitting the Pi. Test actual screw/insert engagement and standoff alignment in the coupon. The four tall posts use the user-confirmed Ø3.3 mm M2.5 pilot. Builders should calibrate for their own printer and insert kit.

Tools: calipers, temperature-controlled heat-set insert tool and correctly sized tip; matching M2.5/M3 hand drivers, a long dome driver shaft ≤Ø6.4 mm, and compatible slim tool for standoffs. Avoid forcing fasteners that bottom out or distort the PCB. V5.6 uses no separate moving hinge hardware.

Electronics and supplies: official 27 W USB-C power supply, microSD as needed, straight micro-HDMI/USB/Ethernet cables, Bambu PLA Basic Jade White 10100 (68.96 g), Black 10101 (56.65 g), Pumpkin Orange 10301 (8.16 g), Gray 10103 (78.37 g). Complete current single-color plates estimate 212.14 g plus any coupons; purchase margin recommended. Actual spool availability and thermal suitability need verification.
