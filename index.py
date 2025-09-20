def calculator():
    while True:
        try:
            # Ввод чисел
            num1 = float(input("Введите первое число: "))
            num2 = float(input("Введите второе число: "))

            # Выбор операции
            print("\nВыберите операцию:")
            print("1 - сложение (+)")
            print("2 - вычитание (-)")
            print("3 - умножение (*)")
            print("4 - деление (/)")
            print("5 - выход")

            choice = input("Ваш выбор: ")

            if choice == "1" or choice == "+":
                print(f"Результат: {num1 + num2}")
            elif choice == "2" or choice == "-":
                print(f"Результат: {num1 - num2}")
            elif choice == "3" or choice == "*":
                print(f"Результат: {num1 * num2}")
            elif choice == "4" or choice == "/":
                if num2 == 0:
                    print("Ошибка: деление на ноль!")
                else:
                    print(f"Результат: {num1 / num2}")
            elif choice == "5":
                print("Выход из программы...")
                break
            else:
                print("Неверный выбор, попробуйте снова.")

        except ValueError:
            print("Ошибка: введите корректные числа.")

        print("\n" + "-" * 30 + "\n")


if __name__ == "__main__":
    calculator()
