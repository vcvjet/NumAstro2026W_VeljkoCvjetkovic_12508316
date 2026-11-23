
#############################################################################

class Star:
	def __init__(self, name, mass, radius, temperature):
		self.name = name
		self.mass = mass
		self.radius = radius
		self.temperature = temperature

	def print_info(self):
        	print(f"--- Star Information ---")
        	print(f"Name:        {self.name}")
        	print(f"Radius:      {self.radius} solar radii")
        	print(f"Mass:        {self.mass} solar masses")
        	print(f"Temperature: {self.temperature} Kelvin")

	def is_FGKM(self, t_limit=7300):
        	print(self.temperature < t_limit)

	def __str__(self):
        	return f"Star: {self.name} | Radius: {self.radius} R☉ | Mass: {self.mass} M☉ | Temperature: {self.temperature} K"


if  __name__ == "__main__":
    print ("\n Running stars.py directly \n")
