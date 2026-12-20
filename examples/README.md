# TerminusECE Examples Gallery

This directory contains turnkey examples and models across all six core disciplines supported by Terminus:

| Discipline | Example File | Subsystem | Description |
| :--- | :--- | :--- | :--- |
| **Circuit Simulation** | `circuit_rc_filter.tckt` | Analog Devices LTspice | 2nd-order RC low-pass filter with AC frequency sweep & Bode plot |
| **KiCad EDA & PCB** | `kicad_555_timer.tkcad` | KiCad 8.0/10.0 | Astable 555 timer schematic, PCB placement, DRC check, and Gerber output |
| **Dynamic Systems** | `dynamic_pid_controller.tmdl` | MathWorks Simulink | Closed-loop PID motor velocity control loop with actuator saturation |
| **Numerical & DSP** | `numerical_dsp_demo.tmat` | MathWorks MATLAB | Signal generation, FFT spectral analysis, and Butterworth filter design |
| **Digital Logic** | `digital_half_adder.tdig` | AMD Xilinx Vivado | Half-adder combinational logic, gate delays, and truth table |
| **Embedded Systems** | `embedded_telemetry.tembed` | Arduino IDE | C++ sensor polling loop streaming telemetry data to ASCII plotter |
| **Batch Automation** | `batch_demo.txt` | Universal CLI | Semicolon/line script running cross-discipline commands |

---

## How to Run Examples

### 1. Direct Script Execution via CLI
```powershell
# Execute batch demo script
terminus run examples/batch_demo.txt

# Or with flag:
terminus -f examples/batch_demo.txt
```

### 2. Loading into Interactive REPL
Launch Terminus into the desired mode and open the file:
```powershell
terminus circuit
Terminus [CIRCUIT] #1 > file open examples/circuit_rc_filter.tckt
Terminus [CIRCUIT] #1 > run .ac dec 10 1Hz 100kHz
```
