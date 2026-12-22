# SaddleVibe

I ran across _DirtyDIY_'s [saddle vibrator design](https://cults3d.com/en/3d-model/naughties/diy-saddle-vibe), which uses an off-the-shelf vibrator motor for a 3D-printed saddle vibrator.

This design is inspired by his design (the internal mounting is essentially the same).

The shape of my machine was inspired by the _Tremor_ saddle vibrator, which reportedly is more comfortable on the legs than the _Sybian_. I didn't think that the added stimulation from the insertable attachments would be worth the additional complexity.

This repository contains a printable saddle with a suspended motor plate, a removable attachment rail and a segmented base. Both builds use the same three base plates, M6 shell inserts and extended seam ears.

<p align="center">
  <a href="docs/assembly.md#silicone-mat-with-the-tremor-bridge"><img src="docs/images/saddlevibe.png" width="360" alt="Raised SaddleVibe with a red silicone mat and Tremor Bridge attachment"></a><br>
  <em>Raised build with the silicone mat and optional <a href="https://www.amazon.com/dp/B07C9C4NQM">Tremor “Bridge” silicone attachment</a></em>
</p>

**[Build it](docs/assembly.md)** · [Illustrated parts list](docs/BOM.md) · [BOM workbook](docs/BOM.xlsx) · [Silicone mat](docs/assembly.md#cut-the-silicone-mat) · [PWM controller wiring](docs/assembly.md#6-wire-the-external-pwm-controller)

**[Print it](parts/)** · [STL files](parts/stl/) · [STEP files](parts/step/) · [Slicer settings](docs/assembly.md#print-settings-by-part)

**[Modify it](cad/)** · [SolidCraft assembly](cad/SaddleVibe.sc) · [Export instructions](parts/README.md#regenerate-the-print-files)

Raised · Six printed risers | Low · Four rubber feet
:---:|:---:
[![Raised saddle with the full-length rail and six printed risers](docs/images/raised.png)](docs/images/raised.png) | [![Low saddle with the full-length rail and four rubber feet](docs/images/low.png)](docs/images/low.png)

## Choose a base

Base | SolidCraft configuration | Support under plates | Side screws
---|---|---|---
Raised | `Raised - printed plates and risers` | Six printed risers | 16 × M6 × 25 mm
Low | `Original - printed plates` | Four studded rubber feet | 12 × M6 × 16 mm

On the low build, the M6 studs on the four rubber feet replace the outermost screws and washers on the front and rear plates. See [base assembly and clearance](docs/assembly.md#5-fit-the-base).

## Start here

1. **[Print and test the M6 insert coupon first](docs/assembly.md#1-print-the-test-plate-first).** Hold both shells until both holes measure correctly and the inserts pass a trial clamp. Transfer any corrected diameter into the shell design before exporting.
2. Use the [part-by-part print settings](docs/assembly.md#print-settings-by-part) with the current [STLs](parts/stl/) or [STEP files](parts/step/). Check the [fastener stacks](docs/assembly.md#2-check-the-eight-internal-screws) before ordering hardware.
3. Follow the [manual](docs/assembly.md) for a bench fit. The raised footprint is 305 × 254 mm. The rail top is about 269 mm above the feet.

## Design files

- Edit the [SolidCraft assembly](cad/SaddleVibe.sc). The center-open configuration shows access during assembly. The low configuration includes four uxcell B0DTY4ZQJZ feet and twelve shorter side screws.
- See the [export instructions](parts/README.md) and [M6 mounting notes](docs/M6-shell-mounting.md) when changing geometry. Refresh the BOM and renders after revisions.

**Prototype status** — The instructions describe CAD geometry and a proposed assembly sequence. Physical fit, load capacity, vibration endurance, electrical design and suitability for body contact remain unverified. Limit this build to unpowered bench fitting until those checks are complete.
