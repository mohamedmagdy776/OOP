class car:
    def __init__(self, carname, caryear, model):
        self.carname = carname
        self.caryear = caryear
        self.model = model
        self.speed = 0
        
    def acc(self):
        self.speed +=10
        
    def breaks(self):
        self.speed -=10
        
    def get_speed(self):
        return self.speed
    
my_car= car("mercedes", "s6", 2025)
print(my_car.carname, my_car.caryear, my_car.model)

my_car.acc()
my_car.acc()
my_car.acc()
my_car.breaks()

print(my_car.get_speed())
      
