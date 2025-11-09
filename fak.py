import math

def calculate_factorial(n):
    """Вычисляет факториал числа n с использованием math.factorial для оптимизации."""
    return math.factorial(n)

def main():
    print("Программа для вычисления факториала числа.")
    
    try:
        # Запрос ввода у пользователя
        user_input = input("Введите положительное целое число: ")
        number = int(user_input)
        
        # Проверка на отрицательное число
        if number < 0:
            raise ValueError("Факториал отрицательного числа не определен.")
        
        # Вычисление факториала
        result = calculate_factorial(number)
        print(f"Факториал числа {number} равен: {result}")
    
    except ValueError as ve:
        # Обработка ошибок: нечисловой ввод или отрицательное число
        if "invalid literal for int()" in str(ve):
            print("Ошибка: Введено нечисловое значение.")
        else:
            print(f"Ошибка: {ve}")
    
    except Exception as e:
        # Обработка других возможных ошибок
        print(f"Произошла непредвиденная ошибка: {e}")

if __name__ == "__main__":
    main()