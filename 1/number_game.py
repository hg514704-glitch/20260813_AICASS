import random


def number_game():
    secret_number = random.randint(1, 45)
    attempts = 0

    print("=== 1부터 45 사이의 숫자 맞추기 게임 ===")
    print("1~45 범위의 숫자를 맞춰보세요!")

    while True:
        try:
            guess = int(input("숫자를 입력하세요 (1~45): "))
        except ValueError:
            print("잘못된 입력입니다. 숫자만 입력해 주세요.")
            continue

        attempts += 1

        if guess < 1 or guess > 45:
            print("1부터 45 사이의 숫자를 입력해 주세요.")
            continue

        if guess < secret_number:
            print("UP! 더 큰 숫자를 입력해 보세요.")
        elif guess > secret_number:
            print("DOWN! 더 작은 숫자를 입력해 보세요.")
        else:
            print(f"정답입니다! {attempts}번 만에 맞추셨습니다.")
            break


if __name__ == "__main__":
    number_game()
