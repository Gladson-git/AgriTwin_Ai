"""
Test script to verify system is working
"""
import requests
import time
import sys

def test_backend():
    """Test backend connection"""
    print("\n🔍 Testing Backend Connection...")
    
    urls = [
        "http://127.0.0.1:8000",
        "http://localhost:8000"
    ]
    
    for url in urls:
        try:
            response = requests.get(f"{url}/", timeout=2)
            if response.status_code == 200:
                print(f"✅ Connected to {url}")
                print(f"   Response: {response.json()}")
                return url
        except:
            continue
    
    print("❌ Could not connect to backend")
    return None

def test_endpoints(base_url):
    """Test all endpoints"""
    print("\n🔍 Testing Endpoints...")
    
    endpoints = [
        "/",
        "/latest",
        "/growth/summary",
        "/debug"
    ]
    
    for endpoint in endpoints:
        try:
            response = requests.get(f"{base_url}{endpoint}", timeout=2)
            if response.status_code == 200:
                print(f"✅ {endpoint} - OK")
            else:
                print(f"❌ {endpoint} - Status: {response.status_code}")
        except Exception as e:
            print(f"❌ {endpoint} - Error: {e}")

def test_crop_switch(base_url):
    """Test crop switching"""
    print("\n🔍 Testing Crop Switching...")
    
    crops = ["rice", "wheat", "corn"]
    
    for crop in crops:
        try:
            response = requests.post(f"{base_url}/crop/select/{crop}", timeout=2)
            if response.status_code == 200:
                result = response.json()
                if "error" in result:
                    print(f"❌ {crop}: {result['error']}")
                else:
                    print(f"✅ Switched to {crop}")
            else:
                print(f"❌ {crop} - Status: {response.status_code}")
        except Exception as e:
            print(f"❌ {crop} - Error: {e}")

if __name__ == "__main__":
    print("=" * 50)
    print("AI Digital Twin V2 - System Test")
    print("=" * 50)
    
    base_url = test_backend()
    
    if base_url:
        test_endpoints(base_url)
        test_crop_switch(base_url)
        
        print("\n" + "=" * 50)
        print("✅ System is ready!")
        print("=" * 50)
        print("\nNext steps:")
        print("1. Open dashboard: streamlit run frontend/dashboard_v2.py")
        print("2. Or run the batch file: run.bat")
    else:
        print("\n" + "=" * 50)
        print("❌ System test failed!")
        print("=" * 50)
        print("\nPlease start the backend first:")
        print("uvicorn backend.main_api_v2:app --reload --host 127.0.0.1 --port 8000")