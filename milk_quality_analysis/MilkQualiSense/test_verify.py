import requests
import time

print("Waiting for server to start...")
time.sleep(5)

base_url = "http://127.0.0.1:5000"

# 1. Test Verification Page
verify_url = f"{base_url}/verify/TEST_BATCH_001?q=High&a=Pure"
try:
    response = requests.get(verify_url)
    print(f"Verification Page Status: {response.status_code}")
    if "Authentic Report" in response.text and "TEST_BATCH_001" in response.text:
        print("SUCCESS: Verification page loaded correctly.")
    else:
        print("FAILURE: Verification page content missing.")
        # print(response.text)
except Exception as e:
    print(f"Verification request failed: {e}")

# 2. Test PDF Generation (Trigger download)
# We need to simulate the form post
download_url = f"{base_url}/download_report/TEST_BATCH_001"
data = {
    'pH': 6.6,
    'Temprature': 35,
    'result_grade': 'High',
    'adulteration_result': 'Pure'
}
try:
    response = requests.post(download_url, data=data)
    print(f"PDF Download Status: {response.status_code}")
    if response.status_code == 200 and response.headers['Content-Type'] == 'application/pdf':
        print("SUCCESS: PDF generated and downloaded.")
        with open("test_report.pdf", "wb") as f:
            f.write(response.content)
        print("Saved test_report.pdf")
    else:
        print("FAILURE: PDF download failed.")
except Exception as e:
    print(f"PDF request failed: {e}")
