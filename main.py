from random import choice


def main():
    print("==Програма для сортувань назв розділів==")
    while True:
        try:
            n = int(input("Введіть кількість розділів 1-20: "))
            if n <= 0 or n > 20:
                print("Кількість має бути від 1 до 20.")
                continue
            break
        except ValueError:
            print("Введіть ціле число.")
    print("\nОберіть метіод сортування: ")
    print("1 - За зростанням(А-Я)")
    print("2 - За спаданням(Я-А)")
    print("3 - За довжиню назви")
    while True:
        choice = input("Ваш вибір (1/2/3): ")
        if choice in ["1","2","3"]:
            break
        print("Невірний вибір. Введіть (1/2/3).")
    sections = []
    for i in range(n):
        name = input(f"Введіть назву розділа {i+1}: ")
        sections.append(name)

    sections = list(set(sections))

    if choice == "1":
        sections.sort()
    elif choice == "2":
        sections.sort(reverse=True)
    elif choice == "3":
        sections.sort(key=len)

    print("\n=== Відсортовані розділи ===")
    for i, name in enumerate(sections, start=1):
        print(f"{i}. {name}")
    print("\n Сортування завершено!")

if __name__ == "__main__":
    main()