# Програма для введення, сортування та виводу назв розділів документа
# Автор: Меньших Захарій
# Запитуємо кількість розділів
while True:
    try:
        n = int(input("Введіть кількість розділів (1–20): "))
        if n <= 0:
            print(" Кількість не може бути від’ємною або нульовою. Спробуйте ще раз.")
        elif n > 20:
            print(" Максимум можна ввести 20 розділів.")
        else:
            break
    except ValueError:
        print(" Введіть ціле число, а не дробове або текст.")

# Запитуємо метод сортування
print("\nОберіть метод сортування:")
print("1 — За зростанням (A → Я)")
print("2 — За спаданням (Я → A)")
print("3 — За довжиною назви")

method = input("Ваш вибір (1/2/3): ")

# Введення назв розділів
sections = []
for i in range(n):
    title = input(f"Введіть назву розділу №{i + 1}: ").strip()
    sections.append(title)

# Видаляємо дублікати за допомогою множини (set)
unique_sections = list(set(sections))

# Сортування відповідно до вибору користувача
if method == "1":
    unique_sections.sort()
elif method == "2":
    unique_sections.sort(reverse=True)
elif method == "3":
    unique_sections.sort(key=len)
else:
    print(" Невірний вибір. Сортування за замовчуванням (A → Я).")
    unique_sections.sort()

# Виводимо результат
print("\n Відсортовані назви розділів:")
for i, title in enumerate(unique_sections, start=1):
    print(f"{i}. {title}")