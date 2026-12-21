# V5.1 hardware and assembly guide — untested prototype

![Exploded case and fastening locations](MakerWorld_Post_Assets/V5_1_Assembly_Hardware_UNTESTED.png)

## Hardware shopping list

Dimensions below are proposed purchase specifications checked against nominal model envelopes. Measure the actual official spacers and insert supplier's pilot specification before purchasing quantities. Screw lengths are measured under the head.

| Qty | Item | Location / purpose |
|---:|---|---|
| 4 | M2.5 × 16 mm low-profile machine screws, head ≤5 mm diameter and ≤1.7 mm high | From under chassis through printed Pi mounting bosses and the Pi PCB into the stock HAT spacers. Confirm actual spacer thread and usable depth. |
| 4 | M3 × 10 mm machine screws, head ≤6 mm diameter and ≤2.5 mm high | Dome and orange collar to the four upper chassis inserts. |
| 4 | M3 × 14 mm machine screws, same head envelope | Dock to the four lower chassis inserts, installed from underneath. |
| 4 | M3 × 8 mm machine screws, same head envelope | Removable front vent hatch to reinforced chassis inserts. |
| 12 | M3 brass heat-set inserts, nominal 5 mm long, manufacturer requires a 4.2 mm pilot | Four dome, four dock, four hatch. OD/pilot tolerances vary by supplier; test actual hardware in printed material. |
| 1 | Official Raspberry Pi 5 Active Cooler | Its own two spring-loaded push pins and thermal pads secure it to the Pi. Connect the fan lead. |
| 1 | Official Raspberry Pi M.2 HAT+ Standard hardware set | Supplied stacking header, four threaded spacers, four upper HAT screws, PCIe ribbon and M.2 drive screw. Replace only the short lower spacer screws with the longer candidate screws above. |
| 1 | 2230 or 2242 NVMe SSD | HAT supported size and supplied drive screw. |
| As needed | Thin removable double-sided adhesive tape and tape shims | Eye, front badge, optional explorer accent parts and crown lip fit. Keep all ventilation and driver openings clear. |
| 4 optional | Thin self-adhesive rubber feet | Under dock, outside the intake opening, for slip resistance. |

Tools: calipers, suitably sized screwdriver or long hex bit (maximum 6.4 mm shaft for upper driver paths, matching selected screw heads), and temperature-controlled heat-set insert tool with compatible tip. Use light hand pressure until the screw seats. Do not use a powered driver or force a screw that bottoms out. The model has no torque or insert pullout test.

## Four-corner mounting correction

![Balanced four-corner fastening pattern](MakerWorld_Post_Assets/V5_1_Symmetric_Screws_Top_UNTESTED.png)

The previous rear pair occupied x=-15 and -29 mm because it avoided the IO corridors. V5.1 relocates the rear axes to x=-40 and +40 mm, y=+34 mm (80 mm spread), with the front at x=-28 and +28 mm, y=-43 mm (56 mm spread). The chassis posts, collar, dome and dock all share these positions. The rear dome driver openings have integral raised access sleeves with 2 mm radial wall around the 7 mm opening. Port windows trim the chassis post where necessary. The exact rear post geometry has 0.45 mm clearance to the narrow modeled USB-C plug at the right rear, 2.01 mm minimum to the actual Pi vendor solid, and 2.01 mm to the HAT vendor solid. No positive-volume overlap was detected with modeled electronics, cooler, spacers, ribbon or eight plugs. Actual plug boot dimensions and print tolerances still need a test. The new hatch sockets have 8.4 mm outer diameter, 4.2 mm pilot and 6.05 mm effective depth from the front face; all four have complete sampled support rings across the six tested depths.

| Joint | Nominal grip | Screw length | Insert entry |
|---|---:|---:|---:|
| Pi and board into stock spacer | 13.5 mm (nominal 1.6 mm PCB) | 16 mm | 2.5 mm |
| Dome + collar | 6 mm | 10 mm | 4 mm |
| Dock | 9.1 mm recessed | 14 mm | 4.9 mm |
| Hatch | 2.6 mm | 8 mm | 5.4 mm |

The lower and upper chassis insert pilot depths are about 5.9 mm and 7 mm; the hatch pilot is about 6.05 mm. Heat-set inserts should sit flush, with the screw tip permitted to pass through the 5 mm insert into the remaining relief. Select inserts with a through-thread and check depth and seating. On the Pi, measure the actual PCB thickness and threaded spacer depth and test the long screw through the mounting coupon. If it bottoms out or does not engage adequately, choose a different under-head length based on the measurement, without stressing the board.

## Assembly order

1. Print the mounting coupon first. Deburr holes and verify the long M2.5 candidate screws, shared spacer thread depth, cooler pin reliefs and mounting fit. Test a heat-set insert in a spare matching printed coupon/material before committing the chassis. Print the case parts only after those checks.
2. Remove supports and dry-fit the plastic parts, power/HDMI openings, microSD and power-button access. Keep the Pi and other electronics outside while installing the twelve inserts flush into the four top, four bottom and four reinforced front sockets. Let the chassis cool and remove debris.
3. With the Pi powered off, fit its official Active Cooler if it is not already installed. Remove the film from its thermal pads, seat the two push pins and connect the lead to FAN in accordance with the [manufacturer's instructions](https://pip-assets.raspberrypi.com/categories/993-raspberry-pi-active-cooler/documents/RP-008188-DS-2-raspberry-pi-active-cooler-product-brief.pdf?disposition=inline). Avoid removing an already correctly installed cooler.
4. Fit the supplied 16 mm GPIO stacking header. Insert the supplied PCIe ribbon into the Pi connector with its contacts toward the USB ports, as described in the [M.2 HAT+ instructions](https://www.raspberrypi.com/documentation/accessories/m2-hat-plus.html). Check the latch and keep the ribbon away from the blower.
5. Lower the Pi into the open chassis from above with USB-C and micro-HDMI facing the rear and USB/Ethernet facing left. Align the four board mounting holes to the four short printed bosses. Hold the four supplied spacers over the board and insert the candidate screws from the underside of the chassis through the bosses and PCB into those spacers. Start each screw by hand then evenly seat them. The long screws clamp the chassis, Pi and spacers together. This must be done before attaching the dock.
6. Place the HAT on the four stock spacers, align the GPIO pins and use the four short supplied upper screws. Insert the ribbon into the HAT as specified by Raspberry Pi (contacts facing up) and secure the latch. Install the NVMe SSD and the supplied drive screw. Ensure the ribbon follows a strain-free route without touching the fan or heatsink. Check cooler-to-HAT and spacer gaps physically.
7. Attach the dock from underneath using the four M3 × 14 mm screws. Test all eight physical plug heads with the stand attached, SD-card insertion/removal, power-button access and stand stability.
8. Fit the front hatch with four M3 × 8 mm screws. Set the orange collar on the top shoulder and lower the dome onto it. Install the four M3 × 10 mm screws through the visible driver openings and tighten evenly. The collar is clamped by these screws.
9. Fit the ventilated crown using thin removable tape shims on its lip if needed. Confirm that it is secure enough for handling, accessible for service, and does not rattle. Attach the eye and rectangular badge with thin adhesive strips to the intended flat face. The optional cosmetic modules are described below.
10. Power up only after confirming the board is fully seated, no metal part can contact exposed circuitry, and the fan lead and ribbon are locked. Confirm fan response, USB/HDMI/Ethernet operation, SSD detection, then compare enclosed and open-bench sustained thermal tests before full use.

For future service, remove the crown/dome and collar, then unlock the ribbon and HAT screws. Remove the dock to reach the four Pi mounting screws.

## Optional explorer accessories

![Optional explorer-inspired cosmetic details](MakerWorld_Post_Assets/V5_1_Explorer_Accessories_UNTESTED.png)

Print one long and one short antenna, two utility panels, and one front maintenance accent from `optional_accessory_STLs/`. Mount antenna shoes at the opposite left and right solid crown rim (x=±30 mm) with removable adhesive. Mount the orange utility panels on the dome's side flats and the small dark stripe above the existing eye and badge. Antenna modules are cosmetic, low-profile and separately replaceable; keep the original vent perforations open. The accessory model reports zero positive-volume intersections between the five modules and the eight core case parts. Accessory STLs passed the Text-to-CAD general PLA FDM checks; adhesive retention, crown fit, and impact strength remain physically untested. These are optional separately printable add-ons to the core H2C project. The five pieces have also been arranged and sliced together in `Optional_Explorer_H2C_SLICED_UNTESTED.3mf` using the inherited black and orange PLA assignments with no generated supports, approximately 20 min and 4.01 g. The archive contains one valid plate G-code file; no print was sent.

## Validation and source files

- `fastener_geometry_report.json`: all tested nominal fastener shafts/heads and driver paths had zero modeled overlap. Twelve insert support locations have complete sampled support rings. The rings are geometric checks; heat-set pullout strength and thermal behavior require physical tests.
- `reinforcement_clearance_bounds.json`: rear post exact shape checks and noninterference bounds for the new front insert sockets.
- `geometry_checks.json`: eight valid single-solid printed assembly parts, zero mutual positive-volume intersections, zero modeled port access interference.
- Four changed core STLs were rechecked in Text-to-CAD for PLA FDM; unchanged parts retain prior V5 results. Dome and chassis require supports. The current two core plates resliced with no Bambu geometry warnings (approximately 8 h 6 min, 213.49 g). H2C CLI still reports stock T-command analyzer notices (T1001, T65535, T65279), firmware execution remains unverified. Physical test fitting, assembly retention and thermal performance are outstanding.
- Source `astromech_v5_1.py`, accessory source `astromech_accessories.py`, and independent public FreeCAD study `Actual_Pi5_HAT_HardwareReview_V5_1_UNTESTED.FCStd`. The detailed local cooler reference remains private because redistribution terms are unclear.
- [V5 thermal baseline and earlier clearance results](https://github.com/samerfarida/astromech-pi5-case/tree/79d2e89365af28192cf619b007a9d0cfd5c1e4d5). The V5.1 CAD remeasurement preserves the selected V5 sections (1,435 mm² floor, 576 and 638 mm² left/right bands, 924.5 mm² front hatch and 739.635 mm² crown). The antenna shoes are outside the crown slots. Actual airflow and thermal behavior remain unmeasured.
