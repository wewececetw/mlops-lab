# mlops-lab 學習交接

> 這份檔是跨對話的共用狀態。  
> 每階段結束要更新；新對話開場先讀這份。

## 更新時間

2026-12-02

## 學生

Laravel 後端；剛學完 C#／ASP.NET Core；會 Git、Docker、REST。

目標職缺（大概率）：**AB22096 2026校園徵才-AI軟體開發工程師**（北投；API／DB／部署／AI 模組整合）。  
官方投遞：https://recruit.asus.com/ ；104：https://www.104.com.tw/job/8z1os

程度確認：
- Python：**B**（看過／複製跑過，寫不出完整小程式）
- ML：**A**（完全沒概念）
- 節奏：**C 底、執行改「一天一階段」**（能講清楚仍優先；卡住就當日停、隔日續；Go 有餘力才做）

## 進度

- **已完成：** 階段 0、1、2；階段 3 題 1～2（mlflow 安裝／log_param·metric；iris 真實 accuracy 入帳）  
- **進行中：** 階段 3（MLflow）  
- **下一步：** 階段 3 題 3 — `set_experiment`＋`max_depth` 參數  

## 今天／本次

- 開階段 3；venv 已裝 mlflow；產出／更新 `src/mlflow_demo.py`  
- 題 3 已出題、尚未交；約定隔日拚完階段 3（題 3～4，約還 1～2 題）  
- **平行支線：** `rag-lab`（另對話；勿與本課混題）  

## 學生卡過、需鞏固

- venv 對照曾把 activate 想成 composer autoload／install（已釐清）
- 曾把 `PYTHONPATH` 誤當成 `.venv`（已釐清）
- 縮排／呼叫位置、題 4 舊 print 沒刪、題 6 assert 期望值少寫 ` ready`
- 型別標註≠執行期強制（已點過）
- 階段 2：曾混淆「拆 train／test 是 split 函式，不是 model」；accuracy=1.0 在小資料不可當真
- 階段 2：註解／變數名易筆誤（`y` 標成特徵、`X_text`、X 少逗號）
- 階段 3：`with ...:` 漏冒號；param＝設定、metric＝量到的分數（已點）；`fit` 可在 `with` 外、`log_*` 要在內

## 開場句

先讀本檔。確認是「上 mlops」。下一題從**階段 3 題 3（set_experiment＋max_depth）**開始；一次一題。回「題 N 好了」再檢查問。
