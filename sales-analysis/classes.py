class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

#note notation: __init__ to define variables/attribs, SELF always

# Create dog objects - using positional arguments
dog1 = Dog("Buddy", "Golden Retriever")
dog2 = Dog("Max", "Beagle")
#note self is ignored in call

# Or with named arguments (clearer)
dog3 = Dog(name="Charlie", breed="Poodle")

print(dog1.name)   # Buddy
print(dog2.breed)  # Beagle