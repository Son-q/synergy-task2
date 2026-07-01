# задача 2 - найти элементы больше B и их произведение

n = int(input("размер массива: "))
a = []
for i in range(n):
    a.append(int(input(f"a[{i}] = ")))

b = int(input("введите число B: "))

k = 0
p = 1
for x in a:
    if x > b:
        k += 1
        p *= x

if k == 0:
    p = 0

print("количество элементов больше", b, ":", k)
print("произведение:", p)
