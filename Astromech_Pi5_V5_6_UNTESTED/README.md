# Astromech Pi 5 V5.6

**Build status.** The M2.5 and M3 insert coupons passed physical fit checks (3.3 mm and 4.0 mm pilots). The first enclosure print run is underway, with the black and orange jobs accepted by the A2L and H2C. Assembly, screw retention, cable fit and powered thermal validation are still pending.

Original upright explorer-droid-inspired enclosure with independently mounted Pi 5, rear power and HDMI, left USB/Ethernet, right microSD/button access, removable vent hatch, and color-separated printed parts. The board still seats at z = 14 mm and uses the same 58 × 49 mm mounting pattern. Four new blind M2.5 insert pockets provide top-entry board fastening without the M.2 HAT. The exterior, dock, hatch, collar, dome, guide tubes, antennas and mechanical details carry forward.

![V5.6 enclosure](MakerWorld_Post_Assets/V5_6_Single_Color_Assembly_Front.png)

- **[Download the 23-page illustrated assembly and validation manual (PDF)](V5_6_Assembly_Technical_Guide.pdf)**
- [Illustrated adhesive placement for all nine optional accessories](OPTIONAL_ACCESSORIES.md)
- **[US Bambu Maker’s Supply purchasing BOM](MAKERWORLD_BOM.md)** and [CSV worksheet](MAKERWORLD_BOM.csv) — exact screw and filament IDs, tools, unresolved requirements and insert compatibility exceptions.
- [Hardware shopping list](HARDWARE.md) and [assembly instructions for both mounting options](ASSEMBLY.md)
- [Coupon-only H2C sliced project](Fastener_Test_Coupon_H2C_SLICED_UNTESTED.3mf) and [coupon STEP](Mounting_coupon_V5_6_UNTESTED.step)
- [Parametric Text-to-CAD core source](astromech_v5_6.py) and [accessories](astromech_accessories.py)
- [Core assembly STEP](Astromech_Assembly_V5_6_UNTESTED.step), [decorated assembly STEP](Optional_Explorer_Assembly_V5_6_UNTESTED.step), [STLs](study_STLs/), [optional accessory STLs](optional_accessory_STLs/)
- **[Complete four-color H2C project, all 17 parts and no coupon](Astromech_Pi5_V5_6_H2C_4_Color.3mf)**
- [Two-plate H2C sliced project](Astromech_Pi5_V5_6_H2C_SLICED_UNTESTED.3mf) and [optional detail plate](Optional_Explorer_H2C_SLICED_UNTESTED.3mf)
- [Exact Pi mount audit](pi_mount_clearance_report.json), [HAT and ribbon sensitivity report](hat_stack_sensitivity_report.json), [core part checks](geometry_checks.json), [FDM reports](DFM/), [static stability](stability_report.json), [accessory fit](accessory_fit_report.json)
- [Current previews, assembly animations and CAD credits](MakerWorld_Post_Assets/)

## Complete four-color print layout

![Four current print plates](MakerWorld_Post_Assets/V5_6_Single_Color_Print_Plates.png)

The complete H2C project includes all 17 objects arranged on four single-color plates. White dome (2 h 53 min), black stand/hatch/crown (1 h 46 min), orange collar and accents (23 min 37 s), gray lower enclosure, antennas and face stripe (3 h 9 min). Slicing passed for all four plates without geometry warnings and with zero mid-print filament changes. Estimated total 8 h 11 min and approximately 212 g PLA, including supports. The coupon is excluded. Check your own printer and filament assignments when opening the file.

[Left I/O assembly view](MakerWorld_Post_Assets/V5_6_Single_Color_Assembly_Left_IO.png) · [Rear I/O assembly view](MakerWorld_Post_Assets/V5_6_Single_Color_Assembly_Rear_IO.png). These are CAD previews. The assembly manual (revision 1.4) and all four animation guides use the current print colors. Each video ends with the four-plate print layout; the physical assembly procedure is unchanged.

## Assembly videos

| Video | Content |
|---|---|
| [Exploded enclosure 360° (18 s)](MakerWorld_Post_Assets/V5_6_Exploded_Assembly_360.mp4) | All 17 printable parts, including optional adhesive details |
| [Pi-only installation (26 s)](MakerWorld_Post_Assets/V5_6_Exploded_Pi_Only_Assembly.mp4) | Four M2.5 inserts and four M2.5 × 6 mm screws with optional Active Cooler |
| [M.2 HAT+ installation (36.5 s)](MakerWorld_Post_Assets/V5_6_Exploded_HAT_Assembly.mp4) | Four M2.5 inserts, replacement 16 mm male-to-female spacers, actual Pi and HAT CAD, illustrative SSD/ribbon |
| [Complete fastener guide (45.5 s)](MakerWorld_Post_Assets/V5_6_Exploded_Fastener_Assembly.mp4) | All 16 brass inserts, both board mounting options and all twelve M3 external fasteners |

The animations are staged visualizations using the V5.6 CAD geometry and simplified fastener envelopes. Follow the written assembly guide and calibrate the coupon before installing electronics. The gallery also includes [all sixteen insert locations](MakerWorld_Post_Assets/V5_6_All_16_Insert_Locations.png), [screw locations](MakerWorld_Post_Assets/V5_6_Screw_Locations.png), and [the current eight-cable view](MakerWorld_Post_Assets/V5_6_All_8_Cable_Heads_Cutaway.png).

## V5.6 mounting parameters and exact model checks

**Coupon calibration:** The user reported successful physical insert fit at Ø3.3 mm M2.5 and Ø4.0 mm M3. The selected M2.5 diameter already matches all four production posts. The [fresh Text-to-CAD audit](calibrated_pi_posts.json) verified all four blind sockets, supporting walls, screw-tip clearance and detailed cooler separation. The exported chassis and assemblies are byte-identical to the previous revision; earlier Pi/HAT/ribbon clearance studies still apply. Full assembly, retention and thermal testing remain pending.

| Parameter | Default / assumption |
|---|---|
| PCB underside / mount pattern | 14.0 mm / 58 × 49 mm |
| Brass insert candidate | M2.5 × 4 mm long, assumed Ø3.6 mm OD |
| M2.5 pilot | Ø3.3 mm (user coupon fit), all four posts; calibration coupon 3.2/3.3/3.4 mm |
| Screw tip recess | 5.6 mm depth, Ø2.8 mm below insert |
| M3 pilot and insert | Ø4.0 mm pilot (user coupon fit), Ø4.2 × 5 mm kit insert; coupon 3.8/3.9/4.0 mm |
| Direct mounting screw | M2.5 × 6 mm, modeled head max Ø4.5 × 2.5 mm |
| HAT standoff | M2.5 male-to-female, 16 mm body, 6 mm male stud, max Ø5 mm across corners |

The original V5.6 M2.5 mounting audit measured 1327.60 mm³ of added material and 5.94 mm³ of removed material confined to the four board posts. The subsequent M3 calibration enlarges the twelve enclosure pilots from Ø3.9 to Ø4.0 mm, removing 46.980 mm³ in twelve independent regions and adding no material. [M3 geometry check](m3_pilot_check.json). Both chassis and coupon are valid single solids. Each new socket has a complete sampled 1.8–2.2 mm-radius support annulus for the specified insert envelope, zero pilot obstruction and 0.876 mm modeled screw-tip clearance using actual vendor CAD PCB thickness (1.276 mm); nominal 1.6 mm PCB gives 1.2 mm tip clearance. The coupon's functional pilot/relief geometry uses the same post helper. One post has 0.141 mm³ local difference above the floor compared with the full surrounding chassis due to neighboring geometry; coupon electronics fit is a physical test.

| Exact finite-solid study | Minimum distance (mm) | Positive-volume overlap |
|---|---:|---:|
| Added chassis material to actual Pi vendor CAD | 1.000 | 0 |
| New post to detailed aligned cooler reference | 1.513 | 0 |
| Brass insert to cooler | 2.614 | 0 |
| Direct M2.5 screw head to cooler | 2.164 | 0 |
| Top driver envelope to cooler | 0.664 | 0 |
| Replacement Ø5 mm standoff / vertical insertion to cooler | 0.414 | 0 |
| HAT at nominal 1.6 mm board thickness +16 mm spacer to cooler | 0.456 | 0 |
| HAT at vendor CAD thickness 1.276 mm +16 mm spacer to cooler (refined solid-pair check) | 0.132 | 0 |
| HAT at vendor PCB datum + 16 mm spacer + 0.5 mm shim (sensitivity only) | 0.632 | 0 |
| Refined trial ribbon at vendor PCB datum to detailed cooler | 4.337 | 0 |
| Trial 2242 SSD exposed allowance at vendor PCB datum to chassis | 22.567 | 0 |
| HAT at both checked heights to chassis | 2.014 | 0 |

The first compound-distance audit returned zero distance at the vendor-board datum; the subsequent per-solid-pair exact distance audit returned 0.132 mm with zero overlap. Nominal 1.6 mm PCB yields 0.456 mm. A hypothetical 0.5 mm insulating shim under the HAT yields 0.632 mm, but its GPIO/header engagement and upper screw depth are unverified, so it is a sensitivity study rather than an approved hardware change. The adjusted 3.5 mm radius, 9 × 0.3 mm trial ribbon clears the HAT by 0.1 mm and the detailed reference cooler by at least 4.337 mm across the three tested heights. Real ribbon mating, bend, contacts and SSD components remain physically untested. Actual board thickness, cooler seating, stacking-header engagement and spacer dimensions determine the physical gap. The 16 mm header dimension is not the full stack height. Confirm HAT compatibility with the coupon and complete actual assembly before use.

The cooler model is the aligned third-party Ruiz Brothers / Adafruit reference, with prior 0.162 mm alignment residual per pin and dimensional differences against the official drawing. The bare-board case mount, replacement standoff and height sensitivity are modeled studies; physical fit, retention, ribbon strain, cable insertion, stability and thermals remain outstanding.

## Slicing and manufacturing

Text-to-CAD 0.11.30 general PLA FDM checks on the modified chassis and coupon passed with 13 and 5 warnings, respectively. Chassis warnings include bridge/overhang features; coupon warnings include small label gaps, with no support volume predicted. Twelve M3 enclosure fastener paths (all four dome guides, stand and hatch) carried forward from the [V5.5 exact report](https://github.com/samerfarida/astromech-pi5-case/blob/75c9e415e5949ef0ab43b223fb82df869fdf6bbc/Astromech_Pi5_V5_5_UNTESTED/fastener_geometry_report.json). The stand, cable plug models and port openings remain geometrically unchanged; the earlier [leg/cable audit](leg_fit_report.json) remains applicable to those unchanged parts.

Bambu Studio H2C 0.4 mm, 0.20 mm layers, preserved prior settings/colors, supports on chassis, dome and stand. Both core plates sliced successfully with empty geometry warning messages (approximately 8 h 26 min, 221.45 g). The standalone coupon sliced successfully (34 min 22 s, 11.56 g). Optional details carry forward byte-identically and retain their previous 22 min, 4.62 g slice. CLI retains prior H2C T-command analyzer notices T1001/T65535/T65279; firmware behavior remains unverified. The initial sliced files and coupon G-code were saved. First-build print jobs have since been launched.

## Reproduce and sources

This revision is regenerated with installed Text-to-CAD using `cad run astromech_v5_6.py` and `cad run astromech_accessories.py`. The Bambu preparation script now uses the V5.6 prep project as its own template. Finished projects open directly in Bambu Studio. The local B-rep audit script resolves the previous baseline STEP from local Git history when the older project folder has been removed, and uses the official vendor STEP and separately retained detailed cooler reference. No external CAD downloads were needed for V5.6. [Media regeneration scripts](media_tools/) produce the rendered previews and MP4s with the local hardware references and installed rendering tools.

- [Official Pi 5 product documentation and mechanical CAD](https://pip.raspberrypi.com/categories/892-raspberry-pi-5)
- [Official M.2 HAT+ Standard CAD (SC1166) and documents](https://pip.raspberrypi.com/categories/1000-raspberry-pi-m-2-m-key-hat)
- [Official HAT installation instructions](https://www.raspberrypi.com/documentation/accessories/m2-hat-plus.html)
- [Official Active Cooler drawing](https://datasheets.raspberrypi.com/cooling/raspberry-pi-active-cooler-mechanical-drawing.pdf)
- [Ruiz Brothers / Adafruit Pi 5 case source](https://learn.adafruit.com/pi-5-case/cad-files)

Prior revisions and their historical media remain accessible through [Git history](https://github.com/samerfarida/astromech-pi5-case/commits/main/). All media linked above illustrate the current V5.6 mounting geometry.
