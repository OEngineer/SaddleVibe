# Tapered Saddle print files

**[Print the test plate first](../../docs/assembly.md#1-print-the-test-plate-first).** Verify the cooled holes and installed inserts before printing either shell. Copy the passing `InsertPilot` value into both SolidCraft files. [Per-part print settings](../../docs/assembly.md#print-settings-by-part)

**The two internal supports are identical.** Print two copies of either revised support. Rotate one 180° in plan so each X-brace faces the nearest shell end and the shelves point inward.

**End risers swap diagonally.** Print two Left front risers and two Right front risers to cover all four corners. Rotate one of each 180° in plan. Left front becomes Right rear, and Right front becomes Left rear. Keep the feet flaring outward. Print the two center risers separately.

Save the SolidCraft designs before running the exporter. From this directory run

```sh
python3 export_parts.py
```

The script uses Python 3 and the SolidCraft CLI. It searches PATH and the standard macOS app location. Set `SOLIDCRAFT_CLI` to the executable path for another installation.

The top level of [STEP](STEP/) and [STL](STL/) contains matching files for the 15 printed parts in the raised configuration and the separate M6 insert test plate. Export uses the saved base configurations assembly and test plate in [Parametric](../Parametric/). It preserves model coordinates. Orient parts in the slicer before printing.

The script checks each STEP for a single solid and each binary STL for paired mesh edges before replacing the named files. The CAD sources remain unchanged.
