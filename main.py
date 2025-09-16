import random

def game():
    secret_number = random.randint(1, 100)
    max_attempts = 10
    attempts = 0

    print("угадай число от 1 до 100")
    while attempts < max_attempts:
        try:
            guess= int(input(f"Попытка {attempts + 1} из {max_attempts}. Напиши число: "))
            if not 1 <= guess <= 100:
                print("Ошибка! Число должно быть от 1 до 100")
                continue
        except ValueError:
            print("Ошибка! Напиши число")
            continue

        attempts += 1

        if guess == secret_number:
            print(f"Ты угадал число {secret_number} за {attempts} попыток")
            break
        elif guess < secret_number:
            print("Маленькое число")
        else:
            print("Большое число")
    else:
        print(f"Игра окончена! Закончились поппытки, загаданное число. {secret_number}")

if __name__ == "__main__":
    game()