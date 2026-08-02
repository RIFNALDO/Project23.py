class dog:
    

    def __init__(self, color,breed):
        self.color = color
        self.breed = breed

dog1 = dog("black", "German shepherd")
dog2 = dog(" Golden", "Golden retriver")


print(dog1.color, dog1.breed)
print(dog2.color, dog2.breed)