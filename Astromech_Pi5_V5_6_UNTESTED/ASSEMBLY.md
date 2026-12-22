# V5.6 assembly guide

**Build status.** The M2.5 and M3 insert coupons passed physical fit checks (3.3 mm and 4.0 mm pilots). The first enclosure print run is underway, with the black and orange jobs accepted by the A2L and H2C. Assembly, screw retention, cable fit and powered thermal validation are still pending.

V5.6 mounts the Pi independently of a HAT+. The dome, collar, hatch, dock, IO layout and optional cosmetic parts retain the V5.5 geometry. See the [hardware list](HARDWARE.md) for the two mounting options.

**Printable manual:** [Download the 23-page illustrated assembly and validation manual (PDF)](V5_6_Assembly_Technical_Guide.pdf). See [Illustrated adhesive placement for all nine optional accessories](OPTIONAL_ACCESSORIES.md) for exact bonding surfaces, including the eye and badge.

**Watch before assembly:** [complete fastener guide](MakerWorld_Post_Assets/V5_6_Exploded_Fastener_Assembly.mp4), [Pi-only video](MakerWorld_Post_Assets/V5_6_Exploded_Pi_Only_Assembly.mp4), [M.2 HAT+ video](MakerWorld_Post_Assets/V5_6_Exploded_HAT_Assembly.mp4) and [360° printed-part overview](MakerWorld_Post_Assets/V5_6_Exploded_Assembly_360.mp4).

## Preparation

Check the [MakerWorld purchase BOM](MAKERWORLD_BOM.md) for Bambu product codes and exact quantities. Use V5.6-calibrated insert dimensions; the larger catalog AB011 and AB012 inserts require an alternate chassis and fit check. Use the current white, black, orange and gray single-color project.


The latest production chassis has twelve Ø4.0 mm M3 heat-set insert pilots. The user confirmed this size fits the M3 insert on the coupon. All four Pi posts use Ø3.3 mm M2.5 pilots, confirmed by the user on the [compact three-post coupon](M2_5_Quick_Coupon_V5_6_H2C_SLICED.3mf). Verify retention and screw engagement after cooling.

1. Print the [dual-insert calibration coupon](Fastener_Test_Coupon_H2C_SLICED_UNTESTED.3mf) in the intended material and settings. Try all labeled pilots with sacrificial M2.5 and M3 inserts. Choose snug fit without cracking or distorting the posts. Verify four board holes, two cooler pin reliefs, screw depth, and standoff fit using actual hardware. Modify the parameters if the coupon calls for a different pilot.
2. Remove all supports from chassis, dome, stand and screw guides. Dry-fit the stand, dome and other plastic parts.
3. With electronics outside the case, heat-set four M2.5 inserts flush into the tall Pi posts and twelve M3 inserts flush into the chassis sockets (four top, four underside and four front). Cool fully and remove debris. Verify the blind M2.5 sockets provide tip clearance.

![Dual thread calibration coupon](MakerWorld_Post_Assets/V5_6_M2_5_M3_Coupon_UNTESTED.png)

![All sixteen insert locations](MakerWorld_Post_Assets/V5_6_All_16_Insert_Locations.png)

## Option A — Pi-only or Pi + Active Cooler

![V5.6 complete bare Pi assembly](MakerWorld_Post_Assets/V5_6_Pi_Only_Complete_Exploded.png)

[Close-up of the four screw positions](MakerWorld_Post_Assets/V5_6_Bare_Pi_Mount_Exploded.png).

1. Fit the official Active Cooler if desired, according to Raspberry Pi's instructions, including removal of thermal pad films and connecting the fan lead. Its own two pins locate the cooler; the notches under two board posts preserve pin clearance.
2. Lower the board into the open chassis. USB-C and micro-HDMI face the rear, USB/Ethernet left, microSD and power button right.
3. Fit four M2.5 × 6 mm screws from above through the Pi holes into the brass inserts. Confirm measured engagement, no bottoming, no PCB distortion, and clearance to all components. Hand tighten evenly.

![Seated bare Pi study](MakerWorld_Post_Assets/V5_6_Bare_Pi_Mount_Seated_UNTESTED.png)

## Option B — Pi + Active Cooler + M.2 HAT+ Standard

![V5.6 complete HAT assembly](MakerWorld_Post_Assets/V5_6_HAT_Complete_Exploded.png)

[Close-up of the four replacement standoffs](MakerWorld_Post_Assets/V5_6_HAT_Mount_Exploded.png).

1. With the Pi powered off, fit the cooler and connect its fan. Fit the supplied GPIO stacking header and ribbon to the Pi as directed in [Raspberry Pi's HAT+ instructions](https://www.raspberrypi.com/documentation/accessories/m2-hat-plus.html).
2. Lower the Pi onto the four insert posts. Fit four M2.5 male-to-female standoffs from above; nominal 16 mm body, 6 mm male stud, maximum Ø5 mm body envelope. The studs clamp the Pi PCB into the inserts. Verify actual thread, length, clearance, usable female thread depth and tip clearance. The stock kit's female-threaded spacers require compatible replacement hardware for this mounting scheme.
3. Place the official HAT+ Standard onto the four standoffs and GPIO header. Secure with compatible short upper screws. Check header seating and cooler separation physically: the modeled cooler and HAT have very tight vertical clearance. Do not force parts together or alter header engagement to gain clearance.
4. Connect the PCIe ribbon in the correct orientation, lock the connector, and confirm a strain-free bend clear of blower and fins. Install the 2230/2242 SSD and supplied drive attachment screw.

## Assemble the remaining enclosure

1. Attach the stand from underneath with four M3 × 12 mm screws into the lower chassis inserts. Check all intended cable plug heads and clearance to the stand, SD card and button.
2. Attach the front hatch using four M3 × 8 mm screws. Seat the orange collar and dome. Drop four M3 × 10 mm screws through the four 37 mm dome guides and use a compatible long driver (shaft ≤Ø6.4 mm). These clamp the dome and collar to the four top chassis inserts.
3. Fit the crown with removable tape shims if needed. Use thin removable adhesive for eye, badge, optional antennas, side panels, upper face accent, knee inserts and treads. The integrated leg linkages are fixed printed structures. Keep vents, access holes and driver guides clear.
4. Confirm Pi and HAT (if used) are secure, no metal contacts exposed circuitry, all connectors are fully seated, and the enclosure stands steadily on a level non-slip surface.
5. Test actual cable access, SSD detection, fan response, and sustained Pi/SSD temperatures before ordinary use. Compare open-bench and enclosed temperature performance.

The [current V5.6 360° video](MakerWorld_Post_Assets/V5_6_Exploded_Assembly_360.mp4) shows every printed part. The [fastener video](MakerWorld_Post_Assets/V5_6_Exploded_Fastener_Assembly.mp4) shows each of the twelve enclosure M3 insert locations and four top-entry M2.5 sockets, the direct-screw option, the replacement-standoff option, and the M3 stand/hatch/dome screw paths.

![Screw locations and installation directions](MakerWorld_Post_Assets/V5_6_Screw_Locations.png)

![Eight modeled plug heads with the electronics inside](MakerWorld_Post_Assets/V5_6_All_8_Cable_Heads_Cutaway.png)

All hardware studies and renders are illustrative CAD studies. The model has not been physically fitted or thermally validated.
