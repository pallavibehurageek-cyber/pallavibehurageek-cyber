<div align="center">

<img src="assets/electronics-banner.svg" alt="Pallavi Behura — RTL design, verification and AI hardware" width="100%" />

# Hi, I'm Pallavi Behura

### Prefinal-Year B.Tech ECE | Class of 2028

**RTL Design · Design Verification · Computer Architecture · DSP & AI Hardware**

I build and verify digital hardware — from bus-connected peripherals and RISC-V systems to FFT, systolic-array and low-precision AI accelerators.

<p>
  <a href="https://www.linkedin.com/in/pallavi-behura-547329214/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:pallavibehurageek@gmail.com"><img src="https://img.shields.io/badge/Email-Contact-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
  <a href="https://pallavibehurageek-cyber.github.io/pallavi-portfolio/"><img src="https://img.shields.io/badge/Portfolio-Explore-7C3AED?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio" /></a>
</p>

</div>

---

## About

I am an Electronics and Communication Engineering undergraduate focused on **digital design, RTL verification, computer architecture, and compute-efficient hardware**.

My workflow moves from architecture and RTL to simulation, debugging, verification, and implementation analysis. I enjoy understanding not only whether a design works, but also its timing, area, power, precision, and security trade-offs.

**Areas I work on**
- Verilog, SystemVerilog and VHDL design
- AMBA AXI4-Lite/APB peripherals and verification environments
- RISC-V processors, SoC integration and memory-mapped hardware
- FFT/IFFT datapaths, fixed-point arithmetic and systolic compute
- Low-precision AI/ML hardware and hardware-aware quantization
- FPGA implementation, synthesis, timing and physical-design exploration

**Current direction:** strengthening RTL/DV fundamentals while exploring DSP accelerators, AI hardware and hardware security. Open to relevant engineering internships and research collaborations.

---

## Selected Engineering Projects

| Project | What I built / explored | Documented results |
|---|---|---|
| **[Continuous-Flow 4096-Point FFT/IFFT Accelerator](https://github.com/pallavibehurageek-cyber/Jointly-Optimized-Continuous-Flow-4096-Point-FFT-IFFT-Accelerator)** | ROM-free radix-16³ architecture with occupancy-driven clock gating, reduced-cycle CORDIC and memory word-length optimization. | 45 nm synthesis: **19.08% lower area**, **7.8% lower latency**, and **+4.4 dB SQNR** versus the reproduced baseline; 15/15 documented functional tests. |
| **[MaskCore — Side-Channel-Aware CNN Accelerator](https://github.com/pallavibehurageek-cyber/MaskCore-CNN-Accelerator)** | Baseline and masked CNN datapaths, shared-mask systolic-array variants, and side-channel analysis flows spanning TVLA, second-order analysis, ADLA and gate-level SDF/glitch-aware evaluation. | Includes 45 nm area/timing collateral and an experimental centre-PE QIF flow. Security conclusions are limited to the evaluated designs and analysis setup. |
| **[Hessian-Guided BFP2 Quantization Accelerator](https://github.com/pallavibehurageek-cyber/Hessian-Guided-BFP2-Quantization-Accelerator)** | PyTorch-based Hessian-weighted block grouping and a SystemVerilog channel-scatter accelerator for 2-bit block floating-point inference. | Software evaluation reports up to **+9.9 percentage points** on ResNet-50 and approximately **+22 points** on Llama 3.2-3B for the documented E0M1 comparisons. Hardware/software decision-rule equivalence remains under evaluation. |
| **[RISC-V SoC with Custom ML Accelerator](https://github.com/pallavibehurageek-cyber/RISC-V-SoC-Custom-ML-Accelerator)** | PicoRV32 RV32IM SoC integrating AXI4-Lite-to-APB, 8 KB BRAM, a Q4.4 matrix accelerator, APB UART and bare-metal firmware. | Vivado implementation documents **158 MHz** maximum frequency and **+3.67 ns WNS**. |
| **[EvoFFT — Mixed-Precision FFT Exploration](https://github.com/pallavibehurageek-cyber/EvoFFT-StageWise-MixedPrecision-FFT-Optimizer)** | NSGA-II-based design-space exploration for stage-wise FP4/FP8 FFT arithmetic and hardware-grounded precision selection. | ZedBoard 1024-point benchmark documents **2,280 LUTs** at **29.62 dB SQNR**. |
| **[8×8 Weight-Stationary Systolic Array](https://github.com/pallavibehurageek-cyber/8x8-Weight-Stationary-Systolic-Array)** | 64-PE MAC array with RTL simulation and RTL-to-GDS physical-design experiments across Sky130, ASAP7 and IHP SG13G2 flows. | Includes timing, area, power and physical-design reports; Caravel integration/precheck work is ongoing. |

---

## RTL Design & Verification

### [AXI4-Lite PWM Peripheral](https://github.com/pallavibehurageek-cyber/AXI4-Lite-PWM-Peripheral-RTL-UVM-Verification)

**Verilog · AXI4-Lite · SystemVerilog · UVM-oriented verification**

- Independent read and write FSMs covering AW, W, B, AR and R channels.
- Memory-mapped control, duty, period and status registers; WSTRB support.
- Fixed-duty and breathing modes, sticky overflow status with write-one-to-clear behavior, and interrupt output.
- Includes an RTL testbench and a separate UVM environment with driver, monitor, scoreboard, sequences, RAL, assertions and coverage sources. Full UVM/SVA simulator validation is documented as pending.

### [APB RAM — RTL & UVM Verification](https://github.com/pallavibehurageek-cyber/APB-RAM-RTL-UVM-Verification)

**SystemVerilog · AMBA APB · Verification**

- 32-word × 32-bit memory-mapped RAM with configurable wait-state behavior.
- Verification components include stimulus, driver, monitor, scoreboard, assertions and functional-coverage sources.
- Covers reset, read/write integrity, wait states, boundary cases and back-to-back transfers. Full UVM/SVA regression status is documented in the repository.

### More RTL & Architecture Work

[Tomasulo Microarchitecture Lab](https://github.com/pallavibehurageek-cyber/Tomasulo-Microarchitecture-Lab) · [5-Stage MIPS32 CPU](https://github.com/pallavibehurageek-cyber/RISC-MIPS32-CPU-Verilog) · [8-bit UART](https://github.com/pallavibehurageek-cyber/8-bit-RTL-UART-Communication-System) · [Weighted Round-Robin Arbiter](https://github.com/pallavibehurageek-cyber/Weighted-Round-Robin-Arbiter-Verilog) · [128-Point Fixed-Point FFT](https://github.com/pallavibehurageek-cyber/128-Point-Fixed-Point-FFT-Hardware-Accelerator)

---

## Technical Toolkit

**HDL & digital design**

![Verilog](https://img.shields.io/badge/Verilog-2563EB?style=flat-square)
![SystemVerilog](https://img.shields.io/badge/SystemVerilog-2563EB?style=flat-square)
![VHDL](https://img.shields.io/badge/VHDL-2563EB?style=flat-square)
![RISC-V](https://img.shields.io/badge/RISC--V-334155?style=flat-square)
![AXI4-Lite](https://img.shields.io/badge/AXI4--Lite-0F766E?style=flat-square)
![APB](https://img.shields.io/badge/APB-0F766E?style=flat-square)

**Verification, FPGA & EDA**

![Vivado](https://img.shields.io/badge/Vivado-CC2936?style=flat-square)
![Icarus Verilog](https://img.shields.io/badge/Icarus_Verilog-334155?style=flat-square)
![GTKWave](https://img.shields.io/badge/GTKWave-334155?style=flat-square)
![Riviera-PRO](https://img.shields.io/badge/Riviera--PRO-334155?style=flat-square)
![Quartus](https://img.shields.io/badge/Quartus-2563EB?style=flat-square)
![Yosys](https://img.shields.io/badge/Yosys-166534?style=flat-square)
![OpenROAD](https://img.shields.io/badge/OpenROAD-334155?style=flat-square)
![Cadence Genus](https://img.shields.io/badge/Cadence_Genus-B91C1C?style=flat-square)

Testbench development · Drivers · Monitors · Scoreboards · Assertions · Functional coverage · Waveform debugging · Synthesis · Timing analysis · PPA evaluation

**Programming, DSP & AI/ML**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![C](https://img.shields.io/badge/C-334155?style=flat-square&logo=c)
![C++](https://img.shields.io/badge/C++-334155?style=flat-square&logo=cplusplus)
![MATLAB](https://img.shields.io/badge/MATLAB-E16737?style=flat-square)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)

RISC-V Assembly · GNU Octave · Tcl · Bash · Git · Linux

---

## Experience & Recognition

- **Project Intern — DRDL:** embedded-system controller work involving VHDL, UART/RS-232 communication and circuit-level simulation.
- **Second Prize — National-Level Technical Event.**
- **IETE Hyderabad Centre:** completed a 30-day Embedded IoT technical programme.

---

## GitHub

<div align="center">
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=pallavibehurageek-cyber&show_icons=true&rank_icon=github&hide_border=true" alt="GitHub statistics" />
  <img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=pallavibehurageek-cyber&layout=compact&langs_count=8&hide_border=true" alt="Most used programming languages" />
</div>

---

<div align="center">

**Architecture · RTL · Verification · Hardware Optimization**

*Design with intent. Verify with evidence. Optimize with measurement.*

[LinkedIn](https://www.linkedin.com/in/pallavi-behura-547329214/) ·
[Portfolio](https://pallavibehurageek-cyber.github.io/pallavi-portfolio/) ·
[Email](mailto:pallavibehurageek@gmail.com)

</div>
