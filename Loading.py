
import re

def parse_beh_file(filename):
    equalities_list = []

    # Дозволені символи у доданках: літери, цифри, підкреслення, крапка, ¬
    term_pattern = re.compile(r'^[A-Za-z0-9_.¬(),]+$')

    with open(filename, 'r', encoding='utf-8') as f:
        for line_number, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue  # Пропускаємо порожні рядки

            # Розділяємо рівності по комі, ігноруємо порожні після останньої коми
            equalities = [e.strip() for e in line.split(',') if e.strip()]

            for eq in equalities:
                if '=' not in eq:
                    raise ValueError(f"Помилка формату в рядку {line_number}")

                left, right = eq.split('=', 1)
                left = left.strip()
                right = right.strip()

                if not left:
                    raise ValueError(f"Помилка формату в рядку {line_number}")

                # Розбиваємо праву частину по "+"
                terms = [t.strip() for t in right.split('+') if t.strip()]

                # Перевірка кожного доданка
                for t in terms:
                    if not term_pattern.match(t):
                        raise ValueError(f"Помилка формату в рядку {line_number}")

                # Формуємо список для рівності
                equality_list = [left] + terms
                equalities_list.append(equality_list)

    return equalities_list


def parse_action_file_to_dict(filename):
    """
    Зчитує файл, де рядки розділені комами.
    Кожен рядок має формат: підрядок1 : підрядок2 -> підрядок3
    Повертає список словників для кожного рядка.
    Викидає ValueError, якщо формат порушено.
    """
    result = []

    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read().strip()  # зчитуємо весь файл
    except FileNotFoundError:
        raise FileNotFoundError(f"Файл {filename} не знайдено.")

    # Розділяємо рядки за комами
    lines = content.split(",")

    for line in lines:
        line = line.strip()  # прибираємо зайві пробіли
        # Перевіряємо наявність ":" і "->"
        if ":" not in line or "->" not in line:
            raise ValueError(f"Неправильний формат рядка: '{line}'")

        try:
            name_part, rest = line.split(":", 1)  # розділяємо по першій ":"
            pre_part, post_part = rest.split("->", 1)  # розділяємо по першій "->"
        except ValueError:
            raise ValueError(f"Неправильний формат рядка: '{line}'")

        # Створюємо словник і додаємо до списку
        result.append({
            "name": name_part.strip(),
            "precondition": pre_part.strip(),
            "postcondition": post_part.strip()
        })

    return result


def load_environment_from_file(filename):
    """
    Зчитує файл, де рівності розділені '&', формат кожної рівності: name==number.
    Повертає словник {name: number}.
    Викидає ValueError, якщо формат порушено.

    Параметри:
    filename : str - ім'я файлу

    Повертає:
    dict - словник змінних
    """
    variables = {}

    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read().strip()
    except FileNotFoundError:
        raise FileNotFoundError(f"Файл {filename} не знайдено.")

    # Розділяємо рівності за '&'
    assignments = content.split("&&")

    for assign in assignments:
        assign = assign.strip()

        # Перевірка на наявність подвійного ==
        if "==" not in assign:
            raise ValueError(f"Неправильний формат рівності (відсутнє '=='): '{assign}'")

        # Розділяємо на ім'я змінної та значення
        parts = assign.split("==", 1)
        if len(parts) != 2:
            raise ValueError(f"Неправильний формат рівності: '{assign}'")

        name, value = parts
        name = name.strip()
        value = value.strip()

        if not name:
            raise ValueError(f"Порожнє ім'я змінної у рівності: '{assign}'")
        if not value:
            raise ValueError(f"Порожнє значення у рівності: '{assign}'")

        # Перетворюємо значення на число
        try:
            if "." in value:
                value = float(value)
            else:
                value = int(value)
        except ValueError:
            raise ValueError(f"Неправильне число: '{value}' у рівності '{assign}'")

        variables[name] = value

    return variables
