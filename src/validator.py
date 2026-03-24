import sys
from pydantic import ValidationError
from generated_spec import ComputerSystem

def test_valid_data():
    """測試：符合 DMTF 規範的正確伺服器資料"""
    print("--- 測試 1: 驗證正確格式的資料 ---")
    valid_payload = {
        "Id": "Node-01",
        "Name": "Wistron-Test-Server",
        "SystemType": "Physical",
        "TotalSystemMemoryGiB": 512.0,
        "PowerState": "On"
    }
    try:
        server = ComputerSystem(**valid_payload)
        print("驗證成功！資料已成功轉為嚴謹的 Python 物件。")
        print(f"伺服器名稱: {server.Name}, 記憶體: {server.TotalSystemMemoryGiB} GiB\n")
    except ValidationError as e:
        print("驗證失敗：", e)

def test_invalid_data():
    """測試：缺少必填欄位或格式錯誤的資料"""
    print("--- 測試 2: 攔截錯誤格式的資料 (缺少 SystemType，且記憶體為負數) ---")
    invalid_payload = {
        "Id": "Node-02",
        "Name": "Error-Server",
        # SystemType
        "TotalSystemMemoryGiB": -16.0, #negative
        "PowerState": "On"
    }
    try:
        server = ComputerSystem(**invalid_payload)
    except ValidationError as e:
        print("成功攔截錯誤資料！Pydantic 報錯細節如下：")
        print(e)

if __name__ == "__main__":
    test_valid_data()
    test_invalid_data()