class Mammals:
    def __init__(self, mammary_glands, warm_blooded):
        self.mammary_glands = mammary_glands
        self.warm_blooded = warm_blooded
    def reproduce(self):
        print("I give rise to young ones")
class EggLaying(Mammals):
    def reproduce(self):
        print("I lay eggs, examples of I include duck-billed platipus and spiny ant eater")
animal1 = Mammals("yes","yes")
print(EggLaying("yes","yes").mammary_glands)
