class Dog:
    def sound(self):
        print("Barking")
class Cat:
    def sound(self):
        print("Meowing")
d1=Dog()
c1=Cat()
d1.sound()
c1.sound()

class Vehicle:
    def start(self):
        print("\nVehicle is starting")
class Car(Vehicle):
    def start(self):
        print("Car is starting")
v=Vehicle()
c=Car()

v.start()
c.start()

class Pen:
    def write(self):
        print("\nPen is writing")

class Keyboard:
    def write(self):
        print("Keyboard is typing")

def start_writing(item):
    item.write()

p1 = Pen()
k1 = Keyboard()

start_writing(p1)
start_writing(k1)

class Mobile:
    def charge(self):
        print("\nMobile is charging")
class Laptop:
    def charge(self):
        print("Laptop is charging")

def device_charge(device):
    device.charge()
m=Mobile()
l=Laptop()

device_charge(m)
device_charge(l)
