N = int(input("Введіть кількість елементів масиву N: "))

arr = []
for i in range(N):
    element = int(input(f"Введіть елемент {i + 1}: "))
    arr.append(element)

# Обчислення суми додатніх парних елементів
sum_positive_even = 0
for num in arr:
    if num > 0 and num % 2 == 0:
        sum_positive_even += num

print("Сума додатніх парних елементів масиву:", sum_positive_even)