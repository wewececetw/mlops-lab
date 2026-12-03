# mlops-lab 學習交接

> 這份檔是跨對話的共用狀態。  
> 每階段結束要更新；新對話開場先讀這份。

## 更新時間

2026-12-03

## 學生

Laravel 後端；剛學完 C#／ASP.NET Core；會 Git、Docker、REST。

目標職缺（大概率）：**AB22096 2026校園徵才-AI軟體開發工程師**（北投；API／DB／部署／AI 模組整合）。  
官方投遞：https://recruit.asus.com/ ；104：https://www.104.com.tw/job/8z1os

程度確認：
- Python：**B**（看過／複製跑過，寫不出完整小程式）
- ML：**A**（完全沒概念）
- 節奏：**C 底、執行改「一天一階段」**（能講清楚仍優先；卡住就當日停、隔日續；Go 有餘力才做）

## 進度

- **已完成：** 階段 0、1、2、3、4（FastAPI：health、joblib 存載、`/predict`、TestClient、422）  
- **進行中：** 無  
- **下一步：** 階段 5 題 1 — Docker + GitHub Actions  

## 今天／本次

- 完成階段 4；README 階段 4 打勾  
- 產出：`src/api.py`、`models/iris.joblib`（本機）、`tests/test_api.py`  
- 新增個人 skill：`explain-with-code`（講碼用片段＋行註）  
- **平行支線：** `rag-lab`（另對話；勿與本課混題）  

## 學生卡過、需鞏固

- venv 對照曾把 activate 想成 composer autoload／install（已釐清）
- 曾把 `PYTHONPATH` 誤當成 `.venv`（已釐清）
- 縮排／呼叫位置、題 4 舊 print 沒刪、題 6 assert 期望值少寫 ` ready`
- 型別標註≠執行期強制（已點過）
- 階段 2：曾混淆「拆 train／test 是 split 函式，不是 model」；accuracy=1.0 在小資料不可當真
- 階段 2：註解／變數名易筆誤（`y` 標成特徵、`X_text`、X 少逗號）
- 階段 3：`with ...:` 漏冒號；param＝設定、metric＝量到的分數（已點）；`fit` 可在 `with` 外、`log_*` 要在內
- 階段 3：Mac 無 `python` 指令→用 venv；`log_param`≠自動讀模型、要手動對齊；「對照 run」易講成 max_depth 語意，需對成「設定 vs 分數」
- 階段 4：相對路徑看 cwd；`predict` 外層 `[]`／`pred[0]`；`BaseModel` 管進來不是管回傳；dict 用鍵取值；pytest 只跑 `test_` 開頭（曾寫成 `tesr_`）；POST 因送 body 不是因要回傳；測試鎖契約不鎖死 `==0`

## 開場句

先讀本檔。確認是「上 mlops」。下次開**階段 5（Docker + GitHub Actions）**題 1；一次一題。回「繼續」就開。
