import random
import time

coin_flip = random.randint(0, 1)
print("Coin In the Air____________")
if coin_flip == 0:
    time.sleep(10)
    print("TAILS")
elif coin_flip == 1:
    time.sleep(10)
    print("HEADS")
