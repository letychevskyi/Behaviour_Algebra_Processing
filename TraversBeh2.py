import matplotlib.pyplot as plt
import ast
import re
import sys
import math
import Loading
from Action import find_content
from Action import evaluate_precondition
from Action import execute_action
import pdb


def process_behaviour(s):
    global EnvList, TRACES

    #print("Зайшов в доданок " + s)

    # Розділяємо рядок за крапкою
    actions = s.split('.')
    #pdb.set_trace()
    # Друкуємо підрядки по черзі
    for action in actions: #обробити всі дії в доданку s поточної поведінки
        trace.append(action)


        if not action.startswith("B"):
            actionContent = find_content(action,ActList)
            if actionContent == "None":
                print("Action " + action + " is missing")
                sys.exit()
            TR = evaluate_precondition(EnvList, actionContent["precondition"])
            if TR == True:
                #pdb.set_trace()


                print("\nДія " + action + " виконувана")
                #print("Додаємо нове середовище")
                #print(envir)
                print(EnvList)
                EnvList = execute_action(EnvList.copy(), actionContent["postcondition"])
                envir.append(EnvList.copy())
            else:

                remove_after_star(trace)
                if len(envir) > 3:
                    remove_after_star(envir)

                #pdb.set_trace()

                print("\nДія " + action + " не виконувана")
                #print("Повернулись до попереднього середовища на початку поведінки")
                #print(envir)
                print(EnvList)
                EnvList = envir[-2]

                return "Null"


    # Перевіряємо останній підрядок
    last_sub = actions[-1]
    if last_sub.startswith("B"):
        trace[-1] = "*"
        envir.append("*")

        return last_sub
    else:
        #print("NEXT")
        #print(trace)
        #print(envir)
        trace_name = "Output/trace" + str(TRACES) + ".txt"
        with open(trace_name, "w") as f:
            for item in envir:
                if item != "*":
                    f.write(str(item) + "\n")
        trace_name = "Output/traceBeh" + str(TRACES) + ".txt"
        with open(trace_name, "w") as g:
            for item in trace:
                g.write(str(item) + ", ")
        TRACES += 1

        remove_after_star(trace)
        if (len(envir) > 3):
            remove_after_star(envir)  #прибрав поточнф дії
        EnvList = envir[-2]

        print("\nСтворили трасу")
        #print("Повернулись до попереднього середовища на початку поведінки")
        #print(envir)
        print(EnvList)

        return "Null"


def remove_after_star(lst):
    """
    Видаляє всі елементи з кінця списку до останньої зірочки '*'.
    Якщо остання зірочка остання у списку — нічого не видаляється.
    """
    # Знаходимо індекс останньої зірочки
    last_star_index = None
    for i in reversed(range(len(lst))):
        if lst[i] == '*':
            last_star_index = i
            break

    # Якщо зірочка знайдена і вона не остання, видаляємо все після неї
    if last_star_index is not None and last_star_index != len(lst) - 1:
        del lst[last_star_index + 1:]






def find_behaviour_index(search_string, list_of_lists):
    """
    Пошук індексу підсписку, у якого перший елемент дорівнює search_string.

    Параметри:
    search_string : str  - рядок для пошуку
    list_of_lists : list - список списків

    Повертає:
    int - індекс першого підсписку або -1, якщо не знайдено
    """
    for index, sublist in enumerate(list_of_lists):
        if len(sublist) >= 2 and sublist[0] == search_string:
            return index
    return -1  # якщо не знайдено


def beh_travers(X):

    global EnvList, BehList
    print("Зайшов у поведінку " + str(X))

    #pdb.set_trace()
    for eq in X[1:]: # пройтись по всім доданкам поведінки
        LastBehTerm = process_behaviour(eq)  #Обробити доданок
        if (LastBehTerm != "Null"):
            SearchNumber = find_behaviour_index(LastBehTerm, BehList)
            if (SearchNumber == -1):
                print("Behavior " + LastBehTerm + " is missing")
                sys.exit()
            beh_travers(BehList[SearchNumber])


    if(len(envir) > 3):
        del envir[-1]
        del trace[-1]
        remove_after_star(envir)
        remove_after_star(trace)
    EnvList = envir[-2]
    return


def plot_from_trace(filename: str, key_x: str, key_y: str):
    global GRAPHS

    x_vals = []
    y_vals = []

    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue  # пропускаємо порожні рядки

            d = ast.literal_eval(line.strip())  # безпечне перетворення в dict

            if key_x not in d or key_y not in d:
                raise KeyError(f"Ключ '{key_x}' або '{key_y}' відсутній у {d}")

            x_vals.append(d[key_x])
            y_vals.append(d[key_y])

    trace_name = "graph" + str(GRAPHS) + ".txt"
    with open(trace_name, "w") as g:
        for item in y_vals:
            g.write(str(item) + "\n")
    GRAPHS += 1

    plt.plot(x_vals, y_vals, marker="o")
    plt.xlabel(key_x)
    plt.ylabel(key_y)
    plt.grid(True)
    plt.show()





#pdb.set_trace()

class Tee:
    def __init__(self, *files):
        self.files = files

    def write(self, data):
        for f in self.files:
            f.write(data)
            f.flush()

    def flush(self):
        for f in self.files:
            f.flush()

log_file = open("Output/output.txt", "w", encoding="utf-8")
original_stdout = sys.stdout
sys.stdout = Tee(original_stdout, log_file)



sys.setrecursionlimit(50000)

TRACES = 0
GRAPHS = 0
filePrefix = "Tests/Test_1"
#filePrefix = "Tests/model1New"
#filePrefix = "Tests/Test_3"
filename = filePrefix + '.beh'
try:
    BehList= Loading.parse_beh_file(filename)
    print(BehList)
except ValueError as e:
    print(e)
    sys.exit()



filename = filePrefix + '.act'
try:
    ActList= Loading.parse_action_file_to_dict(filename)
    print(ActList)
except ValueError as e:
    print(e)
    sys.exit()

filename = filePrefix + '.ini'
try:
    EnvList= Loading.load_environment_from_file(filename)
    print(EnvList)
except ValueError as e:
    print(e)
    sys.exit()


trace = ["*"]
envir = ["*",EnvList.copy(),"*"]

beh_travers(BehList[0])
#plot_from_trace("trace0.txt","time","fuelMass_neutronNum")
#plot_from_trace("trace0.txt","time","fuelMass_densityN")

#plot_from_trace("trace0.txt","crankshaftRotationAngle","pressureInCylinder")
#plot_from_trace("trace0.txt","crankshaftRotationAngle","fuelMass_densityN")

sys.stdout = original_stdout
log_file.close()





