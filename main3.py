class vehicle:
    def __init__(self,name,max,mile):
        self.name = name
        self.max = max
        self.mile = max
        
class bus(vehicle):
    pass

schoolbus = bus('school volvo',180,12)
print('vehicle name: ',schoolbus.name,'speed: ',schoolbus.max,'mileage: ',schoolbus.mile)