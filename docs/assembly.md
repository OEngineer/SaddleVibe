# SaddleVibe M6 assembly manual

[Overview](../README.md) · [Illustrated BOM](BOM.md) · [Workbook](BOM.xlsx)

## Choose a base

Base | SolidCraft configuration | Support under plates | Side screws
---|---|---|---
Raised | `Raised - printed plates and risers` | Six printed risers | 16 × M6 × 25 mm
Low | `Original - printed plates` | Four studded rubber feet | 12 × M6 × 16 mm

For the low build, skip the six riser prints. Follow the common steps through section 4, then choose the matching instructions in [section 5](#5-fit-the-base). The center-open configuration is an assembly stage.

## 1. Print the test plate first

**Leave both shells off the build plate until the coupon passes the measurement and insert checks below.** All dimensions are in millimetres.

[Download the M6 heat insert test plate STL](../parts/stl/M6%20heat%20insert%20test%20plate.stl)

![Two pilot holes in the reinforced test plate](images/M6-heat-insert-test-plate.png)

1. Print **only the 44 × 22 mm test plate**, flat face down and both raised pads up. Use the intended shell spool, build surface and shell settings. For the P1S starting profile use ABS, a 0.4 mm nozzle, 0.20 mm layer height throughout, 5 wall loops, 6 top and 6 bottom layers, 30% gyroid and no supports. Start with zero XY hole compensation and 100% model scale.
2. Let the part cool fully. Before installing inserts, measure **both holes** in two perpendicular directions, checking both openings. Use gauge pins if available or the inside jaws of a caliper just past the rim. Record the readings. Check for a tight first layer, taper or ovality before averaging.
3. Aim for **8.10 mm diameter** for the [CNC Kitchen TC-M6x6.8 short insert (6.8 mm long)](https://cnckitchen.store/products/heat-set-insert-m6-x-6-8-20-pieces) ([hole size table](https://www.forgent3d.com/en/calculators/clearance-hole-chart)). Use **8.05–8.15 mm** as a suggested workshop screening range, subject to the fit test. This ±0.05 mm allowance is a project recommendation. Follow the supplier's tolerance if specified for your inserts.

### Correct an undersized or oversized pilot

If only the bed-side lip is tight, correct first-layer squish or elephant-foot compensation first. If readings vary substantially by direction or between holes, resolve that variation and reprint. A diameter change shifts every hole equally.

For a consistent error, change the **diameter** in SolidCraft. Keep the slicer compensation unchanged.

**New InsertPilot = current InsertPilot + (8.10 mm − mean measured diameter)**

Current CAD (mm) | Measured (mm) | Change (mm) | Next CAD (mm)
---:|---:|---:|---:
8.10 | 7.90 | +0.20 | 8.30
8.10 | 8.25 | −0.15 | 7.95

1. Open [M6 heat insert test plate.sc](../cad/M6%20heat%20insert%20test%20plate.sc) in SolidCraft. In the parameter table change `InsertPilot` to the calculated value with units, for example `8.30 mm`. The cuts already divide by two. Leave `InsertSeatDepth`, `M6Clearance` and `SeamBore` unchanged.
2. Rebuild, save, export the test plate to a fresh STL and reload it in the slicer. Reprint and measure again against **8.10 mm**, even when the CAD value differs. Use the last CAD value for the next correction. Avoid scaling the whole part or applying a second correction in the slicer.
3. Once both pilots measure correctly, heat-set a spare insert in each from the **flat face**. Follow the insert maker's instructions. Let them cool. Both should sit flush and square, accept an M6 screw by hand and stay fixed during a trial clamp. Reject a cracked or bulged pad, a spinning insert or a raised seating face. Resolve the cause and repeat with a fresh coupon if either fails.

### Release the shells for printing

- [ ] Both cooled pilots meet the dimensional check and both installed inserts pass the fit check.
- [ ] Record the successful CAD diameter, material and slicer profile. Repeat the coupon if changing material, orientation or hole compensation.
- [ ] Open [SaddleVibe.sc](../cad/SaddleVibe.sc). Set its **separate** `InsertPilot` to the successful **CAD value**. This updates eight holes in each shell. The two documents do not synchronize.
- [ ] Save both designs and [regenerate the STEP and STL files](../parts/README.md). Reload both new shells and re-slice. Check the preview for eight open side pilots per half, free of support material. Previously sliced files retain the old dimensions.

### Print settings by part

These are starting points for bench fitting on a Bambu P1S with ABS and a 0.4 mm nozzle. Use 0.20 mm layers including the first layer, the calibrated filament profile for your spool and gyroid sparse infill unless indicated. Top and bottom counts are solid layers. Check the sliced preview for unsupported spans and add a brim if edges lift.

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

**The two end plates are interchangeable.** Print two copies of either end plate or one of each. Rotate one 180° in plan so both centerline holes are 25.4 mm from the outer ends. Use the revised Rear base, Rear shell, both rear risers and Internal Support Back together. Older rear parts have a different hole pattern.

**The two internal supports are identical.** Print two copies of either revised support. Rotate one 180° in plan so each X-brace faces the nearest shell end and the shelves point inward.

**Raised build only — End risers swap diagonally.** Print two Left front risers and two Right front risers to cover all four corners. Rotate one of each 180° in plan. Left front becomes Right rear, and Right front becomes Left rear. Keep the feet flaring outward. Print the two center risers separately.

Lay out the three plates in order. Front is Y = 0 mm and rear is Y = 254 mm. The two end plates each have a centerline hole. The shorter middle plate spans the shell joint. For the raised build, pair the risers with the corresponding plates by side and hole pattern (3, 2, 3 per side).

![Front shell viewed from below with four pilots along each side and an isolated centerline hole](images/flange.png)

1. Recheck the cooled shell pilots against the passing coupon before installing any inserts.
2. Install eight inserts per shell from the **flat underside**, four per side. Each seat is 8 mm deep. The raised circular pads face inside. Leave the isolated centerline hole in each shell clear for the support bolt.
3. Check the two shells together. All four pairs of seam ears should align without forcing the walls. Trial-fit the socket and bolts now. The model allows an 18 mm OD socket with 60 mm of straight reach. Leave the shells apart for access.

### Line both shells for noise reduction

After the inserts cool and the seam fits, separate the shells. Apply [0.08 in (2.03 mm) self-adhesive butyl rubber sheets](https://www.amazon.com/dp/B0DGZK1W3N) while the interiors are accessible.

![Foil-faced butyl pieces fitted around the shell ribs, mounting ears and cable opening](images/butyl-lining.jpg)

1. Clean and dry the inside panels. Cut separate pieces for the sidewalls, end walls and roof. Test-fit each piece with the backing still on.
2. Leave the seam, bolt ears, insert pads, support seats and base flanges bare. Keep the roof holes and tool paths clear. Leave bare plastic around the rear jack opening so the retaining nut seats flat.
3. Peel off the backing and press the adhesive side onto the plastic, foil facing inward. Smooth from the center out. Butt the edges together without overlapping, especially behind the supports.

When fitting the shells in section 4, check that the lining clears the motor, plate, fasteners and wiring. Trim any interfering edges and press them down.

### Mount the rear power jack before splicing

**Leave the motor leads separate until the jack is installed and its nut is tight.** The nut slides over the free ends of the jack wires. Once the wires are spliced, the connectors can block it.

1. Disconnect the power source and controller. The [panel jack with wire leads](https://www.amazon.com/dp/B0DX1ZQ84K) accepts a 5.5 mm OD × 2.1 mm ID DC plug. The rear shell has a **12 mm mounting hole** through a 4 mm wall. Check the fit and exposed thread length before tightening.
2. Remove the nut. If using a cap tether or outside gasket, fit it under the jack flange first. Feed both leads and then the threaded body through the rear shell **from outside**, with the socket facing out.
3. Inside the shell, slide the retaining nut over both free leads. Hold the jack still and tighten the nut against the bare plastic without twisting the leads or crushing the wall. Check that inserting and removing an unpowered plug does not rotate the jack.
4. With a multimeter in continuity mode and an **unpowered** mating plug or test lead, identify which jack wire connects to the center contact and which connects to the sleeve. Label them and check that the two are isolated before connecting the motor. Verify the controller output polarity from its markings or documentation. Plug size and wire color alone do not establish polarity.

## 2. Check the eight internal screws

![Side elevation with the motor below the green plate and the rail above it](images/stack.png)

The view shows the rear on the left. Sort the **eight ISO 4762 M6 × 35 mm socket-head cap screws** into two groups. Measure length from under the head. The sums below include the last nut and use the CAD dimensions before any spacer compression.

Joint | Stack from head to tip | Total
---|---|---:
Support × 4, head above | 1.6 mm washer + 7.62 mm plate + 10 mm rubber spacer + 4.21 mm shelf + 1.6 mm washer + 6 mm nylon insert locknut | 31.03 mm
Motor × 4, head above | 1.6 mm washer + 7.62 mm plate + two 5.2 mm nuts + 4 mm ear + 1.6 mm washer + 6 mm nylon insert locknut | 31.22 mm

Install each locknut with the metal face against the washer and the nylon end outward. The 35 mm screws extend about 4.0 mm past the support nuts and 3.8 mm past the motor nuts. Keep both intermediate motor nuts plain. Check that the threads reach both intermediate nuts.

### Shell and foot hardware

Use a 1.6 mm flat washer under each screw head and another against each 6 mm nylon insert locknut. The screw lengths below are calculated choices in 5 mm increments. Check against your prints.

Joint | Screw | Stack including washers and locknut | Beyond nut
---|---|---|---:
Seam × 4 | M6 × 25 mm | two 1.6 mm washers + two 6.9 mm ears + 0.2 mm seam gap + 6 mm nut = 23.2 mm | 1.8 mm
Support foot × 2 | M6 × 30 mm | two 1.6 mm washers + 6.35 mm base + 6.35 mm flange + 4.98 mm foot + 6 mm nut = 26.88 mm | 3.12 mm

## 3. Assemble the internals on the bench

![View through the shell showing the X-braced supports, spacers, green internal plate and rail](images/inside.png)

Build the complete internal assembly outside the shells. Leave the attachment rail off until both rods pass through the roof.

**Identify the front of Toy Mount Internal.** Lay the loose plate flat. At each forked end, measure lengthwise from the straight line across the two fork tips to the center of the nearer rod hole. Use the tips as your reference, not the bottom of the fork cutout.

End | Fork tips to hole center | M6 rod length
---|---:|---:
Front | 63.9 mm | 62 mm
Rear | 76.9 mm | 70 mm

Mark the end with the **shorter distance** as the front. The shorter rod goes there.

1. **Attach both M6 threaded rods to Toy Mount Internal.** On each rod, clamp the plate between two 1.6 mm washers with a locknut outside each washer. With the plate in its modeled position, leave 1.8 mm of rod below the lower nut. Leave both upper ends bare.
2. **Bolt the motor underneath the plate.** Use four M6 × 35 mm screws, heads and washers on top. Fit two plain nuts on each screw between the plate and the motor ear to set the 10.4 mm gap. Secure each ear with a washer and nylon insert locknut. Check that all four ears seat evenly, the rod ends clear the motor and the leads reach the rear jack with slack.
3. **Bolt on both end supports.** Face each X-brace toward its shell end with the shelves pointing inward. Align the round upper holes first. Install the other four M6 × 35 mm screws from above, each with a washer under the head. Pass each screw through the plate, rubber spacer and shelf. Fit a washer and locknut below each shelf, nylon facing down. Check that the plate is level and both support feet sit flat.

### Splice the motor leads

Keep the power disconnected. Confirm the rear jack nut is installed before cutting or joining wires. The example build uses two insulated butt crimps.

1. Support the motor assembly beside the open rear shell. Route both wire pairs clear of the seam, support feet and screw tips. Leave a short flexible loop for motor movement and enough slack to open the shell without pulling on the jack. Stagger the two joints along the cable so the crimp barrels do not stack together.
2. Match the verified positive output to motor **+** and the return to motor **−**. For a center-positive output, the center lead goes to **+** and the sleeve to **−**. Reverse those assignments for center-negative. Stop if the polarity or motor lead identification is unknown.
3. Choose insulated butt connectors rated for the wire sizes on both sides and the motor current. Use a step-down splice if the wires require different ranges. Strip each end to the connector maker’s specified length. Insert one conductor from each side and crimp each barrel with the matching die. Repeat for the other lead.
4. Gently tug each wire separately. Check that no copper or loose strands are exposed. Secure the insulated splices to the fixed side of the assembly, away from the foil lining and clamping faces. Leave the motor loop free to flex.
5. With power still disconnected, check continuity from each plug contact to its intended motor connection where accessible. A motor winding can conduct between the two leads, so a continuity beep across the assembled jack alone cannot diagnose a short.

## 4. Fit the shells and pivot the end plates

1. **Slide the assembled internals into one shell half.** Guide the corresponding rod through its 10.4 mm roof hole as the support enters the shell. For example, if starting with the rear shell, guide the longer rod through first. Keep the assembly supported and the jack leads slack.
2. **Slide the second shell half over the other rod.** Guide the free rod through the second roof hole and bring the seam ears together. Keep the rods fastened to the plate. Check that the rear support clears the jack and the wire loop and splices are clear of the seam.
3. **Start just one M6 × 30 mm bolt per end plate.** Support the joined shells upside down with the protruding rods clear of the bench. Leave the center plate, side screws, risers and rubber feet off. At each end, put a 1.6 mm washer under the bolt head and pass the bolt through the end plate’s centerline hole, the shell flange and the slot in the internal support foot. Fit the inside washer and start the nylon insert locknut by hand.
4. **Swing the end plate away from the body** around that single bolt to expose the inside nut. Check that the 12 mm OD washer covers the slot. Hold the nut with a wrench and snug the bolt while you have access. Leave enough freedom to swing the plate back. Repeat at the other end.
5. Align the four 6.9 mm seam bores. Fit one M6 × 25 mm from the front with two washers and a rear nylon insert locknut per pair of ears, two low and two high. Each pair totals 13.8 mm before washers and nut. Check tool access and tip clearance. Tighten progressively, keeping the joint even and the cable clear.
6. Swing both end plates back into place. Align all six side holes on each plate with their inserts. Finish tightening the two centerline bolts before installing any side hardware.

**Check the support feet before fitting the side hardware.** The front and rear axes are at Y = 25.400 mm and Y = 228.600 mm. The 6.6 × 7.552 mm foot slots put the front bolt toward the center of the saddle and the rear bolt toward the rear wall. The bare support-to-wall gaps are 5.94 mm front and 6.90 mm rear. One 0.08 in layer on each end wall leaves about **3.91 mm front and 4.86 mm rear**. Verify at least 2 mm between each support and the installed lining.

## 5. Fit the base

1. Keep the center open and both end plates aligned. Check that each support foot is clamped and the plates sit flat against the flanges.
2. Start all threads by hand. Fit one 12 mm OD × 1.6 mm washer under each side screw head. Choose the end hardware for your build.

   - **Raised** — Seat the end risers against the plates with the feet flaring outward. Start three M6 × 25 mm screws per side on each end plate through the riser and plate.
   - **Low** — Use two [uxcell B0DTY4ZQJZ feet](https://www.amazon.com/dp/B0DTY4ZQJZ) per end plate. Use the pair of side holes closest to the outer end, 17 mm from each side and 15.875 mm from the end. Thread each M6 × 20 mm stud through the plate into the shell insert until the 30 mm diameter rubber face seats directly against the plate. **No washer or spacer goes under a rubber foot.** Fit M6 × 16 mm screws with washers in the other four side holes on each end plate.

3. Before closing the center, check the internal nuts, rods, wiring and screw tips. Both side screw lengths reach 8.05 mm into the through-pilots. On the low build, the longer foot studs project **5.65 mm beyond the pads**. Verify that all four studs clear the lining and wiring and that each foot clamps its plate without spinning on the stud.
4. Fit the center plate with two screws and washers per side. Use M6 × 25 mm through the center risers for the raised build or M6 × 16 mm through the plate alone for the low build. Snug evenly. Count **16 side screws** on the raised build or **12 side screws and four studded feet** on the low build. Both use two M6 × 30 mm centerline support bolts.
5. **Low build only** — Set the assembly on a flat surface. The 15 mm feet leave 7.4 mm below the screw heads before compression. Check that all four feet bear evenly, the hardware clears the surface and the plates stay clamped as the rubber settles.

### Fit the attachment rail

Turn the assembly upright. The two locknuts directly under the toy mount (the attachment rail) go on **flat metal face up, nylon insert down toward the roof**.

1. From above, use a nutdriver or socket to thread one M6 locknut onto each exposed rod, nylon end first. Leave the flat face up to support the washer.
2. Slide a 1.6 mm washer onto each flat face. Lower the rail onto the washers with its deeper rear mounting section over the longer rod.
3. Fit a 1.6 mm washer and locknut in each upper recess, flat face down against the washer. The rods extend about 2.35 mm beyond the front locknut and 2.85 mm beyond the rear locknut. Each rod now has four washers and four locknuts.

The shell is outside the rod clamping stack. Check that the lower rail nuts clear the roof and the rods clear the hole edges. The rail underside at Z = 136 mm and the roof at Z = 127 mm leave a 9 mm gap. A 1.6 mm washer and a 6 mm locknut leave **1.4 mm of nominal clearance** above the roof. Verify the gap and thread engagement on both rods.

### Cut the silicone mat

1. Start with one [15 × 15 in silicone mat](https://www.amazon.com/dp/B0D2R7VY3H) (381 × 381 mm). Keep one side at full length and trim the other to **9.5 in (241.3 mm)**. The finished mat measures **15 × 9.5 in (381 × 241.3 mm)**.
2. Mark the slot **off-center**, with its long axis parallel to the 9.5 in edges. Position the mat on your assembly to determine the offset before cutting.
3. Cut the slot **145 mm long × 40 mm wide**. Measure the full length from tip to tip, including both rounded ends. Measure the width between the straight edges. For semicircular ends, use a 20 mm radius with the arc centers 105 mm apart.

![Red silicone mat with a ruler above the off-center rounded slot](images/silicone-mat.jpg)

### Silicone mat with the Tremor Bridge

The photo shows the raised build. The mat’s 15 in dimension runs over the top and down both sides of the shell. The optional [Tremor “Bridge” silicone attachment](https://www.amazon.com/dp/B07C9C4NQM) runs lengthwise along the top, with its flange covering the slot.

[![Raised black saddle with the red silicone mat draped over both sides and the Tremor Bridge on top](images/silicone-mat-bridge.jpg)](images/silicone-mat-bridge.jpg)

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
