<div align="center">

# 李岳駿 Jerry Lee

**資深 AI 工程師 · AI 平台工程師 ｜ Senior AI & AI Platform Engineer**

*LLM Applications · Hybrid Vector Search · MLOps & Distributed Systems*

[![Experience](https://img.shields.io/badge/Experience-7%2B%20Years-0f4c81?style=flat-square)](#about-me)
[![Certification](https://img.shields.io/badge/Anthropic-Claude%20Certified%20Architect%20(Professional)-d97706?style=flat-square)](#credentials--contact)
[![Location](https://img.shields.io/badge/Location-Taiwan%20(Remote%20%2F%20Hybrid)-059669?style=flat-square)](#credentials--contact)
[![Email](https://img.shields.io/badge/Contact-workmk666%40gmail.com-334155?style=flat-square)](mailto:workmk666@gmail.com)

</div>

---

## About Me

擁有 **7+ 年**從商業數據分析、金融風控、邊緣電腦視覺到企業級 **LLM / AI Agent 與 AI 平台**的端到端工程實戰經驗（國立臺北大學經濟學研究所碩士）。

專注把 AI 模型與 Agent 工作流做成**可驗證、可觀測、控成本、能安全降級**的生產系統：
- **可控的 LLM 與 Agent 工作流**：狀態機編排（State Graph）、Search Grounding、多層規則閘門與推論成本治理。
- **大規模搜尋與資料底座**：OpenSearch 雙軌混合檢索（關鍵字 + 語意向量）、零停機索引別名熱切換、Bulk Ingest 與 Golden Set 自動化評估。
- **高併發後端與即時時序系統**：金融交易風控微服務（日均 20 萬+ 筆請求）、邊緣端即時影像推論（`<50ms`、NATS / QuestDB）與容器化量化資料閘道。

> *Senior AI & AI Platform Engineer (M.A. in Economics, 7+ years across e-commerce analytics, financial fraud detection, low-latency edge CV, and production LLM/Search platforms). Focused on measurable quality gates, controllability, and resilient system design.*

---

## Engineering Principles

1. **先驗證，再放量（Measure before shipping）** — 無論是百萬級搜尋演算法改版（Golden Set 回歸管線）還是交易資料閘道（50 項 E2E 自動化測試），都先建立可重現的驗證基準，不憑感覺上線。
2. **可控性優於黑盒魔法（Controllability over black-box abstractions）** — 在生產級 LLM 應用中，優先以明確狀態機、規則引擎、契約介面與限流治理取代難以除錯的過度封裝框架。
3. **為異常預留防線（Design for failure）** — 從零停機索引熱切換、斷點續傳資料管線，到量化交易的 Fail-Closed 風控中止與授權恢復（Verified ACK），確保系統面對異常時能安全降級、快速復原。

---

## Featured Public Repositories

以下皆為公開可檢視之個人工程與系統實驗專案：

### 🤖 AI Platform · Serving · Agent Orchestration

| Repository | 解決痛點與核心架構亮點 | 關鍵技術 |
| :--- | :--- | :--- |
| **[modular-llm-serving](https://github.com/DS-Jerry-in-Taiwan/modular-llm-serving)** | **單 GPU 多引擎常駐推論服務**：以單一 FIFO Admission Queue 與 Resident Supervisor 協同管理文字（`llama.cpp`）與影音（`ComfyUI`）引擎切換，實作 SQLite Durable Job State、Token/Context Budget、冪等取消、LLMOps 離線閘門與 `MediaClient` 契約解耦。 | `Python` `llama.cpp` `ComfyUI` `SQLite` `LLMOps` |
| **[agent-workflow-framework](https://github.com/DS-Jerry-in-Taiwan/agent-workflow-framework)** | **Agent 工作流編排與發布治理框架（v3.8.0）**：將開發任務劃分 L0–L4 五級風險與 HITL 抽審／強制委派機制，貫穿 `Intake → Routing → Validate Gate → Release Governance` 完整治理鏈路。 | `Agentic Workflow` `Governance` `HITL` `Contract` |
| **[mcp_gateway](https://github.com/DS-Jerry-in-Taiwan/mcp_gateway)** | **MCP 標準地端代理閘道（v2.2）**：基於 Anthropic Model Context Protocol（FastAPI + FastMCP）打造「大腦層 → 閘道層 → 容器化執行層」分離架構，標準化跨容器工具呼叫與安全邊界。 | `FastAPI` `FastMCP` `MCP` `Docker` |
| **[EdgeGuard](https://github.com/DS-Jerry-in-Taiwan/EdgeGuard)** | **邊緣 AI 推論自動化驗證與效能監控平台**：整合 GPU 推論環境（vLLM）、量化模型部署、效能基線壓測檢查、健康探針與自動回滾監控。 | `vLLM` `GPU Profiling` `Docker` `CI/CD` |

### 📊 Streaming · Quantitative Data · Multimodal Tools

| Repository | 解決痛點與核心架構亮點 | 關鍵技術 |
| :--- | :--- | :--- |
| **[EA_trade_data_sys](https://github.com/DS-Jerry-in-Taiwan/EA_trade_data_sys)** | **容器化量化交易報價與分析閘道（v3.0）**：Docker 雙容器隔離 Wine/MT5 與 RPyC Proxy，單一 PID 1 Supervisor 管理 Tick Poller（Unix Domain Socket NDJSON）、背景歷史 Worker（原子發佈 CSV 快取）與 REST/WebSocket Gateway，搭配 PostgreSQL ETL、Grafana 績效儀表板與 **50 項 E2E pytest 測試**。 | `Docker` `RPyC` `Unix Socket` `Flask` `PostgreSQL` `Grafana` `pytest` |
| **[explain-ladder](https://github.com/DS-Jerry-in-Taiwan/explain-ladder)** | **四級講解自動化管線**：實作 Karpathy「Explain Ladder」構想，輸入單一技術主題自動產出 4 層漸進格式——ASD-STE100 短文 → 流程圖 → 互動單頁 HTML → Manim + Piper TTS 動畫解說影片。 | `Python` `Manim` `Piper TTS` `FFmpeg` `Mermaid` |
| **[Visual_Question_Answering](https://github.com/DS-Jerry-in-Taiwan/Visual_Question_Answering)** | **多模態視覺問答與影像檢索 MVP**：結合 VLM-RAG、Chroma 向量資料庫與 FastAPI，支援以自然語言對話快速定位長時數監控錄影中的異常事件與事證片段。 | `VLM-RAG` `ChromaDB` `FastAPI` `Computer Vision` |

---

## Selected Private / In-Progress Systems

> 以下為目前持續開發中之私密專案，**面試時可現場展示系統架構、測試與程式碼**：

- **Orbit（v0.8.2 · 事件驅動 Agent 編排平台）**
  將「宣告式業務情境（Scenario）＋規則引擎」與「可替換 AI 執行引擎（Runner / Engine）」徹底解耦；以 **DBOS Durable Runtime** 統一處理等待、重試、資源鎖、Baton 追蹤與 Revision 版本作廢，貫徹 **「AI 提供意見，規則做決定」** 治理原則（目前 `pr_review` 情境於 GitHub 只留言安全模式試運行中）。
- **EA_trade_bot（解耦式策略執行與風控層 · Demo E2E 驗證中）**
  將 FastAPI Gateway 與背景 Signal Runtime 分離，導入 Broker 交易時段日曆合約測試，並實作 **Fail-Closed 異常中止與 Slack Verified ACK 授權恢復機制**。

---

## Core Tech Stack

| 領域 | 核心技術與實踐 |
| :--- | :--- |
| **AI / LLM & Agent** | Python · PyTorch · ONNX · State Graph / LangGraph · Anthropic MCP · LiteLLM · Search Grounding · RAG · Golden Set Evaluation |
| **Search, Streaming & Data** | OpenSearch (Hybrid Search / Alias Hot-Swap / Bulk Ingest) · QuestDB · PostgreSQL · Redis · NATS JetStream · SQL · ETL |
| **Backend, Cloud & Observability** | FastAPI · Flask · Asyncio · Docker · LXD · AWS (Serverless / CloudWatch / ALB) · Prometheus · Grafana · Distributed Tracing · CI/CD |
| **ML, Computer Vision & Quant** | XGBoost · Scikit-learn · YOLO · ResNet · OpenCV · Time-Series Analysis · Risk & Quantitative Modeling |

---

## Credentials & Contact

- **專業認證**：`Claude Certified Architect - Professional`（Anthropic · 2026/07 ~ 2027/07）
- **學歷背景**：國立臺北大學 經濟學研究所 碩士（M.A. in Economics）｜TOEIC 750
- **聯絡信箱**：[workmk666@gmail.com](mailto:workmk666@gmail.com)
