# V5.6 purchasing BOM — Bambu Lab US Maker’s Supply

The sole purchasing source is the [official US Maker’s Supply storefront](https://us.store.bambulab.com/maker-supply). This worksheet covers one complete 17-piece V5.6 enclosure, with either Pi-only or M.2 HAT+ Standard mounting. The M2.5 and M3 insert coupons passed physical fit checks (3.3 mm and 4.0 mm pilots). The first enclosure print run is underway, with the black and orange jobs accepted by the A2L and H2C. Assembly, screw retention, cable fit and powered thermal validation are still pending. Use the quantities below for one build; pack quantities are for purchasing and spare calibration pieces. Product listings were located in the US storefront; verify the selected SKU and actual fit. Items without a confirmed compatible US catalog product are recorded as required equipment or unresolved requirements, with no other retailer links. Store stock, pricing and local availability vary by region. Select the exact SKU and confirm the displayed pack size at checkout.

## 1. Filament — Bambu PLA Basic 1.75 mm

Use the [US Bambu PLA Basic catalog](https://us.store.bambulab.com/products/pla-basic-filament). One spool or refill of each color is sufficient for one enclosure, if enough filament remains on the spool. Purchase a reusable spool if ordering a refill without one.

| Plate | Bambu color / code | Estimate incl. supports | Allow at least (rounded) |
|---|---|---:|---:|
| 1 — dome | Jade White 10100 | 68.96 g | 85 g |
| 2 — stand and vents | Black 10101 | 56.65 g | 70 g |
| 3 — collar and accents | Pumpkin Orange 10301 | 8.16 g | 15 g |
| 4 — lower enclosure, antennas and stripe | Gray 10103 | 78.37 g | 100 g |
| Total | Four single-color plates | 212.14 g | 270 g |

The allowance is a shopping margin for purge, calibration and handling, not a measured consumption. A separate insert coupon uses approximately 11.56 g, plus any additional trial prints. The current H2C file uses Generic PLA for white and gray and PLA Basic for black and orange; the four Bambu colors are purchasing matches (white and gray are approximate visual matches). Select the actual filament preset and reslice when changing materials. PLA thermal suitability for the enclosed Pi/SSD has not been physically established. [Complete sliced project](Astromech_Pi5_V5_6_H2C_4_Color.3mf).

## 2. Maker's Supply — screws for the existing V5.6 model

| Used | Product ID | Exact selection | Purchase | Where |
|---:|---|---|---|---|
| 4 | AA037 | M3 × 8 mm SHCS | 1 pack (20) | Front hatch |
| 4 | AA159 | M3 × 10 mm SHCS | 1 pack (20) | Dome and collar |
| 4 | AA038 | M3 × 12 mm SHCS | 1 pack (20) | Stand underside |
| 4, option A only | AA029 | M2.5 × 6 mm SHCS | 1 pack (20) | Pi-only board mounting |

The M3 full-thread cap screws have a Ø5.4 × 2.8 mm head and H2.5 hex drive, within the V5.6 modeled Ø6 × 3.2 mm envelope. The M2.5 × 6 screw has a Ø4.3 × 2.35 mm head, H2 drive, within the modeled Ø4.5 × 2.5 mm envelope. Length is measured under the head. These are dimensional candidates; verify actual driver and thread engagement on a coupon. Avoid self-tappers, flat heads or the larger Ø4.7 mm M2.5 button head.

- [US M3 socket head cap screws (full thread)](https://us.store.bambulab.com/products/m3-socket-head-cap-machine-screws-shcs-1).
- [US M2.5 socket head cap screws](https://us.store.bambulab.com/products/m2-5-socket-head-cap-machine-screws-shcs).

## 3. Heat-set inserts — V5.6 purchase exception

| Used | V5.6 insert body and calibrated pilot | Bambu catalog candidate | Status |
|---:|---|---|---|
| 4 | M2.5, approx. Ø3.6 × 4 mm long; Ø3.3 mm pilot | AB011, M2.5 × Ø4 × 4 mm, 20/pack | Larger OD; requires new coupon and modeled socket clearance review |
| 12 | M3, Ø4.2 × 5 mm long; Ø4.0 mm pilot | AB012, M3 × Ø5 × 4 mm, 20/pack | Larger OD and shorter length; requires new coupon, socket and screw engagement review |

Source: [Bambu round threaded brass heat-insert nut catalog](https://us.store.bambulab.com/products/round-threaded-brass-heat-insert-nut). **Do not select AB011 or AB012 as compatible V5.6 BOM entries.** They are candidates for a future separately validated Maker's Supply hardware variant. Keep the current 3.3/4.0 mm sockets and original tested hardware for this build. Do not force either catalog insert into the current chassis.

The calibrated hardware already owned by the builder is the current fit basis. No matching M2.5 Ø3.6 × 4 mm or M3 Ø4.2 × 5 mm insert was found in the official US insert listing. For a Bambu-only hardware release, revise the sockets for AB011 and AB012, then validate new coupons and hardware engagement.

The builder's own insert sets passed the individual 3.3 and 4.0 mm pilot coupons. Other suppliers, knurls, materials and printers may alter fit. [Hardware list](HARDWARE.md) and [calibration project](Fastener_Test_Coupon_H2C_SLICED_UNTESTED.3mf).

## 4. Required equipment without a confirmed Bambu US purchase match

These are functional prerequisites for the Pi case. They have no purchase entries in the Bambu-only BOM.

| Qty | Required item / specification |
|---:|---|
| 1 | Raspberry Pi 5, RAM of choice |
| 1 | Official 27 W USB-C power supply |
| 1 optional A; required for modeled CAD stack B | Official Active Cooler with included pins and pads |
| 1 optional | Compatible microSD card |
| 1, B only | Official M.2 HAT+ Standard, including 16 mm GPIO stacking header, PCIe ribbon and SSD retaining screw |
| 1, B only | M-key NVMe SSD, 2230 or 2242 |
| 4, B only | M2.5 male-to-female spacers, 16 mm body and 6 mm stud; confirm ≤5 mm body across corners, female depth and stack clearance |
| 4, B only | Short M2.5 upper HAT screws; reuse kit screws if thread depth is compatible |

Use existing equipment. The required Pi electronics and compatible replacement standoffs have no verified Maker’s Supply listing. Optional cables need narrow straight plugs, latch access and bend clearance.

## 5. Bambu US tools, finishing and adhesive

| Qty | Official US store product | Application |
|---:|---|---|
| 1 | [USB-C soldering iron kit for heat-set inserts](https://us.store.bambulab.com/products/usb%E2%80%91c-soldering-iron-kit-for-heat-set-inserts) | 100 W, temperature-controlled kit with M2.5 and M3 insert tooling and PD adapter |
| 1 alternate | [Heat-Stake Nut Tool Tip Set](https://us.store.bambulab.com/products/heat-stake-nut-tool-tip-set-1pcs) | Alternative tips only for a compatible existing iron; verify interface |
| 1 | [Maker's Supply Screwdriver Kit](https://us.store.bambulab.com/products/maker-s-supply-screwdriver-kit), H2.0 QA023 | M2.5 screw driver; select handle and H2.0 bits |
| 1 | [L Type H2.5 Hex Wrench](https://us.store.bambulab.com/products/l-type-hex-wrench), QA006 (2 pcs) | M3 screw driver; long straight tool may be needed for dome reach >37 mm, shaft ≤6.4 mm |
| 1 | [Print Finishing Kit](https://us.store.bambulab.com/products/print-finishing-kit) | Select the option containing flush cutter, 4-piece needle file set, scraper and deburring tool |
| 1 optional pack | [Rectangular Double Sided Foam Tape](https://us.store.bambulab.com/products/square-double-sided-foam-tape), NB001 20 × 20 mm, 1.1 mm | Flat cosmetic accents only, after checking fit. Strong adhesive; keep crown removable |

Use existing calipers, heat-safe rest/mat, safety glasses, slim spacer wrench, scissors, long nose pliers and a sufficiently long straight H2.5 driver where necessary. No exact matching Bambu SKU was verified for these requirements. Thin removable adhesive for the close-fit cosmetic details and optional non-slip feet also remain unresolved in the US catalog. Leave tight optional accents unbonded until a compatible adhesive is validated. Do not force the 1.1 mm foam tape into close-fitting recesses. Follow the tool and adhesive instructions.

## 6. MakerWorld BOM entry checklist

Use the [US Maker’s Supply catalog](https://us.store.bambulab.com/maker-supply) when selecting MakerWorld BOM entries. [CSV purchasing worksheet](MAKERWORLD_BOM.csv) is for manual SKU lookup; no CSV import is assumed.

- Add AA037, AA159, AA038 to Kits & Parts, each four required pieces (one 20-piece retail pack).
- If showcasing Pi-only mounting as the default, add AA029 four required pieces (one 20-piece pack). Describe the alternative HAT hardware separately.
- Select Bambu PLA Basic colors 10100, 10101, 10301 and 10103 in Filaments & Materials. Record plate weights from section 1; use the displayed unit of the MakerWorld input.
- List the Pi hardware and unresolved requirements in the assembly instructions without purchase links. AB011 and AB012 require a new hardware variant before they can be added to the compatible BOM.
- Attach the [assembly PDF](V5_6_Assembly_Technical_Guide.pdf), [assembly guide](ASSEMBLY.md), [hardware list](HARDWARE.md), and [optional detail guide](OPTIONAL_ACCESSORIES.md). Include the current project, pictures and four videos.
- Record completed coupon and print checks; complete assembly, cable fit, retention and thermal tests before public release.

This worksheet prepares the listing and shopping list. It is not a live MakerWorld upload, checkout or claim of tested Bambu insert compatibility.
