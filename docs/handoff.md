# mlops-lab 學習交接

> 這份檔是跨對話的共用狀態。  
> 每階段結束要更新；新對話開場先讀這份。

## 更新時間

2026-12-01

## 學生

Laravel 後端；剛學完 C#／ASP.NET Core；會 Git、Docker、REST。

目標職缺（大概率）：**AB22096 2026校園徵才-AI軟體開發工程師**（北投；API／DB／部署／AI 模組整合）。  
官方投遞：https://recruit.asus.com/ ；104：https://www.104.com.tw/job/8z1os

程度確認：
- Python：**B**（看過／複製跑過，寫不出完整小程式）
- ML：**A**（完全沒概念）
- 節奏：**C 底、執行改「一天一階段」**（能講清楚仍優先；卡住就當日停、隔日續；Go 有餘力才做）

## 進度

- **已完成：** 階段 0、1、2（分類／sklearn fit·predict／split／accuracy／iris）  
- **進行中：** 無  
- **下一步：** 階段 3 題 1 — MLflow（實驗追蹤）  

## 今天／本次

- 完成階段 2 題 1～5；README 階段 2 打勾  
- 產出：`src/classify_demo.py`、`src/sklearn_demo.py`、`src/iris_demo.py`；venv 已裝 scikit-learn  
- 節奏約定：**一天一階段**（下次開場直接階段 3）  
- **平行支線：** `rag-lab`（另對話；勿與本課混題）  

## 學生卡過、需鞏固

- venv 對照曾把 activate 想成 composer autoload／install（已釐清）
- 曾把 `PYTHONPATH` 誤當成 `.venv`（已釐清）
- 縮排／呼叫位置、題 4 舊 print 沒刪、題 6 assert 期望值少寫 ` ready`
- 型別標註≠執行期強制（已點過）
- 階段 2：曾混淆「拆 train／test 是 split 函式，不是 model」；accuracy=1.0 在小資料不可當真
- 階段 2：註解／變數名易筆誤（`y` 標成特徵、`X_text`、X 少逗號）

## 開場句

先讀本檔。確認是「上 mlops」。下一題從**階段 3 題 1（MLflow）**開始；一次一題。回「題 N 好了」再檢查問。
