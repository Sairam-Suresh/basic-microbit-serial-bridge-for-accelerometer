from microbit import *

uart.init(baudrate=115200)


def accel():
    reader = uart.readline()
    reader_split = reader.split(':')
    display.scroll(reader_split[0] + '  ' + reader_split[1])
    # accelerometer
    x_axis = accelerometer.get_x()
    y_axis = accelerometer.get_y()
    z_axis = accelerometer.get_z()
    if reader_split[0] == 'x':
        print(x_axis)
    if reader == b'y':
        print(y_axis)
    if reader == b'z':
        print(z_axis)
    if reader == b'current_gesture':
        print(accelerometer.current_gesture())
    # accelerometer.is_gesture
    if reader == b'1:1':
        if accelerometer.is_gesture('shake'):
            print(1)
        else:
            print(0)
    if reader == b'1:2':
        if accelerometer.is_gesture('up'):
            print(1)
        else:
            print(0)
    if reader == b'1:3':
        if accelerometer.is_gesture('down'):
            print(1)
        else:
            print(0)
    if reader == b'1:4':
        if accelerometer.is_gesture('left'):
            print(1)
        else:
            print(0)
    if reader == b'1:5':
        if accelerometer.is_gesture('right'):
            print(1)
        else:
            print(0)
    if reader == b'1:6':
        if accelerometer.is_gesture('face up'):
            print(1)
        else:
            print(0)
    if reader == b'1:7':
        if accelerometer.is_gesture('face down'):
            print(1)
        else:
            print(0)
    if reader == b'1:8':
        if accelerometer.is_gesture('3g'):
            print(1)
        else:
            print(0)
    if reader == b'1:9':
        if accelerometer.is_gesture('6g'):
            print(1)
        else:
            print(0)
    if reader == b'1:10':
        if accelerometer.is_gesture('8g'):
            print(1)
        else:
            print(0)
    if reader == b'1:11':
        if accelerometer.is_gesture('freefall'):
            print(1)
        else:
            print(0)
    # ==END==
    # accelerometer.was_gesture
    if reader == b'2:1':
        if accelerometer.was_gesture('shake'):
            print(1)
        else:
            print(0)
    if reader == b'2:2':
        if accelerometer.was_gesture('up'):
            print(1)
        else:
            print(0)
    if reader == b'2:3':
        if accelerometer.was_gesture('down'):
            print(1)
        else:
            print(0)
    if reader == b'2:4':
        if accelerometer.was_gesture('left'):
            print(1)
        else:
            print(0)
    if reader == b'2:5':
        if accelerometer.was_gesture('right'):
            print(1)
        else:
            print(0)
    if reader == b'2:6':
        if accelerometer.was_gesture('face up'):
            print(1)
        else:
            print(0)
    if reader == b'2:7':
        if accelerometer.was_gesture('face down'):
            print(1)
        else:
            print(0)
    if reader == b'2:8':
        if accelerometer.was_gesture('3g'):
            print(1)
        else:
            print(0)
    if reader == b'2:9':
        if accelerometer.was_gesture('6g'):
            print(1)
        else:
            print(0)
    if reader == b'2:10':
        if accelerometer.was_gesture('8g'):
            print(1)
        else:
            print(0)
    if reader == b'2:11':
        if accelerometer.was_gesture('freefall'):
            print(1)
        else:
            print(0)


while True:
    accel()