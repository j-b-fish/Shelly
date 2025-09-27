import requests, time
import json

base_url = "http://192.168.1.24/rpc/"

def set_color(brightnesson=100, brightnessoff=100,redon=0, greenon=0, blueon=0, redoff=0, greenoff=0, blueoff=0):
    url = base_url+"PLUGS_UI.SetConfig"

    config = {
        "config": {
            "leds": {
                "mode": "switch",
                "colors": {
                    "switch:0": {
                        "on": {"rgb": [redon, greenon , blueon], "brightness": brightnesson},
                        "off": {"rgb": [redoff, greenoff, blueoff], "brightness": brightnessoff}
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

def fade_color(color="red"):
    fadingspeed = 0.01  # Adjust the fading speed as needed
    # Create a for loop to gradually change the brightness of the LED
    if color not in ["red", "green", "blue", "pink", "yellow", "random"]:
        print("Invalid color specified. Use 'red', 'green', or 'blue'.")
        return
    print(f"Fading {color} color...")
    if color == "red":
        for brightness in range(0, 101, 10):
            set_color(brightnesson=brightness, redon=50)
            print(f"Setting brightness to {brightness}%")
            time.sleep(fadingspeed)  # Adjust the sleep time as needed
        for brightness in range(101, 0, -10):
            print(f"Setting brightness to {brightness}%")
            set_color(brightnesson=brightness, redon=100)
            time.sleep(fadingspeed)  # Adjust the sleep time as needed
    if color == "blue":
        for brightness in range(0, 101, 10):
            set_color(brightnesson=brightness, blueon=100)
            print(f"Setting brightness to {brightness}%")
            time.sleep(fadingspeed)  # Adjust the sleep time as needed
        for brightness in range(101, 0, -10):
            print(f"Setting brightness to {brightness}%")
            set_color(brightnesson=brightness, blueon=100)
            time.sleep(fadingspeed)  # Adjust the sleep time as needed
    #Enhance if with pink
    if color == "pink":
        for brightness in range(0, 101, 10):
            set_color(brightnesson=brightness, redon=100, blueon=100)
            print(f"Setting brightness to {brightness}%")
            time.sleep(fadingspeed)  # Adjust the sleep time as needed
        for brightness in range(101, 0, -10):
            print(f"Setting brightness to {brightness}%")
            set_color(brightnesson=brightness, redon=100, blueon=100)
            time.sleep(fadingspeed)  # Adjust the sleep time as needed
    #Enhance if with yellow
    if color == "yellow":
        for brightness in range(0, 101, 10):
            set_color(brightnesson=brightness, redon=100, greenon=100)
            print(f"Setting brightness to {brightness}%")
            time.sleep(fadingspeed)  # Adjust the sleep time as needed
        for brightness in range(101, 0, -10):
            print(f"Setting brightness to {brightness}%")
            set_color(brightnesson=brightness, redon=100, greenon=100)
            time.sleep(fadingspeed)  # Adjust the sleep time as needed
    #Enchance if random color. If color random is used pick any RGB color and fade it.
    if color == "random":
        import random
        for brightness in range(0, 101, 10):
            redon = random.randint(0, 100)
            greenon = random.randint(0, 100)
            blueon = random.randint(0, 100)
            set_color(brightnesson=brightness, redon=redon, greenon=greenon, blueon=blueon)
            print(f"Setting brightness to {brightness}% with color RGB({redon}, {greenon}, {blueon})")
            time.sleep(fadingspeed)        

def get_status():
        response = requests.post(
        base_url,
        json={"id": 1, "method": "Switch.GetStatus", "params": {"id": 0}}
        )
        if response.status_code == 200:
            data = response.json()
            return data.get("result", {})
        else:
            print(f"Error: {response.status_code}, {response.text}")
            return None   

# Insert a main block to run the script
if __name__ == "__main__":
    print("Starting power monitoring...")
    # Check if the device is reachable
    status = get_status()

    # Print the status if available. Where status is a json and needs to be parsed and formated.
    if status:
        print(f"Device status: {json.dumps(status, indent=2)}")
    else:
        print("Failed to retrieve device status. Exiting.")
    print("Fading color...")
    fade_color("random")
    fade_color("pink")
    fade_color("yellow")

while True:
    # Send the POST request and collect the JSON response
    response = requests.post(
        base_url,
        json={"id": 1, "method": "Switch.GetStatus", "params": {"id": 0}}
)
    # Parse and display the JSON response in a readable format
    if response.status_code == 200:
        data = response.json()
        apower = data.get("result", {}).get("apower", 0)
        # If apower is > 40 print "Active Power: {apower}W and button BLACK"
        if apower > 40:
            print(f"Active Power: {apower}W - Button BLACK")
            set_color(redon=100)
        # If apower is > 35 and <= 40 print "Active Power: {apower}W and button GREY"
        elif 33 < apower <= 40:
            print(f"Active Power: {apower}W - Button DARKGREY")
            set_color(redon=100,greenon=100)
        elif 0 < apower <= 33:
            print(f"Active Power: {apower}W - Button LIGHTGREY")
            set_color(redon=100,greenon=100, blueon=100, brightnesson=50)
        # Else if apower is 0 print "Active Power: {apower}W and button WHITE"
        elif apower == 0:
            print(f"Active Power: {apower}W - Button WHITE")
            set_color(blueon=100, redon=100, greenon=100)
    else:
        print(f"Error: {response.status_code}, {response.text}")

    time.sleep(4)



