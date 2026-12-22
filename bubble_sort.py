import random

random.seed(42)                      # фиксированный seed — данные одинаковые у всех
BASE = [random.randint(0, 9999) for _ in range(5000)]

DATA = {
    "A_random":       BASE,                                   # случайные
    "B_sorted":       sorted(BASE),                           # отсортированы по возрастанию
    "C_reverse":      sorted(BASE, reverse=True),             # отсортированы по убыванию
    "D_nearly":       None,                                   # почти отсортированные (см. ниже)
    "E_dups":         [random.randint(0, 49) for _ in range(5000)],  # всего 50 уникальных значений
}

# Набор D: отсортированный массив + 50 случайных перестановок соседних пар
D = sorted(BASE)
for _ in range(50):
    i = random.randint(0, len(D) - 2)
    D[i], D[i+1] = D[i+1], D[i]
DATA["D_nearly"] = D


def bubble_sort(a):
    work = a.copy()
    n = len(work)
    cmp = 0
    swaps = 0
    for i in range(n):
        for j in range(n-1-i):
            cmp += 1
            if work[j] > work[j+1]:
                work[j], work[j+1] = work[j+1], work[j]
                swaps += 1
    return work, cmp, swaps

for name, dataset in DATA.items():
    result, cmp, swaps = bubble_sort(dataset)
    is_ok = (result == sorted(dataset))
    print(f"{name}: Сравнений={cmp}, обменов={swaps}, проверка={is_ok}")


