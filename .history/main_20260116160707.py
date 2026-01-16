class cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age
   
    def info(self):
        print(f"I am a cat named {self.name} and I am {self.age} years old.")

    def make_sound(self):
        print("Meow")

class dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
   
    def info(self):
        print(f"I am a dog named {self.name} and I am {self.age} years old.")

    def make_sound(self):
        print("Bark")

cat1 = cat("Dodo",2.5)
dog1 = dog("Tyson",8)

for animal in (cat1, dog1):
    animal.info()
    animal.make_sound()
      animal.info()