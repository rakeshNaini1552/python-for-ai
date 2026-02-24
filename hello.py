import os

from dotenv import load_dotenv

# load_dotenv()  # Load environment variables from .env file

api_key = os.environ.get("API_KEY")
database_url = os.environ.get("DATABASE_URL")

print(f"API Key: {api_key}")
print(f"Database URL: {database_url}")


class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def bark(loudness) -> str:
        return f" barks: Woof! (loudness: {loudness})"

    def sniff(self):
        return f"{self.name} is sniffing around."


my_dog = Dog("Snoopy", "Golden Retriever")

print(my_dog.bark() + " " + my_dog.sniff())  # Output: Woof! Snoopy is sniffing around.


def calculate_total(items):
    total = 0
    for item in items:
        total += item["price"] * item["quantity"]
    return total


shopping_cart = [
    {
        "name": "apple",
        "price": 0.5,
        "quantity": 6,
    },
    {
        "name": "banana",
        "price": 0.3,
        "quantity": 8,
    },
]
print(calculate_total(shopping_cart))
