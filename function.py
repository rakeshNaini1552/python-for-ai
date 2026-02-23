def greet(first_name, last_name="Rakesh"):
    name = "jack"
    print(f"Hello, {first_name} {last_name}!")

    return name

print(greet("John"))
from math import sqrt as square_root, pi as PI

print(square_root(16))
print(PI)

import datetime as dt

birthday = dt.datetime(2000, 5, 15)
age = (dt.datetime.now() - birthday).days // 365
print(f"You are approximately {age} years old.")



import pandas as pd