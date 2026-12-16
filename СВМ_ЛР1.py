import numpy as np

# Печатать числа с 6 знаками после запятой и без записи вида 1e-05
np.set_printoptions(precision=6, suppress=True)

A = np.array([[10.64, 2.13, -1.47, 0.82],
              [1.72, 13.25, 1.16, -2.08],
              [-2.14, 1.36, 11.83, 1.57],
              [1.25, -1.48, 2.06, 12.74]])

b = np.array([14.36, 18.71, 16.52, 20.18])


# Невязка
def residual(A, b, x):
    r = A @ x - b
    return np.linalg.norm(r)



# Проверка, что матрица решаема
det = np.linalg.det(A)
if abs(det) > 1e-12:
    print(f"Определитель = {det:.4f}, он не равен нулю, значит решение единственное.")
else:
    print("Определитель равен нулю, система вырождена.")

# Решение через библиотеку (эталон)
x_lib = np.linalg.solve(A, b)
print("\nnumpy.linalg.solve")
print("Решение:", x_lib)
print("Невязка:", residual(A, b, x_lib))


# Метод Гаусса
def gauss(A, b, pivot=False):
    A = A.astype(float)
    b = b.astype(float)
    n = len(b)                 # число уравнений

    # Прямой ход
    for k in range(n - 1):     # k - номер столбца, который обнуляем
        # Выбор ведущего элемента для точности вычислений (pivot=False - обычный, pivot=True - с выбором ведущего)
        if pivot:
            p = k + np.argmax(np.abs(A[k:, k]))
            if p != k:
                A[[k, p]] = A[[p, k]]
                b[[k, p]] = b[[p, k]]

        for i in range(k + 1, n):          # все строки ниже строки k
            m = A[i, k] / A[k, k]
            A[i, k:] -= m * A[k, k:]
            b[i] -= m * b[k]

    # Обратный ход
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        s = 0
        for j in range(i + 1, n):          # сумма по уже найденным неизвестным
            s += A[i, j] * x[j]
        x[i] = (b[i] - s) / A[i, i]
    return x


x_gauss = gauss(A, b)
print("\nМетод Гаусса")
print("Решение:", x_gauss)
print("Невязка:", residual(A, b, x_gauss))
print("Отличие от numpy:", np.max(np.abs(x_gauss - x_lib)))

x_pivot = gauss(A, b, pivot=True)
print("\nМетод Гаусса с выбором ведущего элемента")
print("Решение:", x_pivot)
print("Невязка:", residual(A, b, x_pivot))
print("Отличие от numpy:", np.max(np.abs(x_pivot - x_lib)))

# Проверка диагонального преобладания (для сходимости итерационных методов)
dominance = True
for i in range(4):
    diag = abs(A[i, i])                     # модуль диагонального элемента
    others = np.sum(np.abs(A[i])) - diag    # сумма модулей остальных элементов строки
    if diag <= others:
        dominance = False
print("\nДиагональное преобладание выполнено:", dominance)


# Метод простой итерации
def simple_iteration(A, b, x0, eps, max_iter):
    n = len(b)  # Количество уравнений

    if np.any(np.diag(A) == 0):
        raise ValueError("На диагонали есть нулевой элемент")

    x = np.array(x0, dtype=float)    # текущее приближение
    history = []                     # сюда будем записывать все приближения

    for k in range(1, max_iter + 1):
        x_new = np.zeros(n)          # новый вектор строим с нуля

        for i in range(n):
            s = 0
            for j in range(n):
                if j != i:
                    s += A[i, j] * x[j]
            x_new[i] = (b[i] - s) / A[i, i]

        error = np.linalg.norm(x_new - x)        # насколько изменилось решение
        history.append(x_new)
        x = x_new

        if error < eps:                          # приближения почти не меняются - стоп
            return x, k, history

    print("Точность не достигнута за max_iter итераций")
    return x, max_iter, history


def print_history(history, x0):
    """Печатает приближения по итерациям и погрешность каждой итерации."""
    previous = np.array(x0, dtype=float)
    for k, x_k in enumerate(history, start=1):
        error = np.linalg.norm(x_k - previous)
        print(f"k = {k:2d}  x = {x_k}  error = {error:.2e}")
        previous = x_k


x0 = np.zeros(4)                      # начальное приближение - нули
eps = 1e-6                            # требуемая точность

x_si, k_si, hist_si = simple_iteration(A, b, x0, eps, max_iter=100)
print("\nМетод простой итерации")
print_history(hist_si, x0)
print("Решение:", x_si)
print("Количество итераций:", k_si)
print("Невязка:", residual(A, b, x_si))
print("Отличие от numpy:", np.max(np.abs(x_si - x_lib)))


# Метод Зейделя
def seidel(A, b, x0, eps, max_iter):
    n = len(b)

    if np.any(np.diag(A) == 0):
        raise ValueError("На диагонали есть нулевой элемент")

    x = np.array(x0, dtype=float)
    history = []

    for k in range(1, max_iter + 1):
        x_old = x.copy()             # копия, чтобы потом посчитать error

        for i in range(n):
            s = 0
            for j in range(n):
                if j != i:
                    s += A[i, j] * x[j]   # x уже частично обновлён - это и есть Зейдель
            x[i] = (b[i] - s) / A[i, i]   # обновляем x сразу

        error = np.linalg.norm(x - x_old)
        history.append(x.copy())          # copy нужен: x меняется дальше, а история - нет

        if error < eps:
            return x, k, history

    print("Точность не достигнута за max_iter итераций")
    return x, max_iter, history


x_se, k_se, hist_se = seidel(A, b, x0, eps, max_iter=100)
print("\nМетод Зейделя")
print_history(hist_se, x0)
print("Решение:", x_se)
print("Количество итераций:", k_se)
print("Невязка:", residual(A, b, x_se))
print("Отличие от numpy:", np.max(np.abs(x_se - x_lib)))


# Влияние разных начальных приближений на метод простых итераций и Зейделя
print("\nРазные начальные приближения (eps = 1e-6)")
starts = {
    "нули":              np.zeros(4),
    "единицы":           np.ones(4),
    "близко к решению":  x_lib + 0.1,
    "далеко (100, -100)": np.array([100, -100, 100, -100]),
}
print(f"{'Начальное приближение':22s} {'Итераций (прост.)':>18s} {'Итераций (Зейдель)':>19s}")
for name, start in starts.items():
    _, k1, _ = simple_iteration(A, b, start, 1e-6, 1000)
    _, k2, _ = seidel(A, b, start, 1e-6, 1000)
    print(f"{name:22s} {k1:18d} {k2:19d}")


# Влияние разной точности на количество итераций и погрешность
print("\nРазная точность eps (начальное приближение - нули)")
print(f"{'eps':>8s} {'Итераций (прост.)':>18s} {'Погрешность':>13s} {'Итераций (Зейдель)':>19s} {'Погрешность':>13s}")
for e in [1e-2, 1e-4, 1e-6]:
    x1, k1, _ = simple_iteration(A, b, x0, e, 1000)
    x2, k2, _ = seidel(A, b, x0, e, 1000)
    err1 = np.max(np.abs(x1 - x_lib))
    err2 = np.max(np.abs(x2 - x_lib))
    print(f"{e:8.0e} {k1:18d} {err1:13.2e} {k2:19d} {err2:13.2e}")


# Округление коэффициентов
print("\nОкругление коэффициентов")
for digits in [2, 1, 0]:
    A_r = np.round(A, digits)     # округляем матрицу до digits знаков после запятой
    b_r = np.round(b, digits)     # и правую часть тоже

    x_r = np.linalg.solve(A_r, b_r)                      # точное решение округлённой системы
    x_i, k_i, _ = simple_iteration(A_r, b_r, x0, 1e-6, 1000)
    x_s, k_s, _ = seidel(A_r, b_r, x0, 1e-6, 1000)

    print(f"\nОкругление до {digits} знаков после запятой")
    print("  Решение (numpy):", x_r)
    print("  Отличие от решения исходной системы:", np.max(np.abs(x_r - x_lib)))
    print("  Итераций: простая итерация", k_i, ", Зейдель", k_s)


# Сводная таблица
print("\nИтоговая таблица")
print(f"{'Метод':30s} {'x1':>9s} {'x2':>9s} {'x3':>9s} {'x4':>9s} {'Невязка':>10s}")
results = [
    ("numpy.linalg.solve",          x_lib),
    ("Гаусс",                       x_gauss),
    ("Гаусс с выбором ведущего",    x_pivot),
    ("Простая итерация",            x_si),
    ("Зейдель",                     x_se),
]
for name, x in results:
    print(f"{name:30s} " + " ".join(f"{v:9.6f}" for v in x) + f" {residual(A, b, x):10.2e}")