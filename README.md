# SaddleVibe

This repository contains a printable saddle with a suspended motor plate, a removable attachment rail and a segmented base. The build documented here is **Raised - printed plates and risers** with M6 shell inserts and extended seam ears.

**[Build it](docs/assembly.md)** · [Illustrated parts list](docs/BOM.md) · [BOM workbook](docs/BOM.xlsx) · [PWM controller wiring](docs/assembly.md#6-wire-the-external-pwm-controller)

**[Print it](parts/)** · [STL files](parts/stl/) · [STEP files](parts/step/) · [Slicer settings](docs/assembly.md#print-settings-by-part)

**[Modify it](cad/)** · [SolidCraft assembly](cad/SaddleVibe.sc) · [Export instructions](parts/README.md#regenerate-the-print-files)

![Raised saddle with the full-length rail](docs/images/raised.png)

## Start here

1. **[Print and test the M6 insert coupon first](docs/assembly.md#1-print-the-test-plate-first).** Hold both shells until both holes measure correctly and the inserts pass a trial clamp. Transfer any corrected diameter into the shell design before exporting.
2. Use the [part-by-part print settings](docs/assembly.md#print-settings-by-part) with the current [STLs](parts/stl/) or [STEP files](parts/step/). Check the [fastener stacks](docs/assembly.md#2-check-the-eight-internal-screws) before ordering hardware.
3. Follow the [manual](docs/assembly.md) for a bench fit. The raised footprint is 305 × 254 mm. The rail top is about 269 mm above the feet.

## Design files

- Edit the [SolidCraft assembly](cad/SaddleVibe.sc). The center-open configuration shows access during assembly. The original plate configuration omits the risers and changes the screw stack.
- See the [export instructions](parts/README.md) and [M6 mounting notes](docs/M6-shell-mounting.md) when changing geometry. Refresh the BOM and renders after revisions.

**Prototype status** — The instructions describe CAD geometry and a proposed assembly sequence. Physical fit, load capacity, vibration endurance, electrical design and suitability for body contact remain unverified. Limit this build to unpowered bench fitting until those checks are complete.
