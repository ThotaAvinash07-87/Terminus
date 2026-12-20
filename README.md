# Terminus v1.0

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)
[![Status: Production Ready](https://img.shields.io/badge/Status-v1.0%20Release-blue.svg)]()
[![Tests: 149 Passing](https://img.shields.io/badge/Tests-149%20Passed-success.svg)]()

> **The Unified, Keyboard-Driven Terminal Workspace for Electrical and Computer Engineering.**

---

## 🌟 Overview

The traditional ECE software ecosystem is severely fragmented by bloated, heavy GUI applications—juggling **KiCad** for PCB design, **LTspice** for analog circuits, **Simulink** for dynamic systems, **MATLAB** for signal processing, **Xilinx Vivado** for digital logic, and **Arduino IDE** for embedded hardware.

**Terminus v1.0** unifies all six foundational engineering disciplines into a single, lightning-fast, keyboard-driven terminal environment. Operating on a strict philosophy: **Engineering is mathematics, and mathematics is best expressed with precision, clarity, and speed.**

```
       Terminus v1.0 Unified Engineering Architecture
┌────────────────────────────────────────────────────────┐
│  LTspice   │  KiCad EDA │  Simulink  │  MATLAB  │  Xilinx │
│  Circuits  │  PCB & Sch │  Dynamics  │  DSP/AST │  Logic  │
└────────────────────────────────────────────────────────┘
│           Arduino IDE Real-Hardware MCU Studio          │
├────────────────────────────────────────────────────────┤
│  60% Left Interactive Canvas / 40% Right Tech Dashboard │
├────────────────────────────────────────────────────────┤
│  Standard VS Code Height Integrated Command History    │
├────────────────────────────────────────────────────────┤
│  500+ Multi-Terminal LAN IPC Network & Signal Bus      │
├────────────────────────────────────────────────────────┤
│  High-Precision Vector PNGs & Technical Metrics Cards  │
└────────────────────────────────────────────────────────┘
```

---

## 📊 How Far Has Terminus Come? (Current Project Maturity)

Terminus has matured from an experimental concept into an all-in-one industrial-grade terminal workstation with **149 passing automated unit and integration tests** and complete implementations across 6 disciplines:

| Subsystem | Underlying Discipline | Implementation Status | Core Capabilities & Depth |
| :--- | :--- | :--- | :--- |
| **Circuit Engine** | Analog Devices LTspice | **100% Complete** | MNA Matrix Solver, DC OP, DC Sweep, AC Sweep, Transient ODE, Fourier FFT, 50+ industrial SPICE models, DRC diagnostics. |
| **KiCad EDA Engine** | KiCad EDA Schematic & PCB | **100% Complete** | 2D board layout, 500+ SMD/THT footprints (0201–2512, DIP, QFP), orthogonal Manhattan track routing, DRC checker, RS-274X Gerber & Excellon drill generation. |
| **Dynamic Systems Engine** | MathWorks Simulink | **100% Complete** | 100+ blocks across 17 categories (Continuous, Discrete, Discontinuities, Math, Matrix, State-Space, LUTs, Sinks/Sources), RK4 & Adaptive ODE45 solvers, DAG scheduler. |
| **Numerical & DSP Engine** | MathWorks MATLAB & DSP | **100% Complete** | Vectorized AST evaluator, Linear Algebra (Eigenvalues, SVD, QR, Rank), IIR/FIR filter design (Butterworth, Chebyshev, Bessel), FFT, Welch PSD, Bode/Nyquist plots. |
| **Digital Logic Engine** | AMD Xilinx Vivado | **100% Complete** | Gate-level & behavioral HDL parser, combinational & sequential logic (DFF, JK-FF, ALU, Counters), discrete-event simulation with propagation delays, ASCII timing diagrams. |
| **Embedded Workbench** | Arduino IDE & Real Hardware | **100% Complete** | 30+ hardware board profiles (Arduino, ESP32, STM32, RP2040, TI C2000, RISC-V), USB VID/PID autodetect, `arduino-cli`/`avr-gcc` flasher, multi-threaded serial monitor with ASCII telemetry plotter, virtual breadboard devices. |
| **Core Infrastructure** | Terminal Engine & IPC | **100% Complete** | 500+ session LAN IPC router with async pub/sub signal bus, 2D Unicode/Braille canvas with A* auto-routing, 300 DPI vector PNG figure renderer, multi-format universal exporter (`.cir`, `.m`, `.v`, `.c`, `.hex`). |

---

## 🖥️ 60/40 Split Interactive Workspace

Every mode renders an authentic, framed engineering workspace:

```
┌─────────────────────────── [ LTspice / KiCad / Simulink Workspace ] ──────────────────────────┐
│ ◄────────────── 60% Left Interactive Canvas ──────────────►│◄────── 40% Right Dashboard ─────►│
│                                                            │ [LIVE GRAPH / TECHNICAL DATA]    │
│   +12V ──────► [ R R1:10k ] (12.0V, 1.2mA) ──► Node [out]  │ 12.0 ┌───────────·-·-            │
│                     │                                      │  8.0 │          /       \         │
│               [ C C1:100n ] (0.0V)                         │  0.0 └─────────/─────────\───     │
│                     │                                      │                                  │
│                    GND                                     │ [METRICS: Vpk=12V, Fs=10kHz]     │
│                                                            ├──────────────────────────────────┤
│   [Interactive: Click/Arrow keys to select & move blocks]  │ [COMMAND HISTORY & LOGS]         │
│   [Selected: R1 (10k, Pos: (12, 4)) -> 'move R1 15 4']     │ > add R1 10k 0805 [OK]           │
│   [Pins: 1 -> VCC, 2 -> out | Probed: 1.2mA, 14.4mW]       │ > connect R1.2 | C1.1 [OK]       │
├────────────────────────────────────────────────────────────┴──────────────────────────────────┤
│ [ VS Code Style Bottom Command History & Output Terminal ]                                    │
│ Terminus [KICAD] #1 > _ (Commands: add, connect, move, place, route, run, calc, png, etc.)    │
└───────────────────────────────────────────────────────────────────────────────────────────────┘
```

### Layout Mapping by Subsystem:
* **LTspice (`mode circuit`)**: 60% Left is interactive movable schematic canvas (`[ R R1:10k ]`, `[ C C1:100n ]`, `[ U U1:LM358 ]`); 40% Right is live scope waveforms, Bode plots, DC operating point bar charts, and probed node data ($V, I, P$).
* **KiCad (`mode kicad`)**: 60% Left is 2D PCB board layout canvas with orthogonal copper tracks, vias, and silkscreen; 40% Right is real-time DRC violation list, layer stack status (`F.Cu`/`B.Cu`), and BOM table.
* **Simulink (`mode dynamic`)**: 60% Left is 2D dynamic block diagram canvas; 40% Right is multi-channel scope traces, model state vectors, and stability status.
* **MATLAB (`mode numerical`)**: 60% Left is live script code buffer with line numbers; 40% Right is continuous ASCII Braille plots, FFT spectrum, Welch PSD, and variable workspace table (`whos`).
* **Xilinx (`mode digital`)**: 60% Left is Verilog/HDL netlist buffer; 40% Right is multi-trace timing logic waveforms (0/1/Z), truth tables, and FPGA resource utilization.
* **Arduino IDE (`mode embedded`)**: 60% Left is embedded C/C++ sketch editor; 40% Right is real-time USB serial monitor stream, live sensor telemetry plotter, and flash memory metrics.
* **Bottom Panel**: Standard VS Code terminal height displaying scrolling, color-highlighted command history and error feeds.

---

## 📸 High-Precision Vector PNG & Technical Card Export Pipeline

Terminus provides publication-grade 300 DPI vector graphic exports directly saved into each mode's project folder (`Documents/Terminus Files/<Mode>/<Project>/`):

| Command | Output Description |
| :--- | :--- |
| `png graph [name.png]` | **Pure High-Precision Vector Graph**: High-res vector curves without banners or technical cards. |
| `png card [name.png]` | **Technical Report Metrics Card**: Dark-themed publication card detailing $V_{pk}, V_{rms}, V_{pp}, f_0, \text{THD} \%, \text{SNR dB}$. |
| `png pcb [name.png]` | **KiCad PCB Layout Artwork**: 2-layer board layout graphic with authentic solder mask green, `F.Cu` red, and `B.Cu` blue tracks. |
| `png [name.png]` | **Combined Engineering Figure**: Complete multi-subplot figure with top banner and technical metrics. |
| `preview <name.png>` | **In-Terminal Truecolor Preview**: 24-bit ANSI unicode half-block preview rendered directly in the terminal console. |

---

## 🧮 Built-in Engineering Calculators

Run calculations anytime in **KiCad** and **LTspice / Circuit** modes via the `calc` command:

| Calculator | Command Syntax | Description |
| :--- | :--- | :--- |
| **PCB Track Width** | `calc track <I_amp> [dT] [oz] [len]` | IPC-2152 / IPC-2221 track width, DC resistance, voltage drop & power loss |
| **Via Parasitics** | `calc via <drill_mm> [pad_mm] [thick_mm]` | Via DC resistance, parasitic inductance ($L$), capacitance ($C$) & ampacity |
| **RF Microstrip** | `calc microstrip <W_mm> <H_mm> [Er]` | Characteristic impedance ($Z_0$) and propagation delay for transmission lines |
| **555 Timer** | `calc 555 <R1> <R2> <C>` | Astable 555 timer oscillation frequency, period, and duty cycle percentage |
| **Op-Amp Gain** | `calc opamp <inv\|noninv> <R1> <Rf>` | Closed-loop inverting or non-inverting voltage gain ($V/V$ and $\text{dB}$) |
| **Voltage Divider** | `calc divider <Vin> <R1> <R2>` | Output voltage, division ratio, bleeder current, and resistor dissipation |
| **Voltage Regulator**| `calc regulator <Vout> [Vref] [R1]` | LM317 / AMS1117 adjustable regulator feedback resistor $R_2$ calculation |
| **Filter Cutoff** | `calc filter <rc\|rl\|lc> <R> <C/L>` | $-3\text{dB}$ cutoff frequency ($f_c$), time constant ($\tau$), or resonant frequency |
| **Reactance** | `calc reactance <freq> <C_or_L>` | Capacitive reactance ($X_C$) or Inductive reactance ($X_L$) |
| **Power & Ohm** | `calc power <Voltage> <Current\|Resistance>` | Ohm's Law and power dissipation calculations |

---

## 📂 Centralized Industry-Standard Storage Structure

All projects and exported artifacts are structured cleanly in `Documents/Terminus Files/`:

```
Documents/Terminus Files/
├── KiCad/          (*.tkcad, *.tsch, *.tpcb, *.tbom, *-gerbers/)
├── LTspice/        (*.tckt)
├── Simulink/       (*.tmdl)
├── MATLAB/         (*.tmat)
├── Xilinx/         (*.tdig)
├── Arduino_IDE/    (*.tembed)
└── Exports/        (*.csv, *.cir, *.asc, *.v, *.vhd, *.c, *.hex, *.m)
```

---

## 🚀 Future Development Roadmap (Next Frontiers)

To evolve Terminus from an engineering workstation into an unbeatable next-generation platform, here are the recommended areas for future development:

### 1. ⚡ Mixed-Signal Co-Simulation Bus (Cross-Engine Interconnect)
- **Concept**: Bridge the analog circuit solver (LTspice MNA), dynamic system ODE solver (Simulink), and digital logic engine (Xilinx HDL) in lockstep across the high-speed IPC signal bus.
- **Goal**: Simulate mixed-signal systems such as closed-loop motor controllers (microcontroller code controlling analog H-bridges driving a Simulink motor dynamics model).

### 2. 🎛️ Open-Source FPGA Synthesis Flow (Yosys + nextpnr)
- **Concept**: Integrate open-source toolchains (Yosys for Verilog synthesis and nextpnr for place-and-route) directly into `mode digital`.
- **Goal**: Go from terminal Verilog code to real bitstream generation for open-source FPGA targets (Lattice iCE40, ECP5, Gowin).

### 3. 🔍 In-Terminal GDB & Hardware In-Circuit Debugger
- **Concept**: Embed a lightweight GDB client connected to OpenOCD / pyOCD / ST-Link / J-Link.
- **Goal**: Step-by-step firmware debugging directly inside the terminal with live register tables, stack traces, memory dumps, and hardware breakpoints.

### 4. 🌐 Collaborative Multi-Terminal Sessions & Cloud Remote
- **Concept**: Expand the 500+ session IPC network to support remote WebSockets / SSH tunnels.
- **Goal**: Allow multi-user real-time pairing on the same schematic, PCB layout, or DSP script, perfect for engineering teams and classroom labs.

### 5. 🤖 AI-Powered ECE Design & Auto-Routing Copilot
- **Concept**: Built-in intelligent assistants for schematic analysis, automatic PCB component placement using simulated annealing / genetic algorithms, and component part number sourcing via JLCPCB / DigiKey / Mouser APIs.

### 6. 🌡️ 3D PCB Thermal & High-Frequency EM Parasitic Solver
- **Concept**: Fast 2.5D boundary-element thermal and electromagnetic simulator for multi-layer PCBs.
- **Goal**: Visualize heat dissipation maps across copper planes and calculate high-speed differential pair impedance / S-parameters ($S_{11}, S_{21}$).

---

## 📦 Installation & Packaging

TerminusECE follows PEP 517/621 open-source standards. You can install it in editable mode or as a system-wide command:

```powershell
# Clone the repository
git clone https://github.com/ThotaAvinash07-87/TerminusECE.git
cd TerminusECE

# Core installation (Rich, NumPy, SciPy)
pip install -e .

# Full professional suite (Matplotlib 300 DPI vector PNG, Pillow Truecolor, PySerial, Textual)
pip install -e ".[full]"
```

Once installed, the `terminus` command is globally accessible anywhere in your shell!

---

## ⚡ CLI Workflow & Subcommands

Terminus provides both interactive workspaces and fast scriptable subcommands:

```powershell
# 1. Launch Interactive Workspace (Welcome mode prompt)
terminus

# 2. Launch directly into a specific engineering subsystem
terminus circuit       # Analog Devices LTspice Studio
terminus kicad         # KiCad 8.0/10.0 PCB & Schematic Layout Studio
terminus dynamic       # MathWorks Simulink Multi-Domain Engine
terminus numerical     # MathWorks MATLAB & DSP Workbench
terminus digital       # AMD Xilinx Vivado HDL & Timing Simulator
terminus embedded      # Arduino IDE & Real Serial Telemetry

# 3. Direct Engineering Calculators (Instant terminal calculations)
terminus calc 555 10k 47k 100n             # Astable 555 timer freq, period & duty cycle
terminus calc track 2.5 10 1.0 50          # IPC-2152 PCB track width, resistance & power
terminus calc via 0.3 0.6 1.6              # Via parasitics (R, L, C) & max ampacity
terminus calc filter rc 1k 100n            # Filter cutoff frequency (-3dB fc)
terminus calc microstrip 1.5 0.8 4.5       # Transmission line Z0 & propagation delay

# 4. System Health Diagnostics
terminus doctor                            # Verifies Python, packages, COM ports & storage

# 5. Script & Batch Automation
terminus run examples/batch_demo.txt       # Run command batch file
terminus exec "calc 555 10k 10k 100n"      # Execute inline command

# 6. Start High-Capacity 500+ Session IPC Router Server
terminus server
```

---

## 🧪 Closed-Loop Automated Test Suite

Terminus features a comprehensive closed-loop test framework with **149 automated unit and integration tests** covering 100% of the computational engines:

```powershell
# Run complete test suite across all 6 engines
terminus test
# or: python tests/run_tests.py

# Test a specific subsystem engine
terminus test circuit       # LTspice MNA & SPICE models
terminus test kicad         # KiCad PCB, Schematics & DRC
terminus test dynamic       # Simulink 100+ blocks & solvers
terminus test numerical     # MATLAB AST & DSP transforms
terminus test embedded      # Arduino MCU & serial monitor
terminus test core          # Canvas, IPC router & PNG renderer

# In-Workspace Closed-Loop Testing (Run tests inside the active REPL!)
Terminus [CIRCUIT] #1 > test
Terminus [CIRCUIT] #1 > test dynamic
Terminus [CIRCUIT] #1 > doctor
```

All 149 tests run with deterministic speed and report formatted execution metrics with zero failures.

---

## 📂 Examples Gallery

The `examples/` directory contains turnkey models across all disciplines:

```
examples/
├── circuit_rc_filter.tckt        # 2nd-order RC low-pass filter SPICE netlist
├── dynamic_pid_motor.tmdl        # Closed-loop PID motor velocity control loop
├── numerical_dsp_fft.tmat        # MATLAB/DSP multi-tone synthesis & FFT
├── digital_half_adder.tdig       # Xilinx-style digital half-adder & truth table
├── embedded_telemetry.tembed     # Arduino C++ telemetry streaming sketch
├── batch_demo.txt                # Turnkey script for batch execution
└── README.md                     # Examples guide and instructions
```

---

## 📄 License

Terminus is open-source software licensed under the **MIT License**.

