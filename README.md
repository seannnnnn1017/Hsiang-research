# FastAPI_learning — Local dev guide (使用 conda)

簡短說明
- 本專案包含後端（FastAPI）與前端（Next.js），前端位於 `frontend/`。後端預設監聽 `http://localhost:8000`，前端預設在 `http://localhost:3000`。後端會呼叫本地 LM Studio（預設 `http://localhost:1234`）來取得模型回覆。

前置需求（Windows）
- Node.js + npm (或 pnpm / yarn)
- Anaconda / Miniconda（conda）
- Python 3.10+（由 conda env 提供）
- LM Studio 或相容的本地 LLM 服務（若不使用 LM Studio，請調整後端 `LM_STUDIO_URL` 與輸出解析）

---

## 後端（backend）設定與啟動 — conda 方式（Windows 範例）

位置：`backend/main.py`

1) 建立並啟動 conda 環境（建議指定 python 版本）
Powershell / Anaconda Prompt：
```powershell
cd "e:\重要文件\Indivdual Website\FastAPI_learning"
conda create -n fastapi_learning python=3.10 -y
conda activate fastapi_learning
```

2) 安裝必要套件
```powershell
pip install fastapi uvicorn requests pydantic
# 若要使用 .env 管理設定：
pip install python-dotenv
```

（可選）使用 environment.yml 建檔並建立環境：
```yaml
name: fastapi_learning
channels:
  - defaults
dependencies:
  - python=3.10
  - pip
  - pip:
    - fastapi
    - uvicorn
    - requests
    - pydantic
    - python-dotenv
```
建立：
```powershell
conda env create -f environment.yml
conda activate fastapi_learning
```

3) 啟動 API（開發模式）
```powershell
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```
- API Endpoint: `POST http://localhost:8000/chat`

4) 範例請求（JSON）
```json
POST /chat
Content-Type: application/json

{
  "messages": [
    { "role": "system", "content": "系統提示..." },
    { "role": "user", "content": "Hello" }
  ]
}
```
- 回傳 JSON 範例： `{ "reply": "模型回覆文字" }`

5) 注意
- 若你的 LM Studio 位址或模型名稱不同，請編輯 `backend/main.py` 的 `LM_STUDIO_URL` 與 `MODEL_NAME`。
- CORS 已在後端允許所有來源（僅在本地開發時允許；部署時請鎖定來源）。

---

## 前端（frontend / Next.js）設定與啟動

位置：`frontend/`（Next 13 / app router 範例）

1) 安裝相依套件（在 frontend 資料夾）
```powershell
cd "e:\重要文件\Indivdual Website\FastAPI_learning\frontend"
npm install
# 若使用 Markdown/KaTeX 功能，另外安裝：
npm install react-markdown remark-gfm remark-math rehype-katex rehype-raw katex
```

2) 啟動開發伺服器
```powershell
npm run dev
```