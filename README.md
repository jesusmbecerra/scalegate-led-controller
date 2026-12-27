# ScaleGate LED Controller

[![Platform](https://img.shields.io/badge/platform-Raspberry%20Pi%20%7C%20Linux%20ARM64-c51a4a?style=flat-square)]()
[![Stack](https://img.shields.io/badge/backend-Python%20%2B%20libgpiod-3776ab?style=flat-square)]()
[![Interface](https://img.shields.io/badge/HMI-Local%20Web%20%2B%20PIN-0ea5e9?style=flat-square)]()
[![Status](https://img.shields.io/badge/status-MVP%20in%20progress-f59e0b?style=flat-square)]()

**Industrial weighbridge traffic control (`PARE` / `SIGA`) & synchronized local Web HMI for large-format LED displays.**

Designed under the **Problem -> Project -> Product** methodology for **Grupo San Simón** (palm oil extraction plant weighbridge operations in Santa Bárbara del Zulia, Venezuela) and engineered by **Bectronix (Industrias Bectronix C.A.)**.

---

## Why This Exists (Real-World Bottleneck)

In palm oil processing plants, trucks carrying Fresh Fruit Bunches (FFB) must cross a heavy weighbridge before and after unloading to reconcile tonnage. Unclear entry signaling creates queuing delays, premature maneuvers, and operational friction.

**ScaleGate LED** replaces ad-hoc signaling with a deterministic, battery-backed local controller driving a **1.92 m x 0.96 m RGB P5 LED display (384 x 192 px, 2:1 aspect ratio)** via **Novastar TB20 (HDMI)**, paired with physical pushbuttons and a PIN-protected local Web HMI.

---

## Architecture Overview

```text
+-----------------------+        +-----------------------------------+
|  Physical Buttons     |        |  Local Web HMI (Phone / Laptop)   |
|  (Red: PARE, Green:   |        |  - PIN Auth (backend-validated)   |
|   SIGA, active-low)   |        |  - Live state / output mirror     |
+-----------+-----------+        +-----------------+-----------------+
            |                                      |
            v (GPIO / libgpiod)                    v (REST / WebSocket)
+----------------------------------------------------------------------+
|                 Raspberry Pi Edge Controller (systemd)               |
|  [ Single Source of Truth State Machine ]  -->  [ Audit Log ]        |
|           |                                 -->  [ Heartbeat ]       |
+-----------+----------------------------------------------------------+
            | HDMI (384x192 mapped)          | Audio cue (beep / voice)
            v                                v
+-----------------------+        +-----------------------------------+
|  Novastar TB20        |        |  Alert Audio Output               |
|  UTP -> Receiving     |        |  (Operator / gate reinforcement)  |
|  Cards -> 1.92x0.96m  |        +-----------------------------------+
+-----------------------+
