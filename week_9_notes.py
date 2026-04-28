import math
num = 2
num = num.__add__(3)
print(num)
# + is an alias for __add__()

lyst = [7,8,9]
lyst.__getitem__(1)
#same as lyst[1]

'''
class Classname:
    def method1():
        ####
    def method2():
        ####
'''

class Planet:
    def __init__(self,_name,_radius,_mass):
        self.name = _name
        self.radius = _radius
        self.mass = _mass

    def get_name(self):
        return self.name
    def get_radius(self):
        return self.radius
    def get_mass(self):
        return self.mass
    
    def get_volume(self):
        volume = 4/3 * math.pi * self.radius ** 3
        return volume
    
    def set_name(self, new_name):
        self.name = new_name

planet1 = Planet("X25",450,1000)
planet2 = Planet("Z37",500,5000)
print(planet1.get_name(), planet1.get_mass(),planet1.get_volume())

class Cat:
    def __init__(self,catname,catage,catcolor):
        self.name = catname
        self.age = catage
        self.color = catcolor

cat1 = Cat("Constellation",2,"Black")

print(f"{cat1.name} is {cat1.age}")