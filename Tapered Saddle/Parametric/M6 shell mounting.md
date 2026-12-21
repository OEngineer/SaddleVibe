# M6 shell mounting

Use **Tapered Saddle - base configurations.sc** for this revision. Sheet1 in the workbook is for purchase history only. See the [current BOM](../../docs/BOM.md).

Use [CNC Kitchen TC-M6x6.8 short inserts](https://cnckitchen.store/products/heat-set-insert-m6-x-6-8-20-pieces). The shell STLs have 8.1 mm through pilots (`InsertPilot`). Each 17 mm diameter pad on the inside raises local thickness from 6.35 to 8.0 mm (`InsertSeatDepth`). Seat the insert flush from the flat base side. This leaves 1.2 mm of depth beyond the insert and 4.45 mm of radial wall around the pilot. Check the printed fit on a sample before installing all 16.

- Fit eight inserts per shell at the side holes (X = ±86 mm). Omit both backing strips and their four ¼-20 inserts.
- Run M6 screws from below through the risers and plates into the shell. The raised stack is 9 mm of riser plus 6.35 mm of plate before washers and thread engagement. The plate-only stack is 6.35 mm. Choose screw length after checking engagement and tip clearance.
- Keep the two centerline positions at Y = 25.400 and 228.600 mm as through-bolts with nuts. Each passes through the base, shell and support foot. No insert goes here.
- `M6Clearance` controls the 6.6 mm through holes. Each support foot uses a 6.6 × 7.552 mm slot. The extra 0.952 mm of travel (`FootTravel`) accommodates the unequal upper row offsets without changing the mount plate. The two supports are interchangeable. The seam uses separate 6.9 mm bores. See below.

The model includes the four seam and two foot screws, each with two washers and a 6 mm nylon insert locknut. These are fixed at the nominal assembly coordinates. The 16 side inserts and their screws are omitted. For the complete raised assembly allow 16 M6 inserts, 16 matching screws and two through-bolt sets. Use the revised STLs in `P1S parts/STL` and slice the risers again to include the revised bores.

## Extended seam ears

Print both revised shells together as a matched set. The lower holes are at X = ±67, Z = 43 mm and the upper holes at X = ±45.5, Z = 71 mm. Both ears remain 6.9 mm thick along the bolt axis. The model allows an 18 mm outside diameter socket over 60 mm of straight reach from either side of each joint. Check ratchet swing and wiring clearance during assembly.

The seam profiles use 8 mm tip corner radii and 4 mm tangent fillets where each ear meets the sloped wall. Bolt centers and clamping faces match the square-ended extended ears.

## Interchangeable end plates

Both plates are 206 × 91.975 × 6.35 mm. The six side holes are at X = ±86 mm and 15.875, 53.975 and 75.025 mm from the outer end. The centerline hole is 25.400 mm from that end. All seven bores are 6.6 mm. Rotate either plate 180° in its plane to use it at the opposite end.

The shared SolidCraft parameters are `EndOuterRow`, `EndMiddleRow`, `EndInnerRow` and `EndFootRow`. Rear positions subtract those offsets from 254 mm. If changing the foot offset, reposition the fixed fasteners too.

Re-slice the rear base, rear shell, both rear risers and Internal Support Back together. The rear inner side pair moved from Y = 176.625 to 178.975 mm and the rear foot from 226.985 to 228.600 mm. Front and center parts are unchanged.
