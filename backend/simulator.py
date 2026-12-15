import random, time, requests
URL='http://127.0.0.1:8000/readings'
while True:
    payload={'device_id':'ESP32-SIM-01','heart_rate':round(random.uniform(62,105),1),'spo2':round(random.uniform(94,100),1),'temperature':round(random.uniform(36.1,37.8),1)}
    if random.random() < .08: payload[random.choice(['heart_rate','spo2','temperature'])] = random.choice([130,91,38.8])
    try: print(requests.post(URL,json=payload,timeout=2).json())
    except requests.RequestException as e: print('API unavailable:',e)
    time.sleep(2)
