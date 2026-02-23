class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def bark(loudness)-> str:
        return f" barks: Woof! (loudness: {loudness})"
    
    def sniff(self):
        return f"{self.name} is sniffing around."
    
my_dog = Dog("Snoopy", "Golden Retriever")

print(my_dog.bark() + " " + my_dog.sniff())  # Output: Woof! Snoopy is sniffing around.