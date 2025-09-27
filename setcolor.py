import requests

#http://192.168.1.175/rpc/PLUGS_UI.SetConfig?config={"leds":{"mode":"switch","colors":{"switch:0":{"on":{"rgb":[0,100,0],"brightness":100},"off":{"rgb":[100,100,100],"brightness":50}}}}}
url = "http://192.168.1.175/rpc/PLUGS_UI.SetConfig"
brightness_low = 10
brightness_high = 100
brigtness_mid = 50

config = {
    "config": {
        "leds": {
            "mode": "switch",
            "colors": {
                "switch:0": {
                    "on": {"rgb": [0, 100, 0], "brightness": brightness_low},
                    "off": {"rgb": [0, 0, 10], "brightness": brightness_high}
                }
            }
        }
    }
}

response = requests.post(url, json=config)

if response.status_code == 200:
    print("Configuration updated successfully!")
else:
    print(f"Failed to update configuration. Status code: {response.status_code}")