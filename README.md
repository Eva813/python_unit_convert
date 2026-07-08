# Unit Converter — Frontend + Backend Separation

前後端分離的單位轉換應用，後端使用 FastAPI，前端為純靜態頁面。

## Tech Stack

| 層 | 技術 |
|---|---|
| 後端 | Python, FastAPI, Uvicorn, Pydantic |
| 前端 | HTML, CSS, JavaScript (Fetch API) |
| 套件管理 | uv |

## 專案結構

```
python-unit-convert/
├── backend/                ← FastAPI 後端（Port 8000）
│   ├── main.py             主應用入口
│   ├── app/
│   │   ├── __init__.py
│   │   ├── routes.py        API 路由（/api/length, /weight, /temperature）
│   │   └── converters.py    單位轉換邏輯
│   ├── pyproject.toml
│   └── uv.lock
│
├── frontend/                ← 靜態檔案伺服器（Port 3000）
│   ├── server.py            靜態檔案伺服器
│   ├── index.html           主頁面
│   ├── css/style.css        樣式表
│   └── js/app.js            前端邏輯
│
├── README.md
└── SPEC.md
```

## 快速開始

### 終端 1：啟動後端

```bash
cd /Users/a150181/my-test-projects/python-unit-convert/backend
uv run uvicorn main:app --reload
```

### 終端 2：啟動前端

```bash
cd /Users/a150181/my-test-projects/python-unit-convert/frontend
python server.py
```

### 瀏覽器開啟

```
http://127.0.0.1:3000
```

## API 端點

### 長度

```
GET  /api/length              ← 取得可用單位列表
POST /api/length              ← 轉換長度
```

請求範例：

```json
{ "value": 100, "from_unit": "m", "to_unit": "km" }
```

回應：

```json
{ "value": 100, "from_unit": "m", "to_unit": "km", "result": 0.1 }
```

### 重量

```
GET  /api/weight
POST /api/weight
```

```json
{ "value": 1000, "from_unit": "g", "to_unit": "kg" }
```

### 溫度

```
GET  /api/temperature
POST /api/temperature
```

```json
{ "value": 0, "from_unit": "C", "to_unit": "F" }
```

支援單位：`C`（攝氏）、`F`（華氏）、`K`（開爾文）

## 測試 API

- FastAPI 自動文檔：`http://127.0.0.1:8000/docs`
- curl：

```bash
curl -X POST "http://127.0.0.1:8000/api/length" \
  -H "Content-Type: application/json" \
  -d '{"value": 100, "from_unit": "m", "to_unit": "km"}'
```

## 常見問題

| 問題 | 原因／解法 |
|---|---|
| 前端頁面打不開 | 確認 `python server.py` 在執行 |
| CORS 錯誤 | 確認後端 `main.py` 有啟用 CORS 中介軟體 |
| API 404 | 確認路由已註冊：`app.include_router(router, prefix="/api")` |
| Pydantic 驗證錯誤 | 確認 JSON 符合模型（例如 value 須為正數） |
