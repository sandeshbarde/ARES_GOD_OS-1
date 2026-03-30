import requests
import json

# ==========================
# SMART DEVICE DATABASE
# ==========================

DEVICES = {

    "light": "http://192.168.0.101/light",

    "fan": "http://192.168.0.102/fan",

    "ac": "http://192.168.0.103/ac",

    "tv": "http://192.168.0.104/tv",

    "bedroom light": "http://192.168.0.105/light",

    "hall light": "http://192.168.0.106/light"

}

# ==========================
# SEND COMMAND TO DEVICE
# ==========================

def send_request(url, action):

    try:

        r = requests.post(

            url,

            json={"state": action},

            timeout=5

        )

        if r.status_code == 200:

            return True

        else:

            return False

    except:

        return False


# ==========================
# CONTROL DEVICE
# ==========================

def control_device(command):

    command = command.lower()

    for device in DEVICES:

        if device in command:

            if "on" in command:

                success = send_request(

                    DEVICES[device],

                    "on"

                )

                if success:

                    return f"{device} turned on"

                else:

                    return "Device not responding"


            elif "off" in command:

                success = send_request(

                    DEVICES[device],

                    "off"

                )

                if success:

                    return f"{device} turned off"

                else:

                    return "Device not responding"


    return "Smart device not found"