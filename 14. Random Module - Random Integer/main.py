import random
import myfirstmodule

# For Integer Value
random_integer = random.randint(1, 1000)
print(random_integer)

# For Float Value [If no range then it will take 0 to 1 else we have to give range]
# for range in random module with random method we have to multiply it with number till which we need range
# Example if we want to print random float number between 0.00000______ to 21.00000000____
# then we have to multiply it with 22
random_float = random.random()
random_float1 = random.random() * 22
print(random_float)
print(random_float1)

# This is imported module
print(myfirstmodule.pi)
print(myfirstmodule.b)
print(myfirstmodule.a)
