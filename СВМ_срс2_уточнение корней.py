import numpy as np
from scipy import optimize

def f(x):
    return np.cos(x) - x
def df(x):
    return -np.sin(x) - 1
def phi(x):
    return np.cos(x)
def dphi(x):
    return -np.sin(x)

a_start, b_end = 0, 1
step = 0.1
x_vals = np.arange(a_start, b_end + step, step)

print('Табулирование функции')
print(f"{'x':<8} {'f(x)':<15}")
for x in x_vals:
    print(f"{x:<8.1f} {f(x):<15.8f}")

loc_a, loc_b = None, None
for i in range(len(x_vals) - 1):
    if f(x_vals[i]) * f(x_vals[i + 1]) < 0:
        loc_a, loc_b = x_vals[i], x_vals[i + 1]
        break
print(f"\nИнтервал локализации корня: [{loc_a}; {loc_b}]")


def bisection_method(a, b, eps):
    k = 0
    c = (a + b) / 2
    print(f'\nМетод бисекции (ε={eps})')
    print(f"{'k':<4} {'a':<10} {'b':<10} {'c':<12} {'f(c)':<12} {'Ошибка':<10}")

    while abs(b - a) / 2 >= eps:
        c = (a + b) / 2
        err = abs(b - a) / 2
        print(f"{k:<4} {a:<10.6f} {b:<10.6f} {c:<12.8f} {f(c):<12.8f} {err:<10.8f}")

        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
        k += 1

    print(f"{k:<4} {a:<10.6f} {b:<10.6f} {c:<12.8f} {f(c):<12.8f} {abs(b - a) / 2:<10.8f}")
    return c, k

def chord_method(a, b, eps):
    k = 0
    x_prev = a
    denom = f(b) - f(a)
    if abs(denom) < 1e-15:
        return a, k

    x_curr = a - f(a) * (b - a) / denom
    print(f'\nМетод хорд (ε={eps})')
    print(f"{'k':<4} {'a':<10} {'b':<10} {'x_k':<12} {'f(x_k)':<12} {'Ошибка':<10}")

    while abs(x_curr - x_prev) >= eps:
        err = abs(x_curr - x_prev)
        print(f"{k:<4} {a:<10.6f} {b:<10.6f} {x_curr:<12.8f} {f(x_curr):<12.8f} {err:<10.8f}")

        x_prev = x_curr
        if f(a) * f(x_curr) < 0:
            b = x_curr
        else:
            a = x_curr

        denom = f(b) - f(a)
        if abs(denom) < 1e-15:
            break
        x_curr = a - f(a) * (b - a) / denom
        k += 1

    print(f"{k:<4} {a:<10.6f} {b:<10.6f} {x_curr:<12.8f} {f(x_curr):<12.8f} {abs(x_curr - x_prev):<10.8f}")
    return x_curr, k

def newton_method(x_0, eps):
    k = 0
    x_curr = x_0
    print(f'\nМетод Ньютона (x_0={x_0}, ε={eps})')
    print(f"{'k':<4} {'x_k':<12} {'f(x_k)':<12} {'f\'(x_k)':<12} {'x_k+1':<12} {'Ошибка':<10}")

    while True:
        fx = f(x_curr)
        dfx = df(x_curr)

        if abs(dfx) < 1e-15:
            print("Ошибка, производная = 0")
            return None, k

        x_next = x_curr - fx / dfx
        err = abs(x_next - x_curr)
        print(f"{k:<4} {x_curr:<12.8f} {fx:<12.8f} {dfx:<12.8f} {x_next:<12.8f} {err:<10.8f}")

        if err < eps:
            break
        x_curr = x_next
        k += 1
    return x_next, k


def simple_iteration_method(x_0, eps):
    max_dphi = max(abs(dphi(loc_a)), abs(dphi(loc_b)))
    if max_dphi >= 1:
        print(f'Условие сходимости |φ\'|<1 не выполнено (max|φ\'|={max_dphi:.4f})')

    k = 0
    x_curr = x_0
    print(f'\nМетод простых итераций (x_0={x_0}, ε={eps})')
    print(f"{'k':<4} {'x_k':<12} {'φ(x_k)':<12} {'x_k+1':<12} {'Ошибка':<10} {'|f(x*)|':<10}")

    while True:
        phi_val = phi(x_curr)
        x_next = phi_val
        err = abs(x_next - x_curr)
        resid = abs(f(x_next))

        print(f"{k:<4} {x_curr:<12.8f} {phi_val:<12.8f} {x_next:<12.8f} {err:<10.8f} {resid:<10.8f}")

        if err < eps:
            break

        x_curr = x_next
        k += 1

    return x_next, k


epsilons = [0.001, 0.00001]
results = []

excel_results = {
    "Бисекция (0.001)": 0.7392578125,
    "Бисекция (1e-05)": 0.7390823364,
    "Хорды (0.001)": 0.7390781309,
    "Хорды (1e-05)": 0.7390851156,
    "Ньютон (0.001, x_0=0.5)": 0.7390851339,
    "Ньютон (0.001, x_0=1.0)": 0.7390851334,
    "Ньютон (1e-05, x_0=0.5)": 0.7390851332,
    "Ньютон (1e-05, x_0=1.0)": 0.7390851332,
    "Простая итерация (0.001, x_0=0.5)": 0.7387045394,
    "Простая итерация (0.001, x_0=1.0)": 0.7387603199,
    "Простая итерация (1e-05, x_0=0.5)": 0.7390818118
}

for eps in epsilons:
    root_bis, iter_bis = bisection_method(loc_a, loc_b, eps)
    results.append(["Бисекция", eps, "-", root_bis, iter_bis, abs(f(root_bis))])

    root_chord, iter_chord = chord_method(loc_a, loc_b, eps)
    results.append(["Хорды", eps, "-", root_chord, iter_chord, abs(f(root_chord))])

    for x_0_n in [0.5, 1.0]:
        root_newt, iter_newt = newton_method(x_0_n, eps)
        results.append(["Ньютон", eps, x_0_n, root_newt, iter_newt, abs(f(root_newt))])

        lib_root = optimize.newton(f, x_0_n, fprime=df, tol=eps)
        print(f"SciPy Ньютон: {lib_root:.10f} (совпадение: {np.isclose(root_newt, lib_root, atol=eps)})")

    root_si, iter_si = simple_iteration_method(0.5, eps)
    results.append(["Простая итерация", eps, 0.5, root_si, iter_si, abs(f(root_si))])

    lib_bisect = optimize.bisect(f, loc_a, loc_b, xtol=eps)
    print(f"SciPy Бисекция: {lib_bisect:.10f}")


print('Итог')

header = f"{'Метод':<20} {'ε':<10} {'x_0/инт':<10} {'Корень x*':<14} {'Итер.':<6} {'|f(x*)|':<12} {'Excel':<14} {'SciPy':<14}"
print(header)

idx = 0
for eps in epsilons:
    r = results[idx];
    idx += 1
    excel_key = f"Бисекция ({eps})"
    sci_res = optimize.bisect(f, loc_a, loc_b, xtol=eps)
    print(
        f"{r[0]:<20} {str(r[1]):<10} {str(r[2]):<10} {r[3]:<14.10f} {r[4]:<6} {r[5]:<12.2e} {excel_results.get(excel_key, 'N/A'):<14} {sci_res:<14.10f}")

    r = results[idx];
    idx += 1
    excel_key = f"Хорды ({eps})"
    sci_res = optimize.root_scalar(f, bracket=[loc_a, loc_b], method='brentq', xtol=eps).root
    print(
        f"{r[0]:<20} {str(r[1]):<10} {str(r[2]):<10} {r[3]:<14.10f} {r[4]:<6} {r[5]:<12.2e} {excel_results.get(excel_key, 'N/A'):<14} {sci_res:<14.10f}")

    for _ in range(2):
        r = results[idx];
        idx += 1
        excel_key = f"Ньютон ({eps}, x_0={r[2]})"
        sci_res = optimize.newton(f, r[2], fprime=df, tol=eps)
        print(
            f"{r[0]:<20} {str(r[1]):<10} {str(r[2]):<10} {r[3]:<14.10f} {r[4]:<6} {r[5]:<12.2e} {excel_results.get(excel_key, 'N/A'):<14} {sci_res:<14.10f}")


    r = results[idx];
    idx += 1
    excel_key = f"Простая итерация ({eps}, x_0={r[2]})"
    try:
        sci_res = optimize.fixed_point(phi, r[2], xtol=eps)
    except:
        sci_res = "N/A"
    print(
        f"{r[0]:<20} {str(r[1]):<10} {str(r[2]):<10} {r[3]:<14.10f} {r[4]:<6} {r[5]:<12.2e} {excel_results.get(excel_key, 'N/A'):<14} {str(sci_res):<14}")