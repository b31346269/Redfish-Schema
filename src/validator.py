import json
import os
from pydantic import ValidationError
from generated_spec import ComputerSystem

def validate_json_file(file_path: str):
    """讀取外部 JSON 檔案並進行 Pydantic 規格驗證"""
    print(f"\n--- 正在驗證檔案: {file_path} ---")
    

    if not os.path.exists(file_path):
        print(f"找不到檔案: {file_path}")
        return

    try:

        with open(file_path, 'r', encoding='utf-8') as file:
            raw_data = json.load(file)
            

        server = ComputerSystem(**raw_data)
        
        print("驗證成功！資料完全符合 DMTF 規範。")
        print(f"   伺服器名稱: {server.Name}")
        print(f"   記憶體大小: {server.TotalSystemMemoryGiB} GiB")
        print(f"   電源狀態: {server.PowerState_1.value if getattr(server, 'PowerState_1', None) else '未提供'}")

    except ValidationError as e:
        print("驗證失敗！成功攔截到不符規格的資料。詳細錯誤如下：")
 
        for error in e.errors():
            print(f"   - 欄位 '{error['loc'][0]}': {error['msg']}")
            
    except json.JSONDecodeError:
        print(" JSON 格式解析失敗，請檢查檔案內容是否為合法 JSON。")

if __name__ == "__main__":

    valid_file = "mock_data/valid_server.json"
    invalid_file = "mock_data/invalid_server.json"
    
    validate_json_file(valid_file)
    validate_json_file(invalid_file)