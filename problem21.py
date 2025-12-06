class car:
    def car_data(brand,fuel_condumed,distance_travelled):
        def car_milage(milage=distance_travelled/fuel_condumed):
            return milage
    car_data()

car1=[]
car1.append(car.car_data(brand="Toyota",fuel_condumed=10,distance_travelled=100))
car1.append(car.car_data(brand="kia",fuel_condumed=20,distance_travelled=80))
car1.append(car.car_data(brand="Tata",fuel_condumed=40,distance_travelled=60))
print(car1)

