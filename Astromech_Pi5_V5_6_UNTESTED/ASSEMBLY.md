# V5.6 assembly guide — untested prototype

V5.6 mounts the Pi independently of a HAT+. The dome, collar, hatch, dock, IO layout and optional cosmetic parts retain the V5.5 geometry. See the [hardware list](HARDWARE.md) for the two mounting options.

## Preparation

1. Print the [dual-insert calibration coupon](Fastener_Test_Coupon_H2C_SLICED_UNTESTED.3mf) in the intended material and settings. Try all labeled pilots with sacrificial M2.5 and M3 inserts. Choose snug fit without cracking or distorting the posts. Verify four board holes, two cooler pin reliefs, screw depth, and standoff fit using actual hardware. Modify the parameters if the coupon calls for a different pilot.
2. Remove all supports from chassis, dome, stand and screw guides. Dry-fit the stand, dome and other plastic parts.
3. With electronics outside the case, heat-set four M2.5 inserts flush into the tall Pi posts and twelve M3 inserts flush into the chassis sockets (four top, four underside and four front). Cool fully and remove debris. Verify the blind M2.5 sockets provide tip clearance.

![Dual thread calibration coupon](MakerWorld_Post_Assets/V5_6_M2_5_M3_Coupon_UNTESTED.png)

## Option A — Pi-only or Pi + Active Cooler

![Bare Pi mounting visualization](MakerWorld_Post_Assets/V5_6_Bare_Pi_Mount_Exploded_UNTESTED.png)

1. Fit the official Active Cooler if desired, according to Raspberry Pi's instructions, including removal of thermal pad films and connecting the fan lead. Its own two pins locate the cooler; the notches under two board posts preserve pin clearance.
2. Lower the board into the open chassis. USB-C and micro-HDMI face the rear, USB/Ethernet left, microSD and power button right.
3. Fit four M2.5 × 6 mm screws from above through the Pi holes into the brass inserts. Confirm measured engagement, no bottoming, no PCB distortion, and clearance to all components. Hand tighten evenly.

![Seated bare Pi study](MakerWorld_Post_Assets/V5_6_Bare_Pi_Mount_Seated_UNTESTED.png)

## Option B — Pi + Active Cooler + M.2 HAT+ Standard

![HAT replacement spacer mounting visualization](MakerWorld_Post_Assets/V5_6_HAT_Mount_Exploded_UNTESTED.png)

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

The [V5.5 enclosure 360° video](https://github.com/samerfarida/astromech-pi5-case/blob/75c9e415e5949ef0ab43b223fb82df869fdf6bbc/Astromech_Pi5_V5_5_UNTESTED/MakerWorld_Post_Assets/V5_5_Exploded_Assembly_360_UNTESTED.mp4) shows the unchanged exterior parts. Its accompanying V5.5 hardware and screw videos are archived with that revision and depict the previous underside Pi fasteners. Follow this V5.6 mounting guide for the new posts.

All hardware studies and renders are illustrative CAD studies. The model has not been physically fitted or thermally validated.
