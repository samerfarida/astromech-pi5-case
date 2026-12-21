# V5.6 purchasing BOM — MakerWorld / Maker's Supply

Catalog research for one complete 17-piece V5.6 enclosure, with either Pi-only or M.2 HAT+ Standard mounting. The model is an untested prototype. Use the quantities below for one build; pack quantities are for purchasing and spare calibration pieces. Catalog names, dimensions and product IDs were checked against the linked listings or drawings. Store stock, pricing and local availability vary by region. Select the exact SKU and confirm the displayed pack size at checkout.

## 1. Filament — Bambu PLA Basic 1.75 mm

Use the [Bambu PLA Basic catalog](https://bambulab-us.myshopify.com/products/pla-basic-filament) and [manufacturer's color chart](https://store.bblcdn.com/s4/default/a33986cf4928404cb7056cb374da4984/Bambu_PLA_Basic_Hex_Code.pdf#page=1). One spool or refill of each color is sufficient for one enclosure, if enough filament remains on the spool. Purchase a reusable spool if ordering a refill without one.

| Plate | Bambu color / code | Estimate incl. supports | Allow at least (rounded) |
|---|---|---:|---:|
| 1 — dome | Jade White 10100 | 68.96 g | 85 g |
| 2 — stand and vents | Black 10101 | 56.65 g | 70 g |
| 3 — collar and accents | Pumpkin Orange 10301 | 8.16 g | 15 g |
| 4 — lower enclosure, antennas and stripe | Gray 10103 | 78.37 g | 100 g |
| Total | Four single-color plates | 212.14 g | 270 g |

The allowance is a shopping margin for purge, calibration and handling, not a measured consumption. A separate insert coupon uses approximately 11.56 g, plus any additional trial prints. The current H2C file uses Generic PLA for white and gray and PLA Basic for black and orange; the four Bambu colors are purchasing matches (white and gray are approximate visual matches). Select the actual filament preset and reslice when changing materials. PLA thermal suitability for the enclosed Pi/SSD has not been physically established. [Complete sliced project](Astromech_Pi5_V5_6_H2C_SINGLE_COLOR_PLATES_SLICED_UNTESTED.3mf).

## 2. Maker's Supply — screws for the existing V5.6 model

| Used | Product ID | Exact selection | Purchase | Where |
|---:|---|---|---|---|
| 4 | AA037 | M3 × 8 mm SHCS | 1 pack (20) | Front hatch |
| 4 | AA159 | M3 × 10 mm SHCS | 1 pack (20) | Dome and collar |
| 4 | AA038 | M3 × 12 mm SHCS | 1 pack (20) | Stand underside |
| 4, option A only | AA029 | M2.5 × 6 mm SHCS | 1 pack (20) | Pi-only board mounting |

The M3 full-thread cap screws have a Ø5.4 × 2.8 mm head and H2.5 hex drive, within the V5.6 modeled Ø6 × 3.2 mm envelope. The M2.5 × 6 screw has a Ø4.3 × 2.35 mm head, H2 drive, within the modeled Ø4.5 × 2.5 mm envelope. Length is measured under the head. These are dimensional candidates; verify actual driver and thread engagement on a coupon. Avoid self-tappers, flat heads or the larger Ø4.7 mm M2.5 button head.

- M3 [Maker's Supply catalog with pack sizes](https://bambu-lab-global.myshopify.com/en-hk/products/m3-socket-head-cap-machine-screws-shcs-1) and [Bambu size drawing](https://store.bblcdn.com/s1/default/d3541ec3d2dd46a48bc15cae57f9631c/M3_Socket_Head_Cap_Machine_Screws_SHCS.pdf#page=1).
- M2.5 [Maker's Supply machine screw category](https://bambu-lab-global.myshopify.com/collections/machine-screws), [Bambu drawing](https://store.bblcdn.com/s7/default/a703d0fd76d541e39fb4c292c718c0ff/M2.5_Socket_Head_Cap_Machine_Screws_SHCS_cfac64ba-96fa-445e-b553-090c15558ebf.pdf#page=1) and [AA029 pack listing](https://www.innoaddi.com/products/m2-5-socket-head-cap-machine-screws-shcs).

## 3. Heat-set inserts — V5.6 purchase exception

| Used | V5.6 insert body and calibrated pilot | Bambu catalog candidate | Status |
|---:|---|---|---|
| 4 | M2.5, approx. Ø3.6 × 4 mm long; Ø3.3 mm pilot | AB011, M2.5 × Ø4 × 4 mm, 20/pack | Larger OD; requires new coupon and modeled socket clearance review |
| 12 | M3, Ø4.2 × 5 mm long; Ø4.0 mm pilot | AB012, M3 × Ø5 × 4 mm, 20/pack | Larger OD and shorter length; requires new coupon, socket and screw engagement review |

Source: [Bambu round threaded brass heat-insert nut catalog](https://bambu-lab-global.myshopify.com/products/round-threaded-brass-heat-insert-nut). **Do not select AB011 or AB012 as compatible V5.6 BOM entries.** They are candidates for a future separately validated Maker's Supply hardware variant. Keep the current 3.3/4.0 mm sockets and original tested hardware for this build. Do not force either catalog insert into the current chassis.

For the current design, source the actual matching inserts from a hardware supplier. Suggested quantities include spares:

- M2.5: 4 installed + at least 3 trial pieces. [Partsbuilt 3D PBX-TI-M25-4L35W-4PK](https://partsbuilt.com/m2-5-heat-set-thread-insert-4mm-long-4-pack/) lists Ø3.55 × 4 mm, a close candidate with a different recommended pilot. Buy 2 packs and calibrate anew.
- M3: 12 installed + at least 3 trial pieces. [Spool3D M3-KNURL](https://spool3d.ca/m3-knurled-brass-threaded-insert/) explicitly offers Ø4.2 mm × 5 mm length. Select that variant, quantity 15 or more; verify on a fresh coupon.

The prototype owner's own insert sets passed the individual 3.3 and 4.0 mm pilot coupons. Other suppliers, knurls, materials and printers may alter fit. [Hardware list](HARDWARE.md) and [calibration project](Fastener_Test_Coupon_H2C_SLICED_UNTESTED.3mf).

## 4. Electronics and configuration-specific items

| Qty | Item | Source / selection |
|---:|---|---|
| 1 | Raspberry Pi 5, RAM of choice | [Raspberry Pi product](https://www.raspberrypi.com/products/raspberry-pi-5/) |
| 1 | Official 27 W USB-C power supply | [Raspberry Pi power supply](https://www.raspberrypi.com/products/27w-power-supply/) |
| 1 optional A; required for modeled CAD stack B | Official Active Cooler | [Raspberry Pi Active Cooler](https://www.raspberrypi.com/products/active-cooler/) with its included pins/pads |
| 1 optional | microSD for boot/setup | [Raspberry Pi SD card](https://www.raspberrypi.com/products/sd-cards/) or existing compatible card |
| 1, B only | Official M.2 HAT+ Standard | [Raspberry Pi HAT+](https://www.raspberrypi.com/products/m2-hat-plus/) with original 16 mm GPIO stacking header, PCIe ribbon, SSD retaining screw and short upper screws |
| 1, B only | M-key NVMe SSD, 2230 or 2242 | [Official Raspberry Pi 2230 SSD](https://www.raspberrypi.com/products/ssd/) is a purchasing candidate |
| 4, B only | M2.5 male-to-female spacers with 16 mm body and 6 mm stud | [Adafruit #2337](https://www.adafruit.com/product/2337), two packs of two. Verify ≤5 mm body across corners, female depth and actual stack clearance. |
| 4, B only | Short M2.5 upper HAT screws | Reuse kit screws only if compatible with replacement thread depth. |

The standard HAT kit has separate spacers and screws. The V5.6 arrangement requires compatible replacement M/F standoffs with the dimensions above and no forced connection. I could not verify a corresponding Bambu Maker's Supply Pi 5 / cooler / HAT / SSD / replacement-standoff SKU. Purchase the official Raspberry Pi hardware from an approved reseller or reuse existing compatible equipment. Optional 2 micro-HDMI, up to 4 USB-A and 1 Ethernet cables plus the power cable should have narrow straight plug heads, with bend space and latch reach checked in the actual case.

## 5. Tools, finishing and adhesive

These reusable workshop items are not installed components. Include them in the MakerWorld description's tools list; list as optional purchases if available or substitute equivalent tools already owned.

| Qty | Bambu product / alternative | Use |
|---:|---|---|
| 1 | [USB-C soldering iron kit for heat-set inserts](https://ca.store.bambulab.com/products/usb%E2%80%91c-soldering-iron-kit-for-heat-set-inserts) (manufacturer link; [product details](https://www.innoaddi.com/products/usb-c-soldering-iron-kit-for-heat-set-inserts)) | Temperature-controlled iron, M2.5 and M3 insert tips; check included power adapter, cable and safe rest |
| 1 alternate | [Heat-Stake Nut Tool Tip Set](https://us.store.bambulab.com/products/heat-stake-nut-tool-tip-set-1pcs) ([catalog evidence](https://www.3dpexperts.com/shop/bambu-lab-heat-stake-nut-tool-tip-set-1pcs)) | Use only with a compatible existing iron. The tool-tip set and USB-C kit have different tip systems; verify compatibility before purchasing. |
| 1 | [Maker's Supply Screwdriver Kit](https://www.3dpexperts.com/shop/bambu-lab-maker-s-supply-screwdriver-kit), H2.0 (QA023) | M2.5 direct screw head, HAT upper driver per supplied head |
| 1 | [L Type H2.5 Hex Wrench QA006](https://www.3dpexperts.com/shop/bambu-lab-l-type-hex-wrench) | M3 screws; confirm reach for dome or use a separate long straight H2.5 driver (shaft ≤6.4 mm, reach beyond the 37 mm guide) |
| 1 each | Maker's Supply Flush Cutter / Long Nose Pliers / [Needle File Set](https://www.3dpexperts.com/shop/bambu-lab-4-piece-needle-file-set) ([Bambu workshop catalog names](https://physicswv.com/bambu-catalog)) | Remove supports, trim and clean parts |
| 1 each | Digital calipers, heat-safe stand/mat, safety glasses, slim spacer wrench, scissors | Ordinary workshop tools; matching Bambu SKU not verified. Measure parts, align inserts, trim tape. |
| 1 optional pack | [Bambu NB001 20 × 20 mm foam tape](https://bambu-lab-global.myshopify.com/products/square-double-sided-foam-tape), 10 pads, 1.1 mm thick | Cut small patches for flat decorative panels after checking protrusion. Strong adhesive; keep crown removable and avoid knee recesses or tight fits. |
| As needed | [3M 9415PC thin removable double-sided tape](https://www.3m.com/3M/en_XW/p/d/v000090367/) or equivalent, 0.05 mm candidate | Dry fit thin decorative adhesive/shims. Verify bond on actual printed scrap. No Bambu thin removable SKU verified. |
| 4 optional | Thin self-adhesive non-slip rubber feet | Place under dock away from intake, screw counterbores and cable paths. No exact Bambu SKU verified. |

Bambu NB008 transparent adhesive is 2 mm thick ([catalog](https://bambulab-eu.myshopify.com/en-fi/products/rectangular-transparent-double-sided-adhesive)), so it is unsuitable for tight flush cosmetic interfaces and the removable crown without a new fit check. Do not use Bambu build-plate glue as a structural or permanent assembly adhesive. Follow the heat-set tool and adhesive manufacturer's instructions.

## 6. MakerWorld BOM entry checklist

Use [MakerWorld's Maker's Supply BOM workflow](https://blog.bambulab.com/makers-supply-powering-up-your-3d-projects/) when publishing. [CSV purchasing worksheet](MAKERWORLD_BOM.csv) is for manual SKU lookup; no CSV import is assumed.

- Add AA037, AA159, AA038 to Kits & Parts, each four required pieces (one 20-piece retail pack).
- If showcasing Pi-only mounting as the default, add AA029 four required pieces (one 20-piece pack). Describe the alternative HAT hardware separately.
- Select Bambu PLA Basic colors 10100, 10101, 10301 and 10103 in Filaments & Materials. Record plate weights from section 1; use the displayed unit of the MakerWorld input.
- Add external hardware separately with the exact quantities and dimensions. AB011 and AB012 require a new hardware variant before they can be added to a compatible BOM.
- Attach the [assembly PDF](V5_6_Assembly_Technical_Guide_UNTESTED.pdf), [assembly guide](ASSEMBLY.md), [hardware list](HARDWARE.md), and [optional detail guide](OPTIONAL_ACCESSORIES.md). Include the current project, pictures and four videos.
- Label the release as an untested prototype until physical assembly, cable fit, retention and thermal tests pass.

This worksheet prepares the listing and shopping list. It is not a live MakerWorld upload, checkout or claim of tested Bambu insert compatibility.
