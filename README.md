# Alchitry iCE40 Board Files

Master `.pcf` pin constraint files, Lattice iCEcube2 `.sdc` timing constraints, element `.pcf` pinouts, and open-source starter templates for Alchitry iCE40 FPGA boards (**Alchitry Cu** and **Alchitry Cu V2**).

> **Note:** For Alchitry Artix-7 boards (Au, Au+, Au V2, Pt V2), see [`alchitry/vivado-boards`](https://github.com/alchitry/vivado-boards).

## Supported Boards

| Board | FPGA Part | Package | Clock | Master PCF | Starter Example |
|---|---|---|---|---|---|
| **Alchitry Cu** | `iCE40HX8K` | `CB132` | 100 MHz (`P7`) | [`pcf/alchitry_cu.pcf`](pcf/alchitry_cu.pcf) | [`examples/blinky_cu/`](examples/blinky_cu/) |
| **Alchitry Cu V2** | `iCE40HX8K` | `CB132` | 100 MHz (`P7`) | [`pcf/alchitry_cu_v2.pcf`](pcf/alchitry_cu_v2.pcf) | [`examples/blinky_cu_v2/`](examples/blinky_cu_v2/) |

> **Important:** Alchitry Cu V1 and Cu V2 use the same FPGA package (`iCE40HX8K-CB132`), clock (`P7`), reset (`P8`), USB-UART (`P14`/`M9`), and SPI flash pins, **but differ on `LED2`–`LED7` and the expansion header pinouts**. Be sure to pick the `.pcf` matching your board revision.

### Element PCF Constraints

Ready-to-use `.pcf` constraint files for Alchitry expansion elements are located in [`pcf/elements/`](pcf/elements/):

- **Alchitry Cu (V1):** `io_v1_cu.pcf`, `ft_v1_cu.pcf`
- **Alchitry Cu V2:** `io_v2_cu_v2.pcf`, `ft_v2_cu_v2.pcf`, `ft_plus_v2_cu_v2.pcf`

## Quick Start (Open-Source Toolchain: Yosys + nextpnr-ice40 + Project IceStorm)

Install the [OSS CAD Suite](https://github.com/YosysHQ/oss-cad-suite-build) (or install `yosys`, `nextpnr-ice40`, and `icestorm` via your package manager), then build one of the included blinky examples:

```bash
# For Alchitry Cu V2 (use examples/blinky_cu for Cu V1)
cd examples/blinky_cu_v2
make
```

This runs:
1. `yosys` — synthesizes `top.v` into `build/top.json`
2. `nextpnr-ice40 --hx8k --package cb132 --freq 100` — places and routes using `alchitry.pcf`
3. `icepack` — generates the bitstream `build/top.bin`

### Programming the Board

Flash `build/top.bin` using either:

- **Alchitry Labs / `alchitry-loader`**
- **`iceprog`** (`make prog`)
- **`openFPGALoader`**

## Using with Lattice iCEcube2

1. Create a new iCEcube2 project targeting **`iCE40HX8K`**, package **`CB132`**.
2. Add your Verilog/VHDL sources along with the board `.pcf` (`pcf/alchitry_cu.pcf` or `pcf/alchitry_cu_v2.pcf`, with your used signals uncommented).
3. Add [`sdc/alchitry_cu.sdc`](sdc/alchitry_cu.sdc) as your Synplify/iCEcube2 timing constraint file for the 100 MHz system clock.

## Validation

Run the validation script to verify all `.pcf` files have valid `set_io` syntax, valid CB132 pin coordinates, and no duplicate pins or port names:

```bash
python3 scripts/validate.py
```

## License

MIT License — see [`LICENSE`](LICENSE) for details.
