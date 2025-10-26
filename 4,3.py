# Функція для видалення елементів з непарними номерами
def remove_odd_positions(lst):
    return [lst[i] for i in range(len(lst)) if i % 2 == 0]

# Основна частина програми
print("Введіть елементи списку через пробіл:")
user_input = input()
lst = user_input.split()

lst = [int(x) for x in lst]

print("Початковий список:", lst)

# Виклик функцію
new_list = remove_odd_positions(lst)

print("Список після видалення елементів з непарним номером:", new_list)
