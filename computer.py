from time import sleep

import serial
import serial.tools.list_ports as list_ports


# accelerometer.is_gesture : 1#


# noinspection PyBroadException
class microbit_comms():
    def __init__(self):
        self.PID_MICROBIT = 516
        self.VID_MICROBIT = 3368
        self.TIMEOUT = 0.1
        self.current_gesture = None

    def find_comport(self, pid, vid, baud):
        ''' return a serial port '''
        ser_port = serial.Serial(timeout=self.TIMEOUT)
        ser_port.baudrate = baud
        ports = list(list_ports.comports())
        print('scanning ports')
        for p in ports:
            print('port: {}'.format(p))
            try:
                print('pid: {} vid: {}'.format(p.pid, p.vid))
            except AttributeError:
                continue
            if (p.pid == pid) and (p.vid == vid):
                print('found target device pid: {} vid: {} port: {}'.format(
                    p.pid, p.vid, p.device))
                ser_port.port = str(p.device)
                return ser_port
        return None

    def main(self):
        print('looking for microbit')
        self.ser_micro = self.find_comport(self.PID_MICROBIT, self.VID_MICROBIT, 115200)
        if not self.ser_micro:
            print('microbit not found')
            return
        print('opening and monitoring microbit port')
        self.ser_micro.open()

    def accelerometer_get_x(self):
        self.ser_micro.write(b'accelerometer\r\n')
        self.ser_micro.write(b'x\r\n')
        self.ser_micro.flush()
        while True:
            self.ser_micro.write(b'accelerometer\r\n')
            self.ser_micro.write(b'x\r\n')
            self.ser_micro.flush()
            try:
                self.xcord = int(self.ser_micro.readline().decode('utf-8'))
            except:
                continue
            else:
                return self.xcord
                break

    def accelerometer_get_y(self):
        self.ser_micro.write(b'accelerometer\r\n')
        self.ser_micro.write(b'y\r\n')
        self.ser_micro.flush()
        while True:
            self.ser_micro.write(b'accelerometer\r\n')
            self.ser_micro.write(b'y\r\n')
            self.ser_micro.flush()
            try:
                self.ycord = int(self.ser_micro.readline().decode('utf-8'))
            except:
                continue
            else:
                return self.ycord
                break

    def accelerometer_get_z(self):
        self.ser_micro.write(b'z\r\n')
        self.ser_micro.flush()
        while True:
            self.ser_micro.write(b'z\r\n')
            self.ser_micro.flush()
            try:
                self.zcord = int(self.ser_micro.readline().decode('utf-8'))
            except:
                continue
            else:
                return self.zcord
                break

    def accelerometer_get_values(self):
        return [self.accelerometer_get_x(), self.accelerometer_get_y(), self.accelerometer_get_z()]

    def accelerometer_current_gesture(self):
        self.ser_micro.write(b'current_gesture\r\n')
        self.ser_micro.flush()
        while True:
            self.ser_micro.write(b'current_gesture\r\n')
            self.ser_micro.flush()
            try:
                self.current_gesture = list(self.ser_micro.readline().decode('utf-8'))
            except:
                continue
            else:
                return self.current_gesture
                break

    def accelerometer_is_gesture(self, gesture_type):
        if gesture_type == 'shake':
            self.ser_micro.write(b'1:1\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'1:1\r\n')
                self.ser_micro.flush()
                try:
                    self.is_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.is_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break

        if gesture_type == 'up':
            self.ser_micro.write(b'1:2\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'1:2\r\n')
                self.ser_micro.flush()
                try:
                    self.is_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.is_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break

        if gesture_type == 'down':
            self.ser_micro.write(b'1:3\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'1:3\r\n')
                self.ser_micro.flush()
                try:
                    self.is_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.is_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break

        if gesture_type == 'left':
            self.ser_micro.write(b'1:4\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'1:4\r\n')
                self.ser_micro.flush()
                try:
                    self.is_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.is_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break
        if gesture_type == 'right':
            self.ser_micro.write(b'1:5\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'1:5\r\n')
                self.ser_micro.flush()
                try:
                    self.is_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.is_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break
        if gesture_type == 'face up':
            self.ser_micro.write(b'1:6\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'1:6\r\n')
                self.ser_micro.flush()
                try:
                    self.is_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.is_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break
        if gesture_type == 'face down':
            self.ser_micro.write(b'1:7\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'1:7\r\n')
                self.ser_micro.flush()
                try:
                    self.is_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.is_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break
        if gesture_type == '3g':
            self.ser_micro.write(b'1:8\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'1:8\r\n')
                self.ser_micro.flush()
                try:
                    self.is_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.is_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break
        if gesture_type == '6g':
            self.ser_micro.write(b'1:9\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'1:9\r\n')
                self.ser_micro.flush()
                try:
                    self.is_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.is_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break
        if gesture_type == '8g':
            self.ser_micro.write(b'1:10\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'1:10\r\n')
                self.ser_micro.flush()
                try:
                    self.is_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.is_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break
        if gesture_type == 'freefall':
            self.ser_micro.write(b'1:11\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'1:11\r\n')
                self.ser_micro.flush()
                try:
                    self.is_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.is_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break

    def accelerometer_was_gesture(self, gesture_type):
        if gesture_type == 'shake':
            self.ser_micro.write(b'2:1\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'2:1\r\n')
                self.ser_micro.flush()
                try:
                    self.was_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.was_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break

        if gesture_type == 'up':
            self.ser_micro.write(b'2:2\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'2:2\r\n')
                self.ser_micro.flush()
                try:
                    self.was_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.was_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break

        if gesture_type == 'down':
            self.ser_micro.write(b'2:3\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'2:3\r\n')
                self.ser_micro.flush()
                try:
                    self.was_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.was_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break

        if gesture_type == 'left':
            self.ser_micro.write(b'2:4\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'2:4\r\n')
                self.ser_micro.flush()
                try:
                    self.was_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.was_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break
        if gesture_type == 'right':
            self.ser_micro.write(b'2:5\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'2:5\r\n')
                self.ser_micro.flush()
                try:
                    self.was_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.was_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break
        if gesture_type == 'face up':
            self.ser_micro.write(b'2:6\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'2:6\r\n')
                self.ser_micro.flush()
                try:
                    self.was_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.was_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break
        if gesture_type == 'face down':
            self.ser_micro.write(b'acceleromter\r\n')
            self.ser_micro.write(b'2:7\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'2:7\r\n')
                self.ser_micro.flush()
                try:
                    self.was_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.was_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break
        if gesture_type == '3g':
            self.ser_micro.write(b'2:8\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'2:8\r\n')
                self.ser_micro.flush()
                try:
                    self.was_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.was_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break
        if gesture_type == '6g':
            self.ser_micro.write(b'2:9\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'2:9\r\n')
                self.ser_micro.flush()
                try:
                    self.was_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.was_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break
        if gesture_type == '8g':
            self.ser_micro.write(b'2:10\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'2:10\r\n')
                self.ser_micro.flush()
                try:
                    self.was_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.was_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break
        if gesture_type == 'freefall':
            self.ser_micro.write(b'2:11\r\n')
            self.ser_micro.flush()
            while True:
                self.ser_micro.write(b'2:11\r\n')
                self.ser_micro.flush()
                try:
                    self.was_gesture = int(self.ser_micro.readline().decode('utf-8'))
                except:
                    continue
                else:
                    if self.was_gesture == 1:
                        sleep(1)
                        return True
                    else:
                        sleep(1)
                        return False
                    break


test = microbit_comms()
test.main()
while True:
    print(test.accelerometer_is_gesture('face up'))
