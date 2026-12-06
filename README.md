<div align="center">

<img src="assets/electronics-banner.svg" alt="Pallavi Behura — RTL design, verification and AI hardware" width="100%" />

# PALLAVI BEHURA

**B.Tech ECE · Digital Hardware · RTL Design · Design Verification · AI/ML Accelerators**

<p>
  <img src="https://img.shields.io/badge/FOCUS-RTL%20%26%20IP%20DESIGN-2563EB?style=for-the-badge" alt="RTL and IP Design" />
  <img src="https://img.shields.io/badge/FOCUS-SYSTEMVERILOG%20%26%20UVM-7C3AED?style=for-the-badge" alt="SystemVerilog and UVM" />
  <img src="https://img.shields.io/badge/FOCUS-AI%20HARDWARE-DB2777?style=for-the-badge" alt="AI Hardware" />
  <img src="https://img.shields.io/badge/FOCUS-COMPUTER%20ARCHITECTURE-0891B2?style=for-the-badge" alt="Computer Architecture" />
</p>

<p>
  <a href="https://github.com/pallavibehurageek-cyber"><img src="https://img.shields.io/badge/GitHub-Projects-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub" /></a>
  <a href="https://www.linkedin.com/in/pallavi-behura-547329214/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:pallavibehurageek@gmail.com"><img src="https://img.shields.io/badge/Email-Contact-EA4335?style=flat-square&logo=gmail&logoColor=white" alt="Email" /></a>
  <a href="https://pallavibehurageek-cyber.github.io/pallavi-portfolio/"><img src="https://img.shields.io/badge/Portfolio-Explore-7C3AED?style=flat-square&logo=googlechrome&logoColor=white" alt="Portfolio" /></a>
</p>

</div>

---

## 👩‍💻 About

I am an Electronics and Communication Engineering student focused on building **digital hardware, verifying RTL systems, and exploring efficient compute architectures**.

I enjoy taking a design from an architectural idea to working RTL, developing testbenches, debugging waveforms, and examining synthesis and implementation trade-offs. My work spans memory-mapped peripherals, processor-based SoCs, DSP accelerators, systolic arrays, and quantized AI hardware.

**My engineering interests**
- RTL design and IP development using Verilog and SystemVerilog
- Design verification, transaction-based testbenches, assertions and functional coverage
- RISC-V architecture, SoC integration and AMBA interfaces
- FFT/IFFT, systolic compute and fixed-point datapaths
- AI/ML hardware, low-bit quantization and hardware-aware optimization
- FPGA implementation, synthesis, timing and PPA analysis

> **Build the architecture → Implement the RTL → Verify the behavior → Measure the hardware.**

---

## 🚀 Featured Projects

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <h3>🧮 8×8 Weight-Stationary Systolic Array</h3>
      <p><strong>SystemVerilog · 64 PEs · RTL-to-GDS exploration</strong></p>
      A 64-processing-element matrix-compute architecture using weight-stationary dataflow and multiply-accumulate processing.
      <ul>
        <li>Self-checking simulation with repository-reported 80/80 directed checks passing.</li>
        <li>Explores physical-design flows across SkyWater 130 nm, ASAP7 and IHP SG13G2.</li>
        <li>Documents implementation trade-offs and open physical-design issues.</li>
      </ul>
      <a href="https://github.com/pallavibehurageek-cyber/8x8-Weight-Stationary-Systolic-Array"><strong>View repository →</strong></a>
    </td>
    <td width="50%" valign="top">
      <h3>⚡ Continuous-Flow 4096-Point FFT/IFFT</h3>
      <p><strong>Verilog · Radix-16³ · DSP · PPA optimization</strong></p>
      A continuous-flow, ROM-free FFT/IFFT accelerator exploring architecture and implementation optimizations.
      <ul>
        <li>Conflict-free radix-16³ architecture.</li>
        <li>Explores occupancy-driven clock gating and reduced-cycle CORDIC computation.</li>
        <li>Repository documents 15/15 functional tests and comparative area/power estimates.</li>
      </ul>
      <a href="https://github.com/pallavibehurageek-cyber/Jointly-Optimized-Continuous-Flow-4096-Point-FFT-IFFT-Accelerator"><strong>View repository →</strong></a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🖥️ RISC-V SoC with Custom ML Accelerator</h3>
      <p><strong>PicoRV32 · AXI4-Lite · APB · FPGA</strong></p>
      A processor-based SoC integrating a PicoRV32 core, bus bridge, BRAM, fixed-point matrix-multiplication accelerator and APB UART.
      <ul>
        <li>Q4.4 fixed-point 4×4 matrix datapath.</li>
        <li>Memory-mapped peripheral control and bare-metal firmware.</li>
        <li>Repository-reported FPGA timing results.</li>
      </ul>
      <a href="https://github.com/pallavibehurageek-cyber/RISC-V-SoC-Custom-ML-Accelerator"><strong>View repository →</strong></a>
    </td>
    <td width="50%" valign="top">
      <h3>🔬 Hessian-Guided BFP2 Quantization Accelerator</h3>
      <p><strong>SystemVerilog · PyTorch · 2-bit BFP</strong></p>
      An exploration of Hessian-guided weight grouping and low-bit block-floating-point hardware.
      <ul>
        <li>Studies 2-bit BFP quantization and grouping strategies.</li>
        <li>Connects Python/PyTorch experiments with a hardware datapath.</li>
        <li>Reference equivalence and hardware validation are still being developed.</li>
      </ul>
      <a href="https://github.com/pallavibehurageek-cyber/Hessian-Guided-BFP2-Quantization-Accelerator"><strong>View repository →</strong></a>
    </td>
  </tr>
</table>

---

## 🧪 RTL Design & Verification

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <h3>🔷 AXI4-Lite PWM Peripheral</h3>
      <p><strong>Verilog · AXI4-Lite · UVM-oriented verification</strong></p>
      A programmable PWM IP with independent AXI read/write channels, register control, WSTRB handling, breathing mode, status flags and interrupt output.
      <ul>
        <li>RTL and self-checking testbench.</li>
        <li>Separate UVM verification branch with driver, monitor, scoreboard, sequences, assertions, coverage and RAL sources.</li>
        <li>Full UVM/SVA simulator compilation and regression validation remain pending.</li>
      </ul>
      <a href="https://github.com/pallavibehurageek-cyber/AXI4-Lite-PWM-Peripheral-RTL-UVM-Verification"><strong>View repository →</strong></a>
    </td>
    <td width="50%" valign="top">
      <h3>🟠 APB RAM — RTL & UVM Verification</h3>
      <p><strong>SystemVerilog · AMBA APB · Verification</strong></p>
      A 32 × 32-bit memory-mapped APB RAM design with a modular verification environment.
      <ul>
        <li>APB setup/access phase and wait-state scenarios.</li>
        <li>Driver, monitor, scoreboard, assertions and functional-coverage sources.</li>
        <li>Full UVM/SVA simulator regression and coverage sign-off remain to be completed.</li>
      </ul>
      <a href="https://github.com/pallavibehurageek-cyber/APB-RAM-RTL-UVM-Verification"><strong>View repository →</strong></a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🔁 EvoFFT — Stage-Wise Mixed-Precision FFT</h3>
      <p><strong>Python · Verilog · Optimization</strong></p>
      A Python-driven exploration of stage-wise precision assignment and FFT hardware trade-offs.
      <br/><br/>
      <a href="https://github.com/pallavibehurageek-cyber/EvoFFT-StageWise-MixedPrecision-FFT-Optimizer"><strong>View repository →</strong></a>
    </td>
    <td width="50%" valign="top">
      <h3>🧠 MaskCore — CNN Accelerator</h3>
      <p><strong>SystemVerilog · CNN datapath · In progress</strong></p>
      An ongoing exploration of arithmetic masking concepts in a CNN hardware datapath, with functional and implementation evaluation still in progress.
      <br/><br/>
      <a href="https://github.com/pallavibehurageek-cyber/MaskCore-CNN-Accelerator"><strong>View repository →</strong></a>
    </td>
  </tr>
</table>

---

## 🧩 More Digital Design Work

| Project | Focus |
|---|---|
| [Tomasulo Microarchitecture Lab](https://github.com/pallavibehurageek-cyber/Tomasulo-Microarchitecture-Lab) | Reservation stations, reorder buffers, scoreboarding and processor microarchitecture |
| [5-Stage MIPS32 CPU](https://github.com/pallavibehurageek-cyber/RISC-MIPS32-CPU-Verilog) | Pipelined processor RTL |
| [8-bit UART Communication System](https://github.com/pallavibehurageek-cyber/8-bit-RTL-UART-Communication-System) | UART transmitter/receiver and loopback verification |
| [Weighted Round-Robin Arbiter](https://github.com/pallavibehurageek-cyber/Weighted-Round-Robin-Arbiter-Verilog) | Arbitration and grant-control logic |
| [128-Point Fixed-Point FFT](https://github.com/pallavibehurageek-cyber/128-Point-Fixed-Point-FFT-Hardware-Accelerator) | Fixed-point DSP accelerator exploration |

[**Browse all repositories →**](https://github.com/pallavibehurageek-cyber?tab=repositories)

---

## 🛠️ Technical Toolkit

### RTL, Digital Design & Architecture
![Verilog](https://img.shields.io/badge/Verilog-2563EB?style=flat-square)
![SystemVerilog](https://img.shields.io/badge/SystemVerilog-2563EB?style=flat-square)
![VHDL](https://img.shields.io/badge/VHDL-2563EB?style=flat-square)
![RISC-V](https://img.shields.io/badge/RISC--V-334155?style=flat-square)
![AXI4-Lite](https://img.shields.io/badge/AXI4--Lite-0F766E?style=flat-square)
![APB](https://img.shields.io/badge/APB-0F766E?style=flat-square)

FSMs · Datapaths · Memory-mapped peripherals · Fixed-point arithmetic · Bus protocols · Arbitration · Processor/SoC integration

### Verification, Simulation & Implementation
![Vivado](https://img.shields.io/badge/Vivado-CC2936?style=flat-square)
![Icarus Verilog](https://img.shields.io/badge/Icarus_Verilog-334155?style=flat-square)
![GTKWave](https://img.shields.io/badge/GTKWave-334155?style=flat-square)
![Riviera-PRO](https://img.shields.io/badge/Riviera--PRO-334155?style=flat-square)
![Quartus](https://img.shields.io/badge/Quartus-2563EB?style=flat-square)
![Yosys](https://img.shields.io/badge/Yosys-166534?style=flat-square)
![OpenROAD](https://img.shields.io/badge/OpenROAD-334155?style=flat-square)
![Cadence Genus](https://img.shields.io/badge/Cadence_Genus-B91C1C?style=flat-square)

Testbench development · Drivers · Monitors · Scoreboards · Assertions · Functional coverage · Waveform debugging · Synthesis · Timing analysis · PPA evaluation

### Programming & AI/ML
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![C](https://img.shields.io/badge/C-334155?style=flat-square&logo=c)
![C++](https://img.shields.io/badge/C++-334155?style=flat-square&logo=cplusplus)
![MATLAB](https://img.shields.io/badge/MATLAB-E16737?style=flat-square)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)

RISC-V Assembly · GNU Octave · Tcl · Bash · Git · Linux

### Supporting ECE Tools
ANSYS HFSS · Altair FEKO · ESP32 · Arduino · Antenna simulation · Embedded IoT

---

## 🎓 Technical Experience

- **DRDL — Project Intern (two engagements):** Project work included an embedded-system controller, VHDL-based design, UART/RS-232 communication and circuit-level simulation.
- **Embedded IoT Training — IETE Hyderabad Centre:** 30-day technical programme.
- **Technical Achievement:** Second Prize at a national-level technical event.

---

## 📌 Current Engineering Priorities

- Strengthening protocol-level verification for AXI4-Lite and APB peripherals.
- Debugging and validating UVM testbench components in a compatible simulator.
- Developing deeper RTL and microarchitecture skills through RISC-V and accelerator projects.
- Exploring efficient DSP and AI hardware through fixed-point and low-precision architectures.

---

<div align="center">

**Architecture · RTL · Verification · Hardware Optimization**

I aim to build hardware projects with clear design reasoning, meaningful verification, and transparent implementation evidence.

<br/>

<a href="https://github.com/pallavibehurageek-cyber">GitHub</a> ·
<a href="https://www.linkedin.com/in/pallavi-behura-547329214/">LinkedIn</a> ·
<a href="https://pallavibehurageek-cyber.github.io/pallavi-portfolio/">Portfolio</a> ·
<a href="mailto:pallavibehurageek@gmail.com">Email</a>

</div>
