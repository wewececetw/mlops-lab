# mlops-lab

 MLOps 學習專案：4–6 週、每天約 1 小時，從零走到「訓練 → 實驗追蹤 → API → Docker → CI」，加分項再用 Go 寫 API 閘道。

對準職缺：**AB22096** 華碩 2026 校園徵才・AI軟體開發工程師（後端／API／Docker／CI＋AI 模組整合）。本課先蓋「能把小模型服務化」這截；LLM／RAG／向量庫另開線。

導師 skill／rule 對齊 [tutor-skill-kit](https://github.com/wewececetw/tutor-skill-kit)（`course-teacher` → 本課 `mlops-teacher`）。

## 目標產出

一條可重現的小流程：

1. 用 scikit-learn 訓練簡單分類模型  
2. 用 MLflow 追蹤實驗  
3. 用 FastAPI 提供推論 API  
4. Docker 打包 + GitHub Actions 跑測試  
5. （加分）Go 外層閘道 → 呼叫 Python 推論服務  

## 課綱進度

> 程度確認：Python **B**／ML **A**／節奏 **C（偏穩、約 6 週）**。Go 僅在 1–6 過關且有餘力才開。

- [x] **0.** 程度確認（3 題）→ 調整課綱  
- [x] **1.** Python 速成（加長：venv／型別／函式／模組／pytest；對照 PHP）≈ 8–10 天  
- [x] **2.** ML 基礎（從零：分類是什麼 → sklearn → split → 指標）≈ 6–7 天  
- [x] **3.** 實驗追蹤：MLflow ≈ 3–4 天  
- [x] **4.** 模型服務化：FastAPI ≈ 4–5 天  
- [x] **5.** 容器化與 CI：Docker + GitHub Actions ≈ 3–4 天  
- [x] **6.** 進階概念（只介紹）：DVC、模型監控、資料漂移 ≈ 1–2 天  
- [ ] **7.** 加分：Go 速成 → API 閘道（須 1–6 全過＋有餘力）  

### 階段 7 子章（對齊 mini-admin：官方順序＋相鄰併章＋專案任務）

> 觀念順序跟 [W3Schools Go](https://www.w3schools.com/go/index.php)（Get Started → Syntax／Output → Variables／Types → Functions → Structs）；HTTP／JSON／`go test` 用官方標準庫補（W3Schools 較薄）。  
> 對照：**Go ↔ C#／Laravel**（同本課 Python ↔ PHP）。有 C# 底可併章，但**不可跳過 7.1–7.3 直接上 HTTP**。  
> 本階段不教：goroutine／channel／泛型／完整框架（Gin 等）— 閘道用不到。

| 子章 | 觀念 | 對照來源 | 專案任務（`gateway/`） |
|---|---|---|---|
| [x] 7.1 | 環境、`package main`、印出 | Get Started, Syntax, Output | `go version`；Hello `go run` |
| [ ] 7.2 | 變數、型別、函式 | Variables, Data Types, Functions | 小函式（例如拼 health 字串） |
| [ ] 7.3 | struct、`error` 回傳 | Structs；error 慣例（對 C# 例外／Result） | 請求／回應的資料形狀 |
| [ ] 7.4 | `net/http` 伺服器 | 標準庫 HTTP server | `GET /health` 聽 `:8080` |
| [ ] 7.5 | HTTP client（轉打下游） | 標準庫 `http.Get`／Client | 閘道 → Python `GET /health` |
| [ ] 7.6 | JSON＋`POST` 轉打推論 | `encoding/json` | 閘道 → Python `POST /predict` |
| [ ] 7.7 | `go test` 鎖契約 | testing（對 pytest） | 測閘道路由／轉打契約（可 mock／實打本機） |

約 3–5 天（C 節奏、一天一子章可再拆題）；砍範圍時優先保留 7.1→7.6，7.7 可選。

### 節奏原則（C）

- 優先「能講清楚」勝過趕進度；執行節奏：**一天一階段**（卡住隔日續；階段 7 改**一天一子章**）
- 面試金句每階段結束給一句
- 第 7 階段可砍；1–6 流水線不可砍

## 專案結構（會隨階段長出來）

```
mlops-lab/
  src/          # Python：訓練、推論、FastAPI
  tests/        # pytest 等
  models/       # 訓練產出（大型檔預設不進 git）
  gateway/      # （階段 7）Go API 閘道
  docs/handoff.md
```

## 怎麼上課

- 跟 AI 說「開始」或「下一題」  
- 一次只做一題；做完回「題 N 好了」  
- 要方向：「提示」；要完整碼：「看答案」；要代打：「你寫」  
- 過關＝你能逐行解釋程式碼  

## 交接

進度記在 [`docs/handoff.md`](docs/handoff.md)。開新對話請先讓 AI 讀它。
