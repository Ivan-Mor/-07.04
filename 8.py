num = int(input("Введите число: "))

total = 0

while num > 0:
    digit = num % 10
    num //= 10
    total += digit

print(total)