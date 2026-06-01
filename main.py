import random
import time

print("Üdv. Ez az alkalmazás egy véletlenszám-generátor, mely pythonban készült.")
time.sleep(5)
print("A program 1-től 100-ig tud generálni számokat.")
time.sleep(5)

input("Nyomj egy entert a folytatáshoz...")
print("Generálom.")
time.sleep(2)
print("Generálom..")
time.sleep(2)
print("Generálom...")
time.sleep(3)
print("A szám: " + str(random.randint(1, 100)))
time.sleep(5)
input("Nyomj egy entert a kilépéshez...")