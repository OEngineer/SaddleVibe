# SaddleVibe M6 assembly manual

[Overview](../README.md) · [Illustrated BOM](BOM.md) · [Workbook](BOM.xlsx)

## Choose a base

Base | SolidCraft configuration | Support under plates | Side screws
---|---|---|---
Raised | `Raised - printed plates and risers` | Six printed risers | 16 × M6 × 25
Low | `Original - printed plates` | Four studded rubber feet | 12 × M6 × 16

For the low build, skip the six riser prints. Follow the common steps through section 4, then choose the matching instructions in [section 5](#5-fit-the-base). The center-open configuration is an assembly stage.

## 1. Print the test plate first

**Leave both shells off the build plate until the coupon passes the measurement and insert checks below.** All dimensions are in millimetres.

[Download the M6 heat insert test plate STL](../parts/stl/M6%20heat%20insert%20test%20plate.stl)

![Two pilot holes in the reinforced test plate](images/M6-heat-insert-test-plate.png)

1. Print **only the 44 × 22 test plate**, flat face down and both raised pads up. Use the intended shell spool, build surface and shell settings. For the P1S starting profile use ABS, a 0.4 nozzle, 0.20 first and subsequent layers, 5 wall loops, 6 top and 6 bottom layers, 30% gyroid and no supports. Start with zero XY hole compensation and 100% model scale.
2. Let the part cool fully. Before installing inserts, measure **both holes** in two perpendicular directions, checking both openings. Use gauge pins if available or the inside jaws of a caliper just past the rim. Record the readings. Check for a tight first layer, taper or ovality before averaging.
3. Aim for **8.10 diameter** for the [CNC Kitchen TC-M6×6.8 short insert](https://cnckitchen.store/products/heat-set-insert-m6-x-6-8-20-pieces) ([hole size table](https://www.forgent3d.com/en/calculators/clearance-hole-chart)). Use **8.05–8.15** as a suggested workshop screening range, subject to the fit test. This ±0.05 allowance is a project recommendation. Follow the supplier's tolerance if specified for your inserts.

### Correct an undersized or oversized pilot

If only the bed-side lip is tight, correct first-layer squish or elephant-foot compensation first. If readings vary substantially by direction or between holes, resolve that variation and reprint. A diameter change shifts every hole equally.

For a consistent error, change the **diameter** in SolidCraft. Keep the slicer compensation unchanged.

**New InsertPilot = current InsertPilot + (8.10 − mean measured diameter)**

Current CAD | Measured | Change | Next CAD
---:|---:|---:|---:
8.10 | 7.90 | +0.20 | 8.30
8.10 | 8.25 | −0.15 | 7.95

1. Open [M6 heat insert test plate.sc](../cad/M6%20heat%20insert%20test%20plate.sc) in SolidCraft. In the parameter table change `InsertPilot` to the calculated value with units, for example `8.30 mm`. The cuts already divide by two. Leave `InsertSeatDepth`, `M6Clearance` and `SeamBore` unchanged.
2. Rebuild, save, export the test plate to a fresh STL and reload it in the slicer. Reprint and measure again against **8.10**, even when the CAD value differs. Use the last CAD value for the next correction. Avoid scaling the whole part or applying a second correction in the slicer.
3. Once both pilots measure correctly, heat-set a spare insert in each from the **flat face**. Follow the insert maker's instructions. Let them cool. Both should sit flush and square, accept an M6 screw by hand and stay fixed during a trial clamp. Reject a cracked or bulged pad, a spinning insert or a raised seating face. Resolve the cause and repeat with a fresh coupon if either fails.

### Release the shells for printing

- [ ] Both cooled pilots meet the dimensional check and both installed inserts pass the fit check.
- [ ] Record the successful CAD diameter, material and slicer profile. Repeat the coupon if changing material, orientation or hole compensation.
- [ ] Open [SaddleVibe.sc](../cad/SaddleVibe.sc). Set its **separate** `InsertPilot` to the successful **CAD value**. This updates eight holes in each shell. The two documents do not synchronize.
- [ ] Save both designs and [regenerate the STEP and STL files](../parts/README.md). Reload both new shells and re-slice. Check the preview for eight open side pilots per half, free of support material. Previously sliced files retain the old dimensions.

### Print settings by part

These are starting points for bench fitting on a Bambu P1S with ABS and a 0.4 nozzle. Use 0.20 layers including the first layer, the calibrated filament profile for your spool and gyroid sparse infill unless indicated. Top and bottom counts are solid layers. Check the sliced preview for unsupported spans and add a brim if edges lift.

Part (one of each) | Walls | Top | Bottom | Infill | Orientation and supports
---|---:|---:|---:|---:|---
M6 heat insert test plate | 5 | 6 | 6 | 30% | Pads up, supports off
Front shell and Rear shell | 5 | 6 | 6 | 30% | Flat flanges down as on coupon. Support roof and ear overhangs where needed. Block supports inside pilots.
Front base, Center base and Rear base | 5 | 6 | 6 | 35% | Broad face flat, supports off
Left front riser and Right front riser | 5 | 6 | 6 | 30% | Flat end down, open section up, supports off
Left center riser and Right center riser | 5 | 6 | 6 | 30% | Flat end down, open section up, supports off
Left rear riser and Right rear riser | 5 | 6 | 6 | 30% | Flat end down, open section up, supports off
Internal Support Front and Internal Support Back | 6 | 6 | 6 | 40% | X-braced face flat, shelves up, supports off
Toy Mount Internal | 8 | 6 | 6 | 50% | Flat, supports off. Use 100% rectilinear modifiers at all four fork roots.
Full-length attachment rail | 6 | 6 | 6 | 40% | Flat underside down. Inspect socket and recesses for overhangs. Keep bores clear.

For Toy Mount Internal, add a local infill modifier at each of the four fork roots. Check the sliced preview for solid rectilinear infill at all four roots. These settings have no verified load rating.

### Prepare for assembly

Use a caliper, an insert-setting tool with an M6 tip, matching hex keys, sockets and a second wrench to hold nuts. Have a straightedge and a means of cutting and deburring threaded rod available. Keep the motor disconnected.

**The two end plates are interchangeable.** Print two copies of either end plate or one of each. Rotate one 180° in plan so both centerline holes are 25.4 from the outer ends. Use the revised Rear base, Rear shell, both rear risers and Internal Support Back together. Older rear parts have a different hole pattern.

**The two internal supports are identical.** Print two copies of either revised support. Rotate one 180° in plan so each X-brace faces the nearest shell end and the shelves point inward.

**Raised build only — End risers swap diagonally.** Print two Left front risers and two Right front risers to cover all four corners. Rotate one of each 180° in plan. Left front becomes Right rear, and Right front becomes Left rear. Keep the feet flaring outward. Print the two center risers separately.

Lay out the three plates in order. Front is Y = 0 and rear is Y = 254. The two end plates each have a centerline hole. The shorter middle plate spans the shell joint. For the raised build, pair the risers with the corresponding plates by side and hole pattern (3, 2, 3 per side).

![Front shell viewed from below with four pilots along each side and an isolated centerline hole](images/flange.png)

1. Recheck the cooled shell pilots against the passing coupon before installing any inserts.
2. Install eight inserts per shell from the **flat underside**, four per side. Each seat is 8 deep. The raised circular pads face inside. Leave the isolated centerline hole in each shell clear for the support bolt.
3. Check the two shells together. All four pairs of seam ears should align without forcing the walls. Trial-fit the socket and bolts now. The model allows an 18 OD socket with 60 straight reach. Leave the shells apart for access.

### Line both shells for noise reduction

After the inserts cool and the seam fits, separate the shells. Apply [0.08 in (2.03 mm) self-adhesive butyl rubber sheets](https://www.amazon.com/dp/B0DGZK1W3N) while the interiors are accessible.

![Foil-faced butyl pieces fitted around the shell ribs, mounting ears and cable opening](images/butyl-lining.jpg)

1. Clean and dry the inside panels. Cut separate pieces for the sidewalls, end walls and roof. Test-fit each piece with the backing still on.
2. Leave the seam, bolt ears, insert pads, support seats and base flanges bare. Keep the roof holes and tool paths clear. Leave bare plastic around the rear jack opening so the retaining nut seats flat.
3. Peel off the backing and press the adhesive side onto the plastic, foil facing inward. Smooth from the center out. Butt the edges together without overlapping, especially behind the supports.
4. Trial-fit the internal assembly before closing the shells. Check that the lining clears the motor, plate, fasteners and wiring. Trim any interfering edges and press them down.

### Mount the rear power jack before splicing

**Leave the motor leads separate until the jack is installed and its nut is tight.** The nut slides over the free ends of the jack wires. Once the wires are spliced, the connectors can block it.

1. Disconnect the power source and controller. The [panel jack with wire leads](https://www.amazon.com/dp/B0DX1ZQ84K) accepts a 5.5 mm OD × 2.1 mm ID DC plug. The rear shell has a **12 mm mounting hole** through a 4 mm wall. Check the fit and exposed thread length before tightening.
2. Remove the nut. If using a cap tether or outside gasket, fit it under the jack flange first. Feed both leads and then the threaded body through the rear shell **from outside**, with the socket facing out.
3. Inside the shell, slide the retaining nut over both free leads. Hold the jack still and tighten the nut against the bare plastic without twisting the leads or crushing the wall. Check that inserting and removing an unpowered plug does not rotate the jack.
4. With a multimeter in continuity mode and an **unpowered** mating plug or test lead, identify which jack wire connects to the center contact and which connects to the sleeve. Label them and check that the two are isolated before connecting the motor. Verify the controller output polarity from its markings or documentation. Plug size and wire color alone do not establish polarity.

## 2. Check the eight internal screws

![Side elevation with the motor below the green plate and the rail above it](images/stack.png)

The view shows the rear on the left. Sort the **eight ISO 4762 M6 × 35 socket-head cap screws** into two groups. Measure length from under the head. The sums below include the last nut and use the CAD dimensions before any spacer compression.

Joint | Stack from head to tip | Total
---|---|---:
Support × 4, head above | 1.6 washer + 7.62 plate + 10 rubber + 4.21 shelf + 1.6 washer + 6 nylon insert locknut | 31.03
Motor × 4, head above | 1.6 washer + 7.62 plate + two 5.2 nuts + 4 ear + 1.6 washer + 6 nylon insert locknut | 31.22

Install each locknut with the metal face against the washer and the nylon end outward. The 35 mm screws extend about 4.0 mm past the support nuts and 3.8 mm past the motor nuts. Keep both intermediate motor nuts plain. Check that the threads reach both intermediate nuts.

### Shell and foot hardware

Use a 1.6 mm flat washer under each screw head and another against each 6 mm nylon insert locknut. The screw lengths below are calculated choices in 5 mm increments. Check against your prints.

Joint | Screw | Stack including washers and locknut | Beyond nut
---|---|---|---:
Seam × 4 | M6 × 25 | 3.2 + 6.9 + 0.2 seam gap + 6.9 + 6 = 23.2 | 1.8
Support foot × 2 | M6 × 30 | 3.2 + 6.35 base + 6.35 flange + 4.98 foot + 6 = 26.88 | 3.12

## 3. Build the suspended plate

![View through the shell showing the X-braced supports, spacers, green internal plate and rail](images/inside.png)

1. Lay out Toy Mount Internal with its two rod holes aligned to the roof holes. The front rod center is about 80.5 from the front end of the **shell**, the rear about 160.5. Mark the front before turning the plate over.
2. Trial-fit the rods before the motor restricts access. Use the **62 rod at front** and **70 at rear**. At each plate hole put a 1.4 washer against each face with a locknut outside each washer. The model leaves about 2 of rod below the lower nut. Check clearance over the motor. Leave the upper ends free for the roof.
3. Fit the SL-3650 beneath the plate. Follow the motor row above at each ear. The two nuts between plate and ear establish a 10.4 gap. Verify all four ears seat evenly and the motor leads reach the mounted jack leads with slack.
4. Align the round upper holes first. The foot slots accommodate the different upper row positions. Put a flat washer under each of the four M6 × 35 screw heads. Insert the screws from the top of Toy Mount Internal, down through the rubber spacers and support shelves. Fit a flat washer and nylon insert locknut under each shelf, nylon facing down. Check the plate is level and the feet sit flat.

### Splice the motor leads

Keep the power disconnected. Confirm the rear jack nut is installed before cutting or joining wires. The example build uses two insulated butt crimps.

1. Support the motor assembly beside the open rear shell. Route both wire pairs clear of the seam, support feet and screw tips. Leave a short flexible loop for motor movement and enough slack to open the shell without pulling on the jack. Stagger the two joints along the cable so the crimp barrels do not stack together.
2. Match the verified positive output to motor **+** and the return to motor **−**. For a center-positive output, the center lead goes to **+** and the sleeve to **−**. Reverse those assignments for center-negative. Stop if the polarity or motor lead identification is unknown.
3. Choose insulated butt connectors rated for the wire sizes on both sides and the motor current. Use a step-down splice if the wires require different ranges. Strip each end to the connector maker’s specified length. Insert one conductor from each side and crimp each barrel with the matching die. Repeat for the other lead.
4. Gently tug each wire separately. Check that no copper or loose strands are exposed. Secure the insulated splices to the fixed side of the assembly, away from the foil lining and clamping faces. Leave the motor loop free to flex.
5. With power still disconnected, check continuity from each plug contact to its intended motor connection where accessible. A motor winding can conduct between the two leads, so a continuity beep across the assembled jack alone cannot diagnose a short.

## 4. Close the seam and fit the rail

1. Rehearse the fit with the base off. Bring the shells around the suspended assembly, guiding the rods through the 10.4 roof holes. If the studs prevent entry, back them out and feed them through the roof with the plate supported. Confirm access to the lower nuts before fastening. Watch the jack leads and both splices as the shells come together. Check that the rear support clears the jack and the wire loop stays free.
2. Align the four 6.9 seam bores. Fit one M6 × 25 from the front with two washers and a rear nylon insert locknut per pair of ears, two low and two high. Each pair totals 13.8 before washers and nut. Check tool access and tip clearance. Tighten progressively, keeping the joint even and the cable clear.
3. Above the roof, thread a locknut and then a 1.4 washer onto each rod. Lower the rail onto the washers, matching its deeper rear mounting section to the longer rod. Fit a washer and locknut in each upper recess. Each rod now has four washers and four locknuts.
4. The shell is outside the rod clamping stack. Check that the lower rail nuts clear the roof and the rods clear the hole edges. The saved assembly places the rail underside at Z = 136 and the roof at Z = 127. Check the hardware in that gap as well as the rail.

## 5. Fit the base

1. Support the shell upside down without loading the rail. Start the front and rear plates. At each end run an M6 × 30 with a washer from below through the plate, shell flange and support foot. Fit the second washer and nylon insert locknut inside while the center remains open. The front and rear axes are at Y = 25.400 and 228.600. The 6.6 × 7.552 foot slots put the front bolt toward the center of the saddle and the rear bolt toward the rear wall. Check that the 12 OD washers cover the slots before tightening. The bare support-to-wall gaps are 5.94 mm front and 6.90 mm rear. One 0.08 in layer on each end wall leaves about **3.91 mm front and 4.86 mm rear**. Verify at least 2 mm between each support and the installed lining.
2. Start all threads by hand. Fit one 12 mm OD × 1.6 mm washer under each side screw head. Choose the end hardware for your build.

   - **Raised** — Seat the end risers against the plates with the feet flaring outward. Start three M6 × 25 screws per side on each end plate through the riser and plate.
   - **Low** — Use two [uxcell B0DTY4ZQJZ feet](https://www.amazon.com/dp/B0DTY4ZQJZ) per end plate. Use the pair of side holes closest to the outer end, 17 mm from each side and 15.875 mm from the end. Thread each M6 × 20 stud through the plate into the shell insert until the 30 mm diameter rubber face seats directly against the plate. **No washer or spacer goes under a rubber foot.** Fit M6 × 16 screws with washers in the other four side holes on each end plate.

3. Before closing the center, check the internal nuts, rods, wiring and screw tips. Both side screw lengths reach 8.05 mm into the through-pilots. On the low build, the longer foot studs project **5.65 mm beyond the pads**. Verify that all four studs clear the lining and wiring and that each foot clamps its plate without spinning on the stud.
4. Fit the center plate with two screws and washers per side. Use M6 × 25 through the center risers for the raised build or M6 × 16 through the plate alone for the low build. Snug evenly. Count **16 side screws** on the raised build or **12 side screws and four studded feet** on the low build. Both use two M6 × 30 centerline support bolts.
5. **Low build only** — Set the assembly on a flat surface. The 15 mm feet leave 7.4 mm below the screw heads before compression. Check that all four feet bear evenly, the hardware clears the surface and the plates stay clamped as the rubber settles.

## 6. Wire the external PWM controller

The example build uses a [BOJACK PWM controller](https://www.amazon.com/dp/B09P6CMRC9) in a project box. A second 5.5 × 2.1 mm panel jack accepts the DC supply. A captive cable exits through a PG7 gland and ends in a pre-wired male plug for the saddle. Inside the saddle, the rear jack leads connect to the motor with two insulated crimp splices.

```text
External DC supply       Controller box                      Saddle
                         ┌─────────────────────────────┐
Supply plug ───────────► │ IN jack → PWM power input   │
                         │            PWM motor output │
                         └─────────────────┬───────────┘
                                         PG7
                                          │ two-core lead
                                          └──► plug → rear jack → crimps → motor
```

**Avoid bypassing the controller.** The supply plug also fits the saddle. Connecting it directly can start the motor at full supply voltage. Label the box jack **DC IN**, the captive lead **TO MOTOR** and the saddle jack **PWM ONLY**. For a new build, use a different keyed, locking two-pin connector at the saddle and on the controller lead. Retain the barrel input. Check the new panel cutout, contacts and wall fit before printing the rear shell.

### Select and mount the parts

1. Check the actual motor label and supply voltage. Use an external regulated DC supply appropriate for the motor. Keep mains wiring out of the project box. The [BOJACK listing](https://www.desertcart.in/products/442637898-bojack-dc-mini-motor-pwm-speed-controller-small-led-dimmer) advertises 3–35 V, 5 A and 90 W. Treat these as advertised limits. Continuous current in this enclosure and motor starting current are unverified. Check both before use. [Motor sizing guidance](https://www.pololu.com/docs/0J44/all) explains why starting current matters.
2. With power disconnected, lay out the knob, input jack and gland on an insulating box. Allow space for the lid, retaining nuts, wire bends and terminal access. Measure the actual threaded fittings before drilling. Deburr and clear chips before fitting the electronics.
3. Mount the board with the knob outside. Support it so turning the knob cannot flex the PCB or pull the terminals. Fit the input jack and retaining nut before terminating its leads. Keep a DC-rated disconnect within reach and provide appropriately sized overcurrent protection near the source.
4. Feed the **unterminated end** of the plug lead through the gland from outside. Tighten the gland on the intact round outer jacket. Check the gland's clamping range against the cable diameter. If the plug has only two loose wires or flat zip cord, use a jacketed lead or a strain relief designed for that cord. Tug gently to confirm the terminals will carry no cable load.

### Connect the four controller terminals

Read the markings on the installed board. The table names the terminal functions, which may appear in a different physical order. With everything unplugged, map the jack and plug contacts using a continuity meter. Mark the conductors and check the supply polarity separately. The example below assumes **center-positive** at both connectors. If either is wired differently, follow its verified polarity.

Board connection | Center-positive example
---|---
Power input + | Box jack center through the input protection and disconnect
Power input − | Box jack sleeve
Motor output + | Captive plug center to rear jack lead crimped to motor +
Motor output − | Captive plug sleeve to rear jack lead crimped to motor −

Keep the two motor wires on the motor output terminals. **Do not bridge input and output negatives** or bond them through a conductive enclosure. A shared return can bypass a controller that switches the negative lead.

Strip conductors to suit the terminals. Clamp the copper securely with no exposed strands outside the terminal. Tug each wire, check the polarity against the table and close the lid without trapping wires.

## 7. Bench inspection

- [ ] With power disconnected, verify the output plug maps to the intended motor terminals and the supply goes only to DC IN.
- [ ] The knob turns freely, the box is closed, the cable gland grips the jacket and the disconnect is accessible.

- [ ] Raised build — All six risers sit flat.
- [ ] Low build — All four rubber feet bear evenly and all screw heads clear the surface.
- [ ] Both builds — Plates meet without bowing and no inserts spin or lift.
- [ ] All nuts have full engagement. No screw tips foul the housing, cable or roof.
- [ ] The rail clears the shell under gentle hand movement. No rod rubs a roof hole.
- [ ] The jack nut is secure, polarity is recorded, both crimps are insulated and the wires have strain relief. No wire crosses a clamping face.
- [ ] The lining is firmly attached, clears the wiring and leaves at least 2 mm at both support ends.
- [ ] Record actual fastener lengths, spacer compression and clearances before disassembly.

### First power check

Only proceed after confirming voltage, polarity, running and startup current, component ratings and protection. Secure the assembled saddle on the bench with no rider. Set the control to minimum, connect the motor lead first and apply power last. Be ready to disconnect immediately. Increase slowly until the motor starts. Disconnect if it stalls, starts unexpectedly, runs at full speed regardless of knob position or any part overheats. Verify speed control and the disconnect before further testing. Remove power before unplugging the motor or opening the box.

The controller and wiring have not been electrically or thermally validated in this enclosure. The assembly has no verified load rating, tightening torques or retention test.
