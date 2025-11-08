class LandRover:
    def __init__(self,model):
        self.model=model
    def driving(self):
        print(f"Driving a LandRover {self.model} ")
class Defender(LandRover):
    def __init__(self,model,colour):
        super().__init__(model)
        self.colour=colour
    def driving(self):
        super().driving()
        print(f"Driving a {self.colour} LandRover Defender ")
d1=Defender(130,"black")
d1.driving()