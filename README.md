# Unit Converter - Frontend + Backend Separation

一個前後端完全分離的單位轉換應用，用於學習 Python 後端開發。

## 📋 項目結構

```
python-unit-convert/
├── backend/                    ← FastAPI 後端服務器（Port 8000）
│   ├── main.py                （主應用入口 - 需要配置）
│   ├── app/
│   │   ├── __init__.py
│   │   ├── routes.py          （API 路由 - 只有框架，需要你實作）
│   │   └── converters.py      （轉換函數 - 只有框架，需要你實作）
│   ├── pyproject.toml
│   └── uv.lock
│
├── frontend/                   ← 前端服務器（Port 3000）
│   ├── server.py              （靜態文件服務器 - 已完成）
│   ├── index.html             （主頁面 - 已完成）
│   ├── css/
│   │   └── style.css          （樣式表 - 已完成）
│   └── js/
│       └── app.js             （前端邏輯，調用後端 API - 已完成）
│
├── README.md                   （這個文件）
└── SPEC.md                     （項目規格文檔）
```

## 🎯 學習目標

這個項目用於練習：
- ✅ **後端 (你需要實作)**：
  - FastAPI API 設計
  - Pydantic 數據驗證
  - 路由和端點實現
  - 錯誤處理
  
- ✅ **前端 (已完成)**：
  - HTML/CSS/JavaScript 靜態頁面
  - Fetch API 調用後端
  - 前後端通信

## 🚀 快速開始

### 1️⃣ 開啟終端 1：啟動後端 API（Port 8000）

```bash
cd /Users/a150181/my-test-projects/python-unit-convert/backend
uv run uvicorn main:app --reload
```

輸出應該看到：
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

### 2️⃣ 開啟終端 2：啟動前端服務器（Port 3000）

```bash
cd /Users/a150181/my-test-projects/python-unit-convert/frontend
python server.py
```

輸出應該看到：
```
Starting frontend server on http://127.0.0.1:3000
Open browser and visit: http://127.0.0.1:3000
```

### 3️⃣ 在瀏覽器訪問

打開瀏覽器，訪問：
```
http://127.0.0.1:3000
```

## 📝 你需要實作的部分

### 後端實作清單

#### 1. `backend/app/converters.py`

需要完成：

```python
# TODO 1: 定義單位轉換常數
LENGTH_UNITS = {}  # 例: {"m": 1, "km": 1000, ...}
WEIGHT_UNITS = {}  # 例: {"g": 1, "kg": 1000, ...}
TEMPERATURE_UNITS = set()  # 例: {"C", "F", "K"}

# TODO 2: 實現轉換函數
def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """轉換長度單位"""
    pass

def convert_weight(value: float, from_unit: str, to_unit: str) -> float:
    """轉換重量單位"""
    pass

def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """轉換溫度單位"""
    pass

# TODO 3: 實現驗證函數
def is_valid_length_unit(unit: str) -> bool:
    pass

def is_valid_weight_unit(unit: str) -> bool:
    pass

def is_valid_temperature_unit(unit: str) -> bool:
    pass
```

**提示**：
- 長度單位：mm, cm, m, km, in, ft, yd, mi
- 重量單位：mg, g, kg, oz, lb
- 溫度單位：C (攝氏度), F (華氏度), K (開爾文)

#### 2. `backend/app/routes.py`

需要完成：

```python
# 已提供框架和 TODO，需要實現：
# 1. 在 @router.get("/length") 返回可用單位列表
# 2. 在 @router.post("/length") 實現轉換邏輯
# 3. 為 /weight 和 /temperature 實現相同的邏輯

# 每個 TODO 都有詳細註釋說明需要做什麼
```

**API 設計已完成**：
- Request/Response 數據模型已定義
- 路由結構已搭建
- 只需要在 TODO 位置填入實現代碼

#### 3. `backend/main.py`

需要完成：

```python
# TODO 1: 導入路由
from app.routes import router

# TODO 2: 啟用 CORS（允許前端訪問）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:3000"],
    ...
)

# TODO 3: 註冊路由
app.include_router(router, prefix="/api")
```

## 🔌 API 端點參考

當你實現後端後，前端會調用這些端點：

### 長度轉換
```bash
# 獲取可用單位
GET http://127.0.0.1:8000/api/length

# 轉換長度
POST http://127.0.0.1:8000/api/length
Content-Type: application/json

{
    "value": 100,
    "from_unit": "m",
    "to_unit": "km"
}

# 預期回應
{
    "value": 100,
    "from_unit": "m",
    "to_unit": "km",
    "result": 0.1
}
```

### 重量轉換
```bash
POST http://127.0.0.1:8000/api/weight
{
    "value": 1000,
    "from_unit": "g",
    "to_unit": "kg"
}
```

### 溫度轉換
```bash
POST http://127.0.0.1:8000/api/temperature
{
    "value": 0,
    "from_unit": "C",
    "to_unit": "F"
}
```

## 🔍 測試你的 API

### 方法 1：使用 FastAPI 文檔（自動生成）
訪問：http://127.0.0.1:8000/docs

### 方法 2：使用 curl
```bash
curl -X POST "http://127.0.0.1:8000/api/length" \
  -H "Content-Type: application/json" \
  -d '{"value": 100, "from_unit": "m", "to_unit": "km"}'
```

### 方法 3：使用 Python requests
```python
import requests

response = requests.post(
    "http://127.0.0.1:8000/api/length",
    json={
        "value": 100,
        "from_unit": "m",
        "to_unit": "km"
    }
)
print(response.json())
```

## 💡 實作提示

### 長度轉換邏輯
```
1. 所有長度單位轉換為「基礎單位」（例如米）
2. 再從基礎單位轉換到目標單位

範例：
100 ft -> ? m
  ↓
100 ft × (1 m / 3.28084 ft) = 30.48 m
```

### 溫度轉換邏輯
溫度需要特殊處理（不能用簡單的乘法）：
```
C to F: F = C × 9/5 + 32
F to C: C = (F - 32) × 5/9
C to K: K = C + 273.15
```

## ✅ 檢查清單

實作完成後，確認：

- [ ] `converters.py` 中的所有 TODO 都已實現
- [ ] `routes.py` 中的所有 TODO 都已實現
- [ ] `main.py` 中的所有 TODO 都已實現
- [ ] 啟動後端服務器，沒有錯誤
- [ ] 訪問 http://127.0.0.1:3000，頁面加載正常
- [ ] 在長度轉換器中輸入值，點擊 Convert，看到結果
- [ ] 測試其他轉換器（重量、溫度）

## 🐛 常見問題

### Q: 前端頁面打不開
A: 確認前端服務器在運行：
```bash
ps aux | grep python  # 查看是否有 server.py 在運行
```

### Q: API 調用返回 CORS 錯誤
A: 確認後端 `main.py` 中已啟用 CORS 中間件

### Q: API 返回 404
A: 確認路由已在 `main.py` 中註冊：`app.include_router(router, prefix="/api")`

### Q: Pydantic 驗證錯誤
A: 檢查發送的 JSON 數據是否符合模型定義（例如 value 必須是正數）

## 📚 參考資源

- [FastAPI 文檔](https://fastapi.tiangolo.com/)
- [Pydantic 文檔](https://docs.pydantic.dev/)
- [Python 單位轉換](https://www.rapidtables.com/convert/)

## 🎓 學習進度

| 階段 | 任務 | 狀態 |
|-----|------|------|
| 1 | 實現轉換函數 | ⬜ |
| 2 | 實現驗證函數 | ⬜ |
| 3 | 實現 API 路由 | ⬜ |
| 4 | 啟用 CORS | ⬜ |
| 5 | 測試所有轉換器 | ⬜ |
| 6 | 部署到雲端（進階） | ⬜ |

祝你學習順利！🚀
