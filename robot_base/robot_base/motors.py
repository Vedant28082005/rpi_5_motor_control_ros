from gpiozero import DigitalOutputDevice, PWMOutputDevice
from time import sleep

# LEFT MOTOR
ENA = PWMOutputDevice(13, frequency=1000)
IN1 = DigitalOutputDevice(5)
IN2 = DigitalOutputDevice(6)

# RIGHT MOTOR
ENB = PWMOutputDevice(18, frequency=1000)
IN3 = DigitalOutputDevice(23)
IN4 = DigitalOutputDevice(24)

def _set_motor(ena, in_a, in_b, speed):
    """
    speed: -1.0 .. +1.0
    """
    if speed > 0:
        in_a.off()
        in_b.on()
        ena.value = min(abs(speed), 1.0)
    elif speed < 0:
        in_a.on()
        in_b.off()
        ena.value = min(abs(speed), 1.0)
    else:
        ena.value = 0
        in_a.off()
        in_b.off()

def set_wheels(left, right):
    _set_motor(ENA, IN1, IN2, left)
    _set_motor(ENB, IN3, IN4, right)

def stop():
    set_wheels(0.0, 0.0)

def kick():
    set_wheels(0.6, 0.6)
    sleep(0.15)
