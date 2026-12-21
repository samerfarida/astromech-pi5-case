# V5.5 hardware and assembly guide — untested prototype

![Exploded case and fastening locations](MakerWorld_Post_Assets/V5_5_Exploded_Print_Parts_UNTESTED.png)

[Watch the exploded fastener installation video](MakerWorld_Post_Assets/V5_5_Exploded_Fastener_Assembly_UNTESTED.mp4) for all insert and screw locations, sizes and installation directions. The hardware shapes and motion are illustrative.

## Hardware shopping list

[Standalone shopping checklist with electronics, tools and filament quantities](HARDWARE.md).

Dimensions below are proposed purchase specifications checked against nominal model envelopes. Measure the actual official spacers and insert supplier's pilot specification before purchasing quantities. Screw lengths are measured under the head.

| Qty | Item | Location / purpose |
|---:|---|---|
| 4 | Stock M2.5 × 6 mm lower HAT spacer screws, assumed head ≤5 mm diameter and ≤2.5 mm high | From under chassis through printed Pi mounting bosses and the Pi PCB into the stock HAT spacers. Confirm actual spacer thread and usable depth. |
| 4 | M3 × 10 mm machine screws, head ≤6 mm diameter and ≤3.2 mm high | Dome and orange collar to the four upper chassis inserts. |
| 4 | M3 × 12 mm machine screws, same head envelope | Dock to the four lower chassis inserts, installed from underneath. |
| 4 | M3 × 8 mm machine screws, same head envelope | Removable front vent hatch to reinforced chassis inserts. |
| 12 | M3 brass heat-set inserts, nominal 5 mm long, 4.2 mm OD (kit label), 3.9 mm nominal pilot; test coupon | Four dome, four dock, four hatch. OD/pilot tolerances vary by supplier; test actual hardware in printed material. |
| 1 | Official Raspberry Pi 5 Active Cooler | Its own two spring-loaded push pins and thermal pads secure it to the Pi. Connect the fan lead. |
| 1 | Official Raspberry Pi M.2 HAT+ Standard hardware set | Supplied stacking header, four threaded spacers, four upper HAT screws, PCIe ribbon and M.2 drive screw. Reuse the four stock lower screws if the mounting coupon confirms adequate thread engagement. |
| 1 | 2230 or 2242 NVMe SSD | HAT supported size and supplied drive screw. |
| As needed | Thin removable double-sided adhesive tape and tape shims | Eye, front badge, optional explorer accent parts and crown lip fit. Keep all ventilation and driver openings clear. |
| 4 optional | Thin self-adhesive rubber feet | Under dock, outside the intake opening, for slip resistance. |

Tools: calipers, suitably sized screwdriver or long hex bit (maximum 6.4 mm shaft for upper driver paths, matching selected screw heads), and temperature-controlled heat-set insert tool with compatible tip. Use light hand pressure until the screw seats. Do not use a powered driver or force a screw that bottoms out. The model has no torque or insert pullout test.

## Four-corner mounting correction

![Balanced four-corner fastening pattern](MakerWorld_Post_Assets/V5_5_Symmetric_Screws_Top_UNTESTED.png)

The previous rear pair occupied x=-15 and -29 mm because it avoided the IO corridors. The current inherited layout places the rear axes to x=-40 and +40 mm, y=+34 mm (80 mm spread), with the front at x=-28 and +28 mm, y=-43 mm (56 mm spread). The chassis posts, collar, dome and dock all share these positions. All four openings now have an integral 37 mm continuous guide with 7 mm bore, 11 mm outer diameter and 2 mm radial wall above a 3 mm seating shoulder with a 3.4 mm shank hole. Drop the M3 × 10 screw vertically through each mouth, then use a long driver (≤6.4 mm shaft). The nominal 6 mm screw head has 1 mm diametral clearance. FreeCAD measured 100% of the annulus and shoulder at every guide and zero intersection with swept screw head, shank or driver envelopes. Remove all support material from the guide before assembly. Physical dropping, driver fit and insert retention are outstanding.

![Four closed screw paths](MakerWorld_Post_Assets/V5_5_Four_Screw_Guides_UNTESTED.png)

Port windows trim the chassis post where necessary. The exact rear post geometry has 0.45 mm clearance to the narrow modeled USB-C plug at the right rear, 2.01 mm minimum to the actual Pi vendor solid, and 2.01 mm to the HAT vendor solid. No positive-volume overlap was detected with modeled electronics, cooler, spacers, ribbon or eight plugs. Actual plug boot dimensions and print tolerances still need a test. The new hatch sockets have 8.4 mm outer diameter, 3.9 mm pilot and 6.05 mm effective depth from the front face; all four have complete sampled support rings across the six tested depths.

| Joint | Nominal grip | Screw length | Insert entry |
|---|---:|---:|---:|
| Pi and board into stock spacer | 2.6 mm (1.0 mm seat + nominal 1.6 mm PCB) | 6 mm user measured | 3.4 mm nominal |
| Dome + collar | 6 mm | 10 mm | 4 mm |
| Dock | 7.1 mm recessed | 12 mm | 4.9 mm |
| Hatch | 2.6 mm | 8 mm | 5.4 mm |

The lower and upper chassis insert pilot depths are about 5.9 mm and 7 mm; the hatch pilot is about 6.05 mm. Heat-set inserts should sit flush, with the screw tip permitted to pass through the 5 mm insert into the remaining relief. Select inserts with a through-thread and check depth and seating. On the Pi, measure the actual PCB thickness and threaded spacer depth and test the stock screw through the mounting coupon. If it bottoms out or does not engage adequately, choose a different under-head length based on the measurement, without stressing the board.

## Assembly order

1. Print the mounting coupon first. Deburr holes and verify the stock M2.5 screws, shared spacer thread depth, cooler pin reliefs and mounting fit. Test a heat-set insert in a spare matching printed coupon/material before committing the chassis. Print the case parts only after those checks.
2. Remove supports and dry-fit the plastic parts, power/HDMI openings, microSD and power-button access. Keep the Pi and other electronics outside while installing the twelve inserts flush into the four top, four bottom and four reinforced front sockets. Let the chassis cool and remove debris.
3. With the Pi powered off, fit its official Active Cooler if it is not already installed. Remove the film from its thermal pads, seat the two push pins and connect the lead to FAN in accordance with the [manufacturer's instructions](https://pip-assets.raspberrypi.com/categories/993-raspberry-pi-active-cooler/documents/RP-008188-DS-2-raspberry-pi-active-cooler-product-brief.pdf?disposition=inline). Avoid removing an already correctly installed cooler.
4. Fit the supplied 16 mm GPIO stacking header. Insert the supplied PCIe ribbon into the Pi connector with its contacts toward the USB ports, as described in the [M.2 HAT+ instructions](https://www.raspberrypi.com/documentation/accessories/m2-hat-plus.html). Check the latch and keep the ribbon away from the blower.
5. Lower the Pi into the open chassis from above with USB-C and micro-HDMI facing the rear and USB/Ethernet facing left. Align the four board mounting holes to the four short printed bosses. Hold the four supplied spacers over the board and insert the stock screws from the underside of the chassis through the bosses and PCB into those spacers. Start each screw by hand then evenly seat them. The stock screws clamp through a recessed 1.0 mm printed seat and the PCB into the spacers. This must be done before attaching the dock.
6. Place the HAT on the four stock spacers, align the GPIO pins and use the four short supplied upper screws. Insert the ribbon into the HAT as specified by Raspberry Pi (contacts facing up) and secure the latch. Install the NVMe SSD and the supplied drive screw. Ensure the ribbon follows a strain-free route without touching the fan or heatsink. Check cooler-to-HAT and spacer gaps physically.
7. Attach the dock from underneath using the four M3 × 12 mm screws. Test all eight physical plug heads with the stand attached, SD-card insertion/removal, power-button access and stand stability.
8. Fit the front hatch with four M3 × 8 mm screws. Set the orange collar on the top shoulder and lower the dome onto it. Install the four M3 × 10 mm screws through the visible driver openings and tighten evenly. The collar is clamped by these screws.
9. Fit the ventilated crown using thin removable tape shims on its lip if needed. Confirm that it is secure enough for handling, accessible for service, and does not rattle. Attach the eye and rectangular badge with thin adhesive strips to the intended flat face. The optional cosmetic modules are described below.
10. Power up only after confirming the board is fully seated, no metal part can contact exposed circuitry, and the fan lead and ribbon are locked. Confirm fan response, USB/HDMI/Ethernet operation, SSD detection, then compare enclosed and open-bench sustained thermal tests before full use.

For future service, remove the crown/dome and collar, then unlock the ribbon and HAT screws. Remove the dock to reach the four Pi mounting screws.

## Inherited angled linkage dock and removable details

![Angled static leg assemblies](MakerWorld_Post_Assets/V5_5_Angled_Linkage_Assembly_UNTESTED.png)

In V5.3 the block-shaped uprights were replaced by solid swept lower and upper links with circular knee and shoulder housings. These are fixed, integral printed shapes; install no moving-hinge hardware. The four dock screws and base footprint remain in their existing positions. Print the stand lying flat on the bed; normal automatic supports are enabled for the projecting cylindrical housings and overhangs. Remove supports before installing electronics and inspect the link roots.

Optional parts: print one long and one short antenna, two side utility panels, one upper face maintenance accent, two knee pivot inserts and two dock toe treads. Attach the antennas to the solid crown perimeter and panels to the dome flats with thin removable adhesive. The 5.7 mm diameter knee inserts seat in the new 6.3 mm diameter shallow recesses on the outward knee faces. Modeled nominal back-face gap is 0.05 mm; use a thin compatible adhesive film and check the actual fit. The treads seat on the top of the dock pods at x=±62 mm, y=-12 mm, outside the intake path. The inserts are decorative and never carry the enclosure load.

All nine optional parts and the eight printed enclosure parts have no tested positive-volume interference, including port access envelopes. The optional accessory plate is black and orange with no generated support, approximately 22 minutes and 4.62 g.

## Static support and cable clearance

[V5.3 baseline cable study](https://github.com/samerfarida/astromech-pi5-case/tree/1f33299b337f0ac9ce727f7c3e3272ec9df5ea87)

The change retains the V5.2 145 × 91 mm conservative rectangular support polygon and measured ground contact area of 10,927.998 mm². The central dock intake is unchanged at 2,116 mm². The updated stand is one solid; the chassis seats on the existing four pads with no positive-volume overlap.

Text-to-CAD computed geometric centroids from the solid printed case and optional parts and evaluated 32 assumed mass/distribution scenarios. Printed mass was varied between 150 and 230 g, electronics mass between 50 and 140 g, and the electronics center of mass between the modeled x ±40 mm, y ±25 mm and z 15–42 mm bounds. Every projected center of mass lies within the rectangular support polygon with minimum modeled edge margin 32.45 mm. The worst ideal tipping angle is 32.81° and minimum ideal horizontal force at 45 mm above the desk is approximately 1.61 N. This is a rigid, level, no-slip idealization with assumed masses and no cable preload, no strength or physical tipping test. Real cords, actual print mass, rubber feet, friction, material and cable load can change the outcome. The base is not qualified to withstand a specified load.

FreeCAD compared all eight assumed connector heads to the final stand using exact solid distance:

| Cable | V5.2 (mm) | V5.5 (mm) |
|---|---:|---:|
| USB-C power | 12.45 | 12.45 |
| micro-HDMI 0 | 17.92 | 17.92 |
| micro-HDMI 1 | 19.33 | 19.33 |
| Ethernet | 14.33 | 14.33 |
| USB A stack A lower | 19.30 | 19.30 |
| USB A stack A upper | 20.48 | 20.43 |
| USB A stack B lower | 2.37 | 6.81 |
| USB A stack B upper | 2.48 | 2.51 |

There were no modeled cable-to-dock overlaps. The minimum clearance between the four revised cosmetic knee/tread pieces and any model cable head is conservatively at least 12.75 mm, and raised leg hardware separation at least 9.45 mm. These are checks against previously modeled plug heads and vendor hardware, not actual cable seating or pull resistance. Leave cable slack, use an even non-slip surface, and test stand strength and tipping with the actual hardware/cables before service.

The four closed front wing openings and five primary vent sections are unchanged from [V5.2](https://github.com/samerfarida/astromech-pi5-case/tree/b65ad71df663db911f003906b132b9944f35442c). The new dock does not reduce the measured underbody intake cross-section.

## Validation and source files

- `fastener_geometry_report.json`: all tested nominal fastener shafts/heads and driver paths had zero modeled overlap. Twelve insert support locations have complete sampled support rings. The rings are geometric checks; heat-set pullout strength and thermal behavior require physical tests.
- The historical V5.3 fastener audit: rear post exact shape checks and noninterference bounds for the new front insert sockets.
- `geometry_checks.json`: eight valid single-solid printed assembly parts, zero mutual positive-volume intersections, zero modeled port access interference.
- The changed chassis, stand and mounting coupon were checked (watertight single solids, no errors, 15, 8 and 4 warnings respectively). The dome and accessory meshes retain earlier checks using Text-to-CAD PLA FDM geometry rules; unchanged parts retain prior V5.2 results. Dome and chassis retain supports; the new angled stand has automatic normal supports for the knee and shoulder overhangs. The current two core plates resliced with no Bambu geometry warnings (approximately 8 h 21 min, 218.39 g). H2C CLI still reports stock T-command analyzer notices (T1001, T65535, T65279), firmware execution remains unverified. Physical test fitting, assembly retention and thermal performance are outstanding.
- Source `astromech_v5_5.py`, accessory source `astromech_accessories.py`, and the [hardware clearance report](leg_fit_report.json). See `leg_fit_report.json` and `stability_report.json` for the new dock clearance and static support checks. The detailed local cooler reference remains private because redistribution terms are unclear.
- [V5 thermal baseline and earlier clearance results](https://github.com/samerfarida/astromech-pi5-case/tree/79d2e89365af28192cf619b007a9d0cfd5c1e4d5). The V5.2 CAD remeasurement preserves the selected V5 sections (1,435 mm² floor, 576 and 638 mm² left/right bands, 924.5 mm² front hatch and 739.635 mm² crown). The antenna shoes are outside the crown slots. Actual airflow and thermal behavior remain unmeasured.

## V5.5 screw guide verification

The four guide tubes are included in the new dome STEP and STL. The electronics cutaway preview and earlier exact stand/cable report are carried forward with V5.3 labels. V5.5 changes fastener recesses and pilots; the modeled exterior, board placement and port access are retained. The previous public cable cutaway is explicitly labeled V5.3. The upper guide changes have zero modeled assembly overlap. All four 37 mm guides and shoulders have complete modeled material rings, and the nominal screw and driver paths have zero overlap. Actual insertion and support removal require a print test.

## V5.5 existing-hardware fit

The photographs show the M3×8, M3×10 and M3×12 cap screws and Ø4.2 × 5 mm M3 heat-set inserts used in this revision. The stand counterbore is 4.9 mm deep, giving a 7.1 mm grip and 4.9 mm nominal insert entry with the M3×12 screws. The recessed Pi screw path has Ø6 mm access and a 1 mm printed seat; the stock screw under-head length was user-measured as 6 mm; head diameter and usable spacer depth remain to be checked. The 3.9 mm pilot is a fit assumption; the coupon includes raised 4.0, 3.9 and 3.8 mm labels from left to right. Refer to the [hardware list](HARDWARE.md) and print the coupon first.

The exact solid comparison found zero added stand material and zero added chassis material outside the existing fastener recesses. See [clearance containment audit](change_containment_report.json). [Stock screw section](MakerWorld_Post_Assets/V5_5_Stock_Screw_Cutaway_UNTESTED.png) and [stand screw section](MakerWorld_Post_Assets/V5_5_Stand_Screw_Cutaway_UNTESTED.png) illustrate the nominal fastener paths.

**First print option:** [coupon-only sliced H2C project](Fastener_Test_Coupon_H2C_SLICED_UNTESTED.3mf) (approximately 29 minutes and 8.71 g of light PLA). The core project also includes the same coupon.
