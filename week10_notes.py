
class Star:
    def __init__(self, name):
            self.name = name
    def get_name(self):
          return self.name
    def set_name(self,new_name):
          self.name = new_name
    def __str__(self):
          msg = ''
          msg += f'I am {self.name}, King of your planetary system.'
          return msg
    
star1 = Star("Me")

print(star1.set_name("newname"))


class PlanetarySystem:
    def __init__(self, _star):
        self.star = _star
        self.planets = []
    def add_planet(self, _planet):
         self.planets.append(_planet)
    def show_planets(self):
         for planet in self.planets:
              print(planet.get_name())


sun = Star("Sun")
ss = PlanetarySystem(sun)
