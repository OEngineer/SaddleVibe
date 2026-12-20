# M6 shell mounting

Use **Tapered Saddle - base configurations.sc** for this revision. The purchase spreadsheet predates this change.

Use [CNC Kitchen TC-M6x6.8 short inserts](https://cnckitchen.store/products/heat-set-insert-m6-x-6-8-20-pieces). The shell STLs have 8.1 mm through pilots (`InsertPilot`). Each 17 mm diameter pad on the inside raises local thickness from 6.35 to 8.0 mm (`InsertSeatDepth`). Seat the insert flush from the flat base side. This leaves 1.2 mm of depth beyond the insert and 4.45 mm of radial wall around the pilot. Check the printed fit on a sample before installing all 16.

- Fit eight inserts per shell at the side holes (X = ±86 mm). Omit both backing strips and their four ¼-20 inserts.
- Run M6 screws from below through the risers and plates into the shell. The raised stack is 9 mm of riser plus 6.35 mm of plate before washers and thread engagement. The plate-only stack is 6.35 mm. Choose screw length after checking engagement and tip clearance.
- Keep the two centerline positions at Y = 25.400 and 226.985 mm as through-bolts with nuts. Each passes through the base, shell and support foot. No insert goes here.
- `M6Clearance` controls the 6.6 mm through holes. The upper shelf and shell seam holes are unchanged.

The model defines the holes only. The new mounting hardware is excluded from the modeled parts count. For the complete raised assembly allow 16 M6 inserts, 16 matching screws and two through-bolt sets. Use the revised STLs in P1S parts and slice the risers again to include the revised bores.
