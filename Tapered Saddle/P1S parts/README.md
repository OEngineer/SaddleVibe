# Tapered Saddle print files

Save the SolidCraft designs before running the exporter. From this directory run

```sh
python3 export_parts.py
```

The script uses Python 3 and the SolidCraft CLI. It searches PATH and the standard macOS app location. Set `SOLIDCRAFT_CLI` to the executable path for another installation.

The top level of [STEP](STEP/) and [STL](STL/) contains matching files for the 15 printed parts in the raised configuration and the separate M6 insert test plate. Export uses the saved base configurations assembly and test plate in [Parametric](../Parametric/). It preserves model coordinates. Orient parts in the slicer before printing.

The script checks each STEP for a single solid and each binary STL for paired mesh edges before replacing the named files. The CAD sources remain unchanged.
