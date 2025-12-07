"""
Simple validation script to test the Email Dashboard
"""
import requests
import sys

BASE_URL = "http://localhost:8000"

def test_endpoint(endpoint, expected_keys):
    """Test an API endpoint and verify response structure"""
    try:
        response = requests.get(f"{BASE_URL}{endpoint}", timeout=5)
        response.raise_for_status()
        data = response.json()
        
        # Check if expected keys are present
        for key in expected_keys:
            if key not in data and key not in str(data):
                print(f"❌ {endpoint}: Missing key '{key}'")
                return False
        
        print(f"✅ {endpoint}: OK")
        return True
    except Exception as e:
        print(f"❌ {endpoint}: {e}")
        return False

def main():
    print("🧪 Testing Email Dashboard...\n")
    
    tests = [
        ("/", ["Email Dashboard"]),
        ("/api/emails", ["total_count", "arrived", "replied", "pending"]),
        ("/api/sentiment", ["positive", "neutral", "negative"]),
        ("/api/themes", ["themes"]),
        ("/api/action-items", ["items"])
    ]
    
    results = []
    for endpoint, keys in tests:
        results.append(test_endpoint(endpoint, keys))
    
    print(f"\n📊 Results: {sum(results)}/{len(results)} tests passed")
    
    if all(results):
        print("✨ All tests passed! Dashboard is working correctly.")
        return 0
    else:
        print("⚠️ Some tests failed. Check the output above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
