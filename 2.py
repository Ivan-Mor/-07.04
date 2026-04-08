import math 
cat_a = float(input("Введите 1 катет: "))
cat_b = float(input("Введите 2 катет: "))
square = 0.5 * cat_a * cat_b

print(square)

gipotenuza = math.sqrt(cat_a ** 2 + cat_b ** 2)

print(gipotenuza)