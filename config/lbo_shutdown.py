import RPi.GPIO as GPIO
import subprocess
import time

LBO_PIN = 26

GPIO.setmode(GPIO.BCM)
GPIO.setup(LBO_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)

while True:
    if GPIO.input(LBO_PIN) == GPIO.LOW:
        subprocess.run(["sudo", "shutdown", "-h", "now"])
    time.sleep(10)
