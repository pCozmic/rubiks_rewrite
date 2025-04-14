import RPi.GPIO as GPIO
#init gpio
import time


disable_pins = [21,22,23,24,None, 25]
step_pin = 26
dir_pin = 27

GPIO.setmode(GPIO.BOARD)


def run(move_sequence : list):
    for i, move in enumerate(move_sequence):


        
    
def set_dir(dir):
    GPIO.output(dir_pin, dir)


def enable(n):
    pin = disable_pins[n]
    if pin is None:
        return
    GPIO.output(pin, GPIO.LOW)

def disable(n):
    pin = disable_pins[n]
    if pin is None:
        return
    GPIO.output(pin, GPIO.HIGH)



def exec_move(move):
    #if the two consecutive moves are on opposite faces, we chain them.
    face = get_face(move)
    mod = get_mod(move)



    #undisable the current stepper
    enable(face)


    #set dir pin (take into account the wiring)
    if mod == 0:
        dir = 0
    if mod == 2:
        dir = 1
    set_dir(dir)
    #TODO WIRING


    rotate(face)

    #disable the stepper
    disable(face)





#steps a single time
def step(n):

    #basically, want to do some acceleration then deceleration
    