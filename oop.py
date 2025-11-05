# ! class = blueprint 
# ! object = instance of class
class car():
    def __init__(self, model, color, speed, no_of_tyre):
        self.model = model
        self.color = color
        self.speed = speed
        self.no_of_tyre = no_of_tyre
    def accelerate (self):
        self.speed+=10
    def brake (self):
        self.speed-=10
    
car1 = car("mustang","blue",0,4)
car2 = car("honda'","black",18,4)
print(car1.model)
car1.accelerate()
car1.accelerate()
car1.accelerate()
car1.accelerate()
car1.accelerate()
car1.brake()
print(car1.speed)