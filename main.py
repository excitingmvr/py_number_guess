import random

LOW = 1
HIGH = 100
NOTICE_EVERY = 5  # 이 횟수마다 시도 횟수를 알려준다


def ask_guess() -> int:
    """범위 안의 정수를 입력받을 때까지 반복해서 묻는다."""
    while True:
        raw = input(f"{LOW}~{HIGH} 사이 숫자를 입력하세요: ").strip()
        try:
            guess = int(raw)
        except ValueError:
            print("숫자를 입력해 주세요.")
            continue
        if not LOW <= guess <= HIGH:
            print(f"{LOW}~{HIGH} 범위 안의 숫자를 입력해 주세요.")
            continue
        return guess


def ask_play_again() -> bool:
    """y/n 답을 받을 때까지 반복해서 묻는다."""
    while True:
        answer = input("한 판 더 할까요? (y/n): ").strip().lower()
        if answer in ("y", "yes", "ㅇ", "예", "네"):
            return True
        if answer in ("n", "no", "ㄴ", "아니오", "아니요"):
            return False
        print("y 또는 n으로 답해 주세요.")


def play_round() -> None:
    target = random.randint(LOW, HIGH)
    attempts = 0
    while True:
        guess = ask_guess()
        attempts += 1
        if guess > target:
            print("Too high")
        elif guess < target:
            print("Too low")
        else:
            print(f"정답! {attempts}번 만에 맞췄어요.")
            return
        if attempts % NOTICE_EVERY == 0:
            print(f"🔔 벌써 {attempts}번째 시도예요! 힘내세요.")


def main() -> None:
    print(f"숫자 맞추기 게임! {LOW}~{HIGH} 사이 숫자를 맞춰 보세요.")
    try:
        while True:
            play_round()
            if not ask_play_again():
                print("게임을 종료합니다. 고마워요!")
                break
    except (KeyboardInterrupt, EOFError):
        print("\n게임을 종료합니다.")


if __name__ == "__main__":
    main()
