import requests, time

url_s = "http://192.168.1.175/rpc/Switch.GetStatus"
url_c = "http://192.168.1.175/rpc/PLUGS_UI.SetConfig"
brightness_low = 50
brightness_high = 100

while True:
    try:
        r = requests.get(url_s, json={"id": 0}, timeout=5)
        if r.status_code != 200:
            print(f"Failed to fetch power status. HTTP Status Code: {r.status_code}")
            time.sleep(2)
            continue
        power = r.json().get("apower", 0)
        print(f"Power: {power}W")
        if power < 10:
            rgb = [0, 100, 0]
        elif power < 50:
            rgb = [100, 100, 0]
        else:
            rgb = [0, 0, 100]
        config = {
            "id": 0,
            "config": {
                "leds": {"mode": "switch", "colors": {"switch:0": {
                    "on": {"rgb": rgb, "brightness": brightness_low},
                    "off": {"rgb": rgb, "brightness": brightness_high}
                }}}
            }
        }
        response = requests.post(url_c, json=config, timeout=5)
        if response.status_code != 200:
            print(f"Failed to update LED configuration. HTTP Status Code: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("Connection error. Retrying...")
    except requests.exceptions.Timeout:
        print("Request timed out. Retrying...")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    time.sleep(2)
