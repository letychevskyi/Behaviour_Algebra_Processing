import math
import re



def execute_action(Env, operations_str):


    """
    Виконує рядок присвоювань, розділених ';'.
    Ліва частина — нове значення змінної.
    Права частина — вираз тільки зі старих значень.

    vars_dict : dict
    operations_str : str

    Повертає:
    dict (оновлений словник)
    """

    # Дозволені функції
    allowed_funcs = {
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "sqrt": math.sqrt,
        "ln": math.log,
        "pi": math.pi,
        "pow": pow
    }

    operations = operations_str.split(";")

    for op in operations:
        op = op.strip()
        if not op:
            continue

        # Перевірка присвоювання
        if "=" not in op:
            raise ValueError(f"Неправильне присвоювання: '{op}'")

        var_name, expr = op.split("=", 1)
        var_name = var_name.strip()
        expr = expr.strip()

        if not var_name:
            raise ValueError(f"Порожнє ім'я змінної у '{op}'")

        # 🔒 Перевірка: у виразі тільки старі змінні
        tokens = re.findall(r"[a-zA-Z_]\w*", expr)
        for t in tokens:
            if t not in Env and t not in allowed_funcs:
                raise ValueError(f"Невідома змінна або функція '{t}' у '{op}'")

        # Контекст обчислення
        context = {"__builtins__": None}
        context.update(allowed_funcs)
        context.update(Env)

        try:
            value = eval(expr, context)
        except Exception as e:
            raise ValueError(f"Помилка у виразі '{op}': {e}")


        Env[var_name] = value

    return Env

def find_content(a, list_of_dict):
    result = "None"

    for d in list_of_dict:
        if d.get("name") == a:
            result = d
            break
    return result


def evaluate_precondition(EnvList, expression):


    """
    Обчислює логічний вираз і повертає True або False.

    parameters:
        variables  : dict — значення всіх змінних
        expression : str  — логічний вираз

    returns:
        bool

    raises:
        ValueError — якщо формат порушено або вираз некоректний
    """


    # Дозволені функції та константи




    allowed_funcs = {
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "sqrt": math.sqrt,
        "pi": math.pi,
        "ln": math.log,
        "pow": pow,
        "True": True,
        "False": False
    }

    replacements = {
        "&&": "and",
        "||": "or",
        "¬": "not "
    }

    for k, v in replacements.items():
        expression = expression.replace(k, v)
    allowed_keywords = {"and", "or", "not"}

    # 🔒 Перевірка: дозволені лише відомі імена
    tokens = re.findall(r"[a-zA-Z_]\w*", expression)
    for token in tokens:
        if (
            token not in EnvList
            and token not in allowed_funcs
            and token not in allowed_keywords
        ):
            raise ValueError(f"Недозволений ідентифікатор у виразі: '{token}'")

    # Контекст виконання
    context = {"__builtins__": None}
    context.update(allowed_funcs)
    context.update(EnvList)

    # Обчислення виразу
    try:
        result = eval(expression, context)
    except Exception as e:
        raise ValueError(f"Помилка формату або обчислення виразу: {e}")
    # Результат має бути логічним
    if not isinstance(result, bool):
        raise ValueError("Вираз не є логічним (результат не True/False)")

    return result

