<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img alt="Jerry Lee · Senior AI &amp; AI Platform Engineer" src="./assets/hero-dark.svg" width="100%" />
</picture>

</div>

---

### 🗺️ Live System Blueprint · 架構拓撲 × 推進進度 × 技術聚焦

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/blueprint-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/blueprint-light.svg" />
  <img alt="Live System Blueprint v2.0 - Honest 2-Track Architecture and Live Project Status" src="./assets/blueprint-dark.svg" width="100%" />
</picture>

---

### 📦 Public Repositories · 快速直達入口

<table>
  <tr>
    <td width="50%" valign="top">
      <b><a href="https://github.com/DS-Jerry-in-Taiwan/modular-llm-serving">modular-llm-serving</a></b> &nbsp;<code>ACTIVE · 80%</code><br/>
      <sub>單卡 GPU <code>llama.cpp</code> + <code>ComfyUI</code> 共用 FIFO 佇列、SQLite 持久化與離線評測閘門</sub>
    </td>
    <td width="50%" valign="top">
      <b><a href="https://github.com/DS-Jerry-in-Taiwan/agent-workflow-framework">agent-workflow-framework</a></b> &nbsp;<code>v3.8.0</code><br/>
      <sub>L0–L4 五級風險分級與 HITL 抽審，貫穿 Intake → Validate Gate → Release</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <b><a href="https://github.com/DS-Jerry-in-Taiwan/mcp_gateway">mcp_gateway</a></b> &nbsp;<code>v2.2</code><br/>
      <sub>FastAPI + FastMCP「Brain → Gateway → Docker Worker」三層隔離安全閘道</sub>
    </td>
    <td width="50%" valign="top">
      <b><a href="https://github.com/DS-Jerry-in-Taiwan/EA_trade_data_sys">EA_trade_data_sys</a></b> &nbsp;<code>v3.0 · 50 E2E</code><br/>
      <sub>Docker 雙容器 Wine/MT5 報價閘道（UDS NDJSON ＋ Postgres ETL ＋ Grafana）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <b><a href="https://github.com/DS-Jerry-in-Taiwan/EdgeGuard">EdgeGuard</a></b> &nbsp;<code>ACTIVE</code><br/>
      <sub>GPU / Edge vLLM 自動化部署、效能基線壓測與異常自動回滾監控</sub>
    </td>
    <td width="50%" valign="top">
      <b><a href="https://github.com/DS-Jerry-in-Taiwan/explain-ladder">explain-ladder</a></b> &nbsp;<code>ACTIVE</code><br/>
      <sub>Karpathy 四級講解自動化管線（短文 → Mermaid 流程圖 → 互動 HTML → Manim 動畫）</sub>
    </td>
  </tr>
</table>

<details>
<summary><b>展開 Visual_Question_Answering、工程原則與核心技術棧</b></summary>

<br/>

#### More Public Repositories
- **[Visual_Question_Answering](https://github.com/DS-Jerry-in-Taiwan/Visual_Question_Answering)** `MVP` — VLM-RAG + ChromaDB + FastAPI，支援以自然語言對話檢索長時數監控影像事件。

#### Engineering Principles
1. **先驗證，再放量（Measure before shipping）** — 無論是混合檢索演算法改版（Golden Set 回歸）還是交易資料閘道（50 項 E2E 測試），都先建立可重現驗證基準。
2. **可控性優於黑盒魔法（Controllability over black-box abstractions）** — 在生產級 LLM 應用中，以狀態機、規則引擎與契約介面貫徹「AI 提供意見，規則做決定」。
3. **為異常預留防線（Design for failure）** — 零停機索引熱切換、SQLite Durable Job State 到 Fail-Closed 熔斷與 Verified ACK，確保異常可安全降級、快速復原。

#### Core Tech Stack
| Domain | Technologies |
| :--- | :--- |
| **AI / LLM & Agent** | Python · PyTorch · ONNX · State Graph / LangGraph · MCP / FastMCP · LiteLLM · Search Grounding · RAG · Golden Set Eval |
| **Search, Streaming & Data** | OpenSearch (Hybrid Search / Alias Hot-Swap / Bulk Ingest) · QuestDB · PostgreSQL · Redis · NATS JetStream · SQLite · ETL |
| **Platform, Cloud & Ops** | FastAPI · Flask · Asyncio · Docker · AWS (Serverless / CloudWatch / ALB) · Prometheus · Grafana · Distributed Tracing · CI/CD |
| **ML, CV & Quant** | XGBoost · Scikit-learn · YOLO · ResNet · OpenCV · Time-Series Analysis · Risk & Quantitative Systems |

</details>

---

### 📈 Engineering Telemetry · 52 週開發脈動

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/telemetry-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/telemetry-light.svg" />
  <img alt="Engineering Telemetry - 52-Week Contribution Velocity and Cadence" src="./assets/telemetry-dark.svg" width="100%" />
</picture>

<div align="right"><sub>Profile Release <code>v2.0.0</code></sub></div>
