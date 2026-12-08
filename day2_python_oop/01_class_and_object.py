class Laptop:
    brand = 'Unknown'
    ram = 0

    def details(self):
        return f"Laptop(brand={self.brand}, ram={self.ram}GB)"

hp = Laptop()
hp.brand = 'HP'
hp.ram = 16

dell = Laptop()
dell.brand = 'Dell'
dell.ram = 8

print(hp.details())
print(dell.details())
print(type(hp))