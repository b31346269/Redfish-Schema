# DMTF Redfish Schema to Pydantic Model PoC

## 專案目的 (Project Goal)
本專案為針對伺服器測試與驗證流程所建置的概念驗證 (Proof of Concept)。
展示如何將 DMTF Redfish  JSON Schema 標準文件，自動化轉換為具備型別驗證能力的 Python 規格 (Pydantic Data Spec)，以確保資料抓取與標準化過程的準確性與穩健性。

## (Tech Stack)
* **Python 3**
* **Pydantic**: 處理資料的強型別驗證與反序列化。
* **datamodel-code-generator**: 自動化解析 JSON Schema 並生成 Python 類別。

## 核心功能與展示
1. **Schema Parsing**: 讀取 `schemas/ComputerSystem.json`。
2. **Auto Code Generation**: 自動生成 `src/generated_spec.py`。
3. **Data Validation**: 透過 `src/validator.py` 模擬接收正確與錯誤的伺服器 API 資料，並展示系統如何成功攔截不符合規格 (如遺漏必填欄位、數值不合法) 的異常數據。