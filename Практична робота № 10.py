import random

# Генеруємо файл із випадковими числами
f = open("Книга1.txt", "w")
for i in range(1048576):
    n = random.randint(-2147483648, 2147483647)
    f.write(str(n) + "\n")
f.close()

# Читаємо числа з файлу
spisok = []
f = open("Книга1.txt", "r")
for line in f:
    if line.strip() != "":
        spisok.append(int(line.strip()))
f.close()

# Знаходимо мінімум та максимум
mini = spisok[0]
maxi = spisok[0]

for x in spisok:
    if x < mini:
        mini = x
    if x > maxi:
        maxi = x

print("Зчитано", len(spisok), "елементів")
print("Minimum -->", mini)
print("Maximum -->", maxi)
