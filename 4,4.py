def sum_of_list(numbers):
    return sum(numbers)

def main():
    user_input = input("Введіть елементи списку через пробіл: ")

    # Перетворення введених даних у список чисел
    numbers = [float(x) for x in user_input.split()]

    # Обчислення суми
    total = sum_of_list(numbers)

    # Виведення результатів
    print("Ваш список:", numbers)
    print("Сума елементів списку:", total)


# Запуск програми
main()
