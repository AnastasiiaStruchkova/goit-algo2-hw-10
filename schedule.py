class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = set(can_teach_subjects)
        self.assigned_subjects = set()


def create_schedule(subjects, teachers):
    uncovered = set(subjects)
    schedule = []
    
    # Створюємо копію списку, щоб не мутувати оригінальний список викладачів
    available_teachers = list(teachers)

    while uncovered:
        # Шукаємо найкращого викладача за двома критеріями:
        # 1. Максимум покритих нових предметів (len(can_teach_subjects & uncovered))
        # 2. Мінімум за віком (-t.age забезпечує, що при однаковій кількості предметів виграє молодший)
        best = max(
            available_teachers,
            key=lambda t: (len(t.can_teach_subjects & uncovered), -t.age),
            default=None
        )

        # Якщо не знайшли викладача або він не покриває жодного НОВОГО предмета
        if best is None or len(best.can_teach_subjects & uncovered) == 0:
            return None

        # Призначаємо тільки ті предмети, які ще не були покриті
        best.assigned_subjects = best.can_teach_subjects & uncovered
        uncovered -= best.assigned_subjects
        
        schedule.append(best)
        available_teachers.remove(best)

    return schedule


if __name__ == '__main__':
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}

    teachers = [
        Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', {'Математика', 'Фізика'}),
        Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com', {'Хімія'}),
        Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', {'Інформатика', 'Математика'}),
        Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}),
        Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com', {'Фізика', 'Інформатика'}),
        Teacher('Олена', 'Гриценко', 42, 'o.grytsenko@example.com', {'Біологія'}),
    ]

    schedule = create_schedule(subjects, teachers)

    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")