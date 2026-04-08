str = input("Введите строку: ")


first = str[::-1]
second = str[0]

print(first)  

if not str[0] == "h" and str[-1] == 'h':
    new_str = str.replace("h", "H")
    print(new_str)  