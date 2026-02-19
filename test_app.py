import requests
import time
import threading
from app import app

def start_server():
    app.run(port=5000)

def test_prediction():
    # Wait for server to start
    time.sleep(2)
    
    url = 'http://127.0.0.1:5000/predict'
    
    # Test case 1: Real news
    data_real = {'text': 'Scientists confirm that the earth is round.'}
    try:
        response = requests.post(url, json=data_real)
        print(f"Test 1 (Real): {response.json()}")
        if 'search_results' in response.json():
            print("Search Results found.")
            for res in response.json()['search_results']:
                 print(f" - {res['title']}: {res['url']}")
    except Exception as e:
        print(f"Test 1 failed: {e}")

    # Test case 2: Fake news
    data_fake = {'text': 'The earth is flat and the moon is made of cheese.'}
    try:
        response = requests.post(url, json=data_fake)
        print(f"Test 2 (Fake): {response.json()}")
        if 'search_results' in response.json():
             print("Search Results found.")
    except Exception as e:
        print(f"Test 2 failed: {e}")
        
if __name__ == '__main__':
    # Start server in a separate thread/process or just assume it's running
    # For this script we will assume the user runs app.py separately or we run it here.
    # To keep it simple, we'll try to connect to an existing server.
    test_prediction()
