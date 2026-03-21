# ⚡ Gridium Protocol

> **A decentralized, AI-governed energy microgrid powered by zero-knowledge cryptography.**

[![React](https://img.shields.io/badge/React_18-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)](https://reactjs.org/)
[![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![Solidity](https://img.shields.io/badge/Solidity-e6e6e6?style=for-the-badge&logo=solidity&logoColor=black)](https://soliditylang.org/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org/)
[![DDPG](https://img.shields.io/badge/AI-DDPG_Agent-FF6F00?style=for-the-badge)](https://arxiv.org/)
[![ZK](https://img.shields.io/badge/ZK-Groth16_SNARKs-8A2BE2?style=for-the-badge)](https://zips.z.cash/protocol/groth16.pdf)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

---

## 🌍 The Problem: The Trilemma of Decentralized Energy

Traditional power grids are fragile and centralized. If a single power plant fails, the city goes dark. And if you generate your own solar energy, selling it directly to your neighbor is practically impossible — legacy infrastructure and intermediaries stand in the way.

**Gridium fixes this.** We turn neighborhoods into self-sustaining, autonomous micro-economies. But balancing a live *physical* grid without a central authority creates three massive, interdependent problems. Here's exactly how we solved each one:

---

## 🛠️ Architecture: Three Interlocking Systems

### ① The Market — ERC-20 Automated Market Maker (AMM)
To allow houses to trade power instantly without a middleman, we built an AMM on-chain following the `x · y = k` constant-product bonding curve.

- Nodes with **solar surplus** automatically inject power into the liquidity pool and receive USDC
- Nodes that **need power** buy it instantly at a market-determined price
- No order books, no intermediaries, no settlement delays

### ② The Brain — DDPG Reinforcement Learning Agent
Energy is *physical*. If everyone buys from the AMM simultaneously at 6:00 PM, the grid blacks out. A static fee schedule cannot prevent this.

We trained a **Deep Deterministic Policy Gradient (DDPG)** agent that acts as an autonomous grid controller:

- Continuously monitors real-time grid state: load, battery SoC, generation forecasts
- Dynamically adjusts AMM swap fees as a **control signal** to protect reserves during demand spikes
- Learns optimal policies across thousands of simulated grid-stress scenarios

> This is a novel application of DDPG — using swap-fee economics as a physical infrastructure control mechanism, not just a financial parameter.

### ③ The Shield — Groth16 zk-SNARKs
Trading energy on a public blockchain exposes dangerous metadata. If an observer can see your house consumes zero power, a burglar knows you're on vacation.

We implemented **Groth16 Zero-Knowledge Proofs** as the settlement layer:

- Nodes generate cryptographic proofs of physical energy surplus **entirely off-chain**
- The on-chain verifier checks the math — and settles the trade — without ever learning the node's location or raw telemetry
- A **Slash Registry** detects and permanently bans nodes that attempt to inject fraudulent energy data

---

## 🖥️ Command Center — Four Operational Views

| View | Description |
|---|---|
| **① Macro Grid Topology** | Live 3D visualization of 15 autonomous Prosumer nodes trading peer-to-peer around the central AMM router |
| **② AMM Trading Floor** | Real-time candlestick charts of the AI's fee adjustments, the `x·y=k` bonding curve, and the ZK-liquidity deposit engine |
| **③ Prosumer Terminal** | Individual node telemetry with the Auto-Gridium Agent's live decision matrix evaluating battery levels and market prices |
| **④ ZK Settlement Terminal** | Cryptographic security checkpoint with live Groth16 proof verification and the on-chain Slash Registry |

---

## 📊 Dataset & Simulation

- **15 Prosumer Nodes** — real solar generation profiles
- Residential load consumption patterns
- Battery State of Charge (SoC) telemetry streams
- Weather-correlated generation forecasts
- Live trading price history

---

## 🔬 What Makes Gridium Novel

Most blockchain projects apply smart contracts to **financial abstractions** — tokens, derivatives, governance. Gridium applies them to **watts and kilowatt-hours**.

The critical innovation is the **DDPG × Groth16 coupling**:

- The DDPG agent controls a *physical* system by manipulating an *economic* parameter (swap fee)
- zk-SNARKs bridge the trust gap between physical-world sensor data and on-chain settlement

No central operator. No trusted oracle. No privacy leakage. The protocol is self-governing.

---

## 📈 Market Context

The global grid infrastructure is failing under the weight of renewable integration. Decentralized Energy Resources (DERs) are not a niche — they are the direction of the entire industry.

Gridium sits at the intersection of **DePIN (Decentralized Physical Infrastructure Networks)**, **peer-to-peer energy trading**, and **privacy-preserving settlement** — a combination with no direct competition in the current market.

---

## 🧰 Full Tech Stack

**Frontend & Visualization**
- React 18 + TypeScript — type-safe component architecture
- Three.js / React Three Fiber — 3D microgrid live visualization
- Framer Motion — animation and transitions
- Tailwind CSS — utility-first styling
- Zustand — lightweight global state management
- WebSocket — real-time data streaming

**Blockchain & Cryptography**
- Solidity — smart contract development
- Hardhat — local development environment and testing
- Ethers.js — blockchain interaction layer
- Groth16 — zk-SNARK proof system for private settlement

**AI / ML Engine**
- Python 3.8+ — agent training environment
- PyTorch — deep learning framework
- DDPG — Deep Deterministic Policy Gradient agent
- OpenAI Gym — custom microgrid simulation environment

---

## 🚀 Getting Started

### Prerequisites

| Tool | Version |
|---|---|
| Node.js | v18+ |
| Python | 3.8+ |
| Yarn / npm | latest |
| Hardhat | latest |

### ⚡ One-Command Launch (Recommended)

Install Python dependencies:
```bash
pip install -r requirements.txt
```

Start everything:
```bash
python app.py
```

> The master launcher automatically checks for `node_modules`, installs missing dependencies, and boots the AI simulation engine and interactive dashboard in parallel. No manual configuration required.

### 🔧 Manual / Service-by-Service Setup

Useful for debugging individual services:

```bash
# AI Engine
cd ai-engine && uvicorn main:app

# Backend Gateway
cd backend && node index.js

# Frontend
cd frontend && npm run dev

# Local Blockchain Node
cd blockchain && npx hardhat node
```

---

## 🔐 Security & Privacy Model

| Property | Mechanism |
|---|---|
| No identity leakage | Groth16 ZK proofs hide node location and load data |
| No fake energy data | Cryptographic proof structure makes fabrication computationally infeasible |
| No fraudulent nodes | On-chain Slash Registry permanently bans verified cheaters |
| No single point of failure | AMM + AI agent operate fully on-chain and autonomously |

---

## 👥 Team

| Contributor | Role |
|---|---|
| **[Sanket Deka](https://github.com/sanketdeka)** ⭐ | **Lead Protocol Architect & Frontend Engineering** — Overall system design, 3D Command Center visualization, real-time WebSocket data pipeline, Zustand state architecture, and full frontend integration |
| **Shaunak Rane** | Backend AI & 3D Visualization — DDPG agent training, simulation environment, Python AI engine |
| **Yash Pandit** | Smart Contracts & ZK Implementation — Solidity AMM contracts, Groth16 circuit design, on-chain verifier |

---

## ⚖️ License

MIT License — built during Hackathon Season.

---

<div align="center">

*Gridium isn't just a dashboard. It's a living, breathing, AI-governed economy.*

**⚡ Built at the intersection of AI, cryptography, and energy systems engineering ⚡**

</div>
