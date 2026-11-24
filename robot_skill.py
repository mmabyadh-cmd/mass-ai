def handle(text):
    t = text.lower()
    if "lights" in t:
        return "Smart Lab: Lights command received. Connect Tuya/Hue or ESP32 MQTT in robot_skill.py for real lights."
    if "drone" in t:
        return "Drone: Tello ready. Install djitellopy and uncomment drone code in robot_skill.py"
    if "arduino" in t or "esp32" in t:
        return "Arduino/ESP32: import serial; ser=serial.Serial('COM3',9600); ser.write(b'ON') - Change COM port for your board."
    if "3d printer" in t:
        return "3D Printer: OctoPrint API ready. Add OCTOPRINT_URL + KEY in .env"
    if "sensor" in t:
        return "Sensor Dashboard: Temp 28C, Humidity 65%, Motion: No (demo). Connect DHT11/MQTT for live."
    return f"Robotics: {text} -> Queued. Hardware: Arduino/ESP32/Pi. See robot_skill.py"
