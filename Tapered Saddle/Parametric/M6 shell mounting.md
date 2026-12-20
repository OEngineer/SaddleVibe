# M6 shell mounting

Use **Tapered Saddle - base configurations.sc** for this revision. The purchase spreadsheet predates this change.

Use [CNC Kitchen TC-M6x6.8 short inserts](https://cnckitchen.store/products/heat-set-insert-m6-x-6-8-20-pieces). The shell STLs have 8.1 mm through pilots (`InsertPilot`). Each 17 mm diameter pad on the inside raises local thickness from 6.35 to 8.0 mm (`InsertSeatDepth`). Seat the insert flush from the flat base side. This leaves 1.2 mm of depth beyond the insert and 4.45 mm of radial wall around the pilot. Check the printed fit on a sample before installing all 16.

- Fit eight inserts per shell at the side holes (X = ±86 mm). Omit both backing strips and their four ¼-20 inserts.
- Run M6 screws from below through the risers and plates into the shell. The raised stack is 9 mm of riser plus 6.35 mm of plate before washers and thread engagement. The plate-only stack is 6.35 mm. Choose screw length after checking engagement and tip clearance.
- Keep the two centerline positions at Y = 25.400 and 226.985 mm as through-bolts with nuts. Each passes through the base, shell and support foot. No insert goes here.
- `M6Clearance` controls the 6.6 mm through holes. The upper shelf is unchanged. The seam uses separate 6.9 mm bores. See below.

The model defines the holes only. The new mounting hardware is excluded from the modeled parts count. For the complete raised assembly allow 16 M6 inserts, 16 matching screws and two through-bolt sets. Use the revised STLs in `P1S parts/STL` and slice the risers again to include the revised bores.

## Extended seam ears

Print both revised shells together as a matched set. The lower holes are at X = ±67, Z = 43 mm and the upper holes at X = ±45.5, Z = 71 mm. Both ears remain 6.9 mm thick along the bolt axis. The model allows an 18 mm outside diameter socket over 60 mm of straight reach from either side of each joint. Check ratchet swing and wiring clearance during assembly.

The seam profiles use 8 mm tip corner radii and 4 mm tangent fillets where each ear meets the sloped wall. Bolt centers and clamping faces match the square-ended extended ears.
