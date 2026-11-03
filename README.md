# DaisaNOme Spatial RF Visualizer (`daisanome-visualizer`)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python: 3.9+](https://img.shields.io/badge/python-3.9+-green.svg)](https://www.python.org/)
[![Hardware: Node // 01 Compatible](https://img.shields.io/badge/Hardware-Node%20%2F%2F%2001-orange)](https://luminiaproductions.com/products/node-01/)

Open-source visualization client and telemetry decoder for **DaisaNOme**, the through-wall spatial neural intelligence model engineered by Luminia Sovereign Systems.

---

## 👁️ What is DaisaNOme?

DaisaNOme is a frontier neural architecture engineered to perform **through-wall spatial synthetic vision**. By decoding microarchitectural perturbations in radio frequency (RF), Sub-GHz carrier reflections, and Wi-Fi Channel State Information (CSI), DaisaNOme reconstructs:
* Real-time kinetic human presence behind drywall, brick, and physical obstacles.
* Respiratory micro-motion (breathing rates at 0.05 Hz sensitivity).
* 2D/3D skeletal trajectory vectors without optical camera lines of sight.

---

## ⚡ Hardware Integration: Node // 01 Tactical Rig

Live physical through-wall sensing requires dedicated RF capture hardware:
* **Node // 01 Tactical RF Interceptor (€349)**: Dual-band Sub-GHz (433 MHz + 868/915 MHz), 13.56 MHz NFC, and 940 nm optical sensors in a sealed SLS PA12 monolithic shell.
* **Encrypted Bus**: Tethers directly via USB-C to the **Luminia Sovereign Phone** running the native DaisaNOme cockpit (`com.luminia.daisanome`).
* **Explore the Hardware**: [luminiaproductions.com/products/node-01/](https://luminiaproductions.com/products/node-01/)

---

## 🚀 Quickstart

### Installation
```bash
git clone https://github.com/luminiaproductions-ai/daisanome-visualizer.git
cd daisanome-visualizer && pip install -e .
```

### Run Radar Simulation
```bash
daisanome-viz --simulate --frames 8
```

---

## 📊 Architecture Pipeline

```
 [Through-Wall Environment] (Human kinetic motion & breathing)
              │
              ▼ (RF reflection / CSI phase perturbations)
 [Node // 01 Tactical Rig] (Dual-band 433/868MHz passive SDR capture)
              │
              ▼ (Encrypted USB-C Tether / 0.00% egress leak)
 [Sovereign Phone] (Titan M2 attested / Sentinel watchdog)
              │
              ▼ (Local neural inference)
 [DaisaNOme Model] ──► [Spatial Doppler Radar Display]
```

---

## 🔗 Official Ecosystem
* Hardware Store: [luminiaproductions.com/store/](https://luminiaproductions.com/store/)
* Architecture Dossier: [luminiaproductions.com/technology/](https://luminiaproductions.com/technology/)
* Developer Platform: [platform.luminiaproductions.com](https://platform.luminiaproductions.com)

---

## License
MIT License. Copyright © 2026 Luminia Sovereign Systems.
