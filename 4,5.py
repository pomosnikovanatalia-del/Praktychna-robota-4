def analyze_digits(input_digits):
    # Створюємо множину всіх цифр
    all_digits = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}

    digit_list = [int(ch) for ch in input_digits if ch.isdigit()]

    if not digit_list:
        print("Ви не ввели жодної цифри!")
        return

    count_dict = {digit: digit_list.count(digit) for digit in all_digits}

    max_count = max(count_dict.values())

    most_common_digits = {d for d, count in count_dict.items() if count == max_count and count > 0}

    # Якщо всі цифри зустрілися однаково або жодна — перетворюємо множину на список
    if not most_common_digits or len(most_common_digits) == len(all_digits):
        result_list = list(count_dict.items())
        print("Усі цифри зустрічаються однаково. Ось їх частоти:")
        print(result_list)
        print("Перетворено назад у множину (по цифрах):", set(all_digits))
    else:
        print("Цифри, яких найбільше:", most_common_digits)
    print("Кількість кожної цифри:", count_dict)


def main():
    user_input = input("Введіть набір цифр: ")
    analyze_digits(user_input)

main()
