<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img alt="Jerry Lee · Senior AI &amp; AI Platform Engineer" src="./assets/hero-dark.svg" width="100%" />
</picture>

</div>

---

### 📡 Engineering Dispatch · 技術聚焦與近期推進快訊

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/dispatch-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/dispatch-light.svg" />
  <img alt="Engineering Dispatch - Current Technical Focus and Progress" src="./assets/dispatch-dark.svg" width="100%" />
</picture>

---

### 🗺️ System Architecture Map

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/arch-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/arch-light.svg" />
  <img alt="AI Platform &amp; Agent Systems Architecture Map" src="./assets/arch-dark.svg" width="100%" />
</picture>

---

### 📦 Featured Public Systems · 進度與工程亮點

<table>
  <tr>
    <td width="50%" valign="top">
      <b><a href="https://github.com/DS-Jerry-in-Taiwan/modular-llm-serving">modular-llm-serving</a></b>
      &nbsp;<code>ACTIVE · 80%</code><br/>
      <sub>SINGLE-GPU MULTI-ENGINE SERVING</sub><br/><br/>
      <code>████████░░ 80%</code><br/><br/>
      <b>亮點：</b>單卡 GPU 常駐協同管理 <code>llama.cpp</code> 與 <code>ComfyUI</code>，以共用 FIFO Admission Queue、SQLite 任務持久化、Token/Context Budget 與 LLMOps 離線評測閘門避免 OOM 並確保可觀測。
    </td>
    <td width="50%" valign="top">
      <b><a href="https://github.com/DS-Jerry-in-Taiwan/agent-workflow-framework">agent-workflow-framework</a></b>
      &nbsp;<code>v3.8.0 RELEASED</code><br/>
      <sub>AGENT ORCHESTRATION &amp; GOVERNANCE</sub><br/><br/>
      <code>█████████░ 95%</code><br/><br/>
      <b>亮點：</b>將開發任務劃分為 L0–L4 五級風險與 HITL 抽審／強制委派機制，貫穿 <code>Intake → Routing → Validate Gate → Release Governance</code> 完整治理鏈路。
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <b><a href="https://github.com/DS-Jerry-in-Taiwan/mcp_gateway">mcp_gateway</a></b>
      &nbsp;<code>v2.2 RELEASED</code><br/>
      <sub>MCP TOOL SANDBOXING GATEWAY</sub><br/><br/>
      <code>█████████░ 90%</code><br/><br/>
      <b>亮點：</b>基於 FastAPI + FastMCP 打造「Brain → Gateway → Docker Worker」三層隔離架構，標準化跨容器工具呼叫與安全執行邊界。
    </td>
    <td width="50%" valign="top">
      <b><a href="https://github.com/DS-Jerry-in-Taiwan/EA_trade_data_sys">EA_trade_data_sys</a></b>
      &nbsp;<code>v3.0 · 50 E2E</code><br/>
      <sub>QUANTITATIVE DATA GATEWAY</sub><br/><br/>
      <code>██████████ 100%</code><br/><br/>
      <b>亮點：</b>Docker 雙容器隔離 Wine/MT5 與 RPyC Proxy，單一 PID 1 Supervisor 管理 Unix Domain Socket NDJSON Tick 串流、原子 CSV 歷史快取、PostgreSQL ETL、Grafana 與 <b>50 項 E2E pytest</b>。
    </td>
  </tr>
</table>

<details>
<summary><b>展開其餘公開專案（EdgeGuard / explain-ladder / VQA）、工程原則與核心技術棧</b></summary>

<br/>

#### More Public Repositories
- **[EdgeGuard](https://github.com/DS-Jerry-in-Taiwan/EdgeGuard)** `ACTIVE` — 邊緣 AI / GPU vLLM 自動化部署、效能基線壓測與異常回滾監控。
- **[explain-ladder](https://github.com/DS-Jerry-in-Taiwan/explain-ladder)** `ACTIVE` — Karpathy 四級講解自動化管線（ASD-STE100 短文 → Mermaid 流程圖 → 互動單頁 HTML → Manim + Piper TTS 動畫）。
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
