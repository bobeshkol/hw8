import math

def gen_a(x):
    k = 0
    xk = 1
    while True:
        yield xk
        k += 1
        xk = xk * x / (k + 1)

def calc_a(x, k):
    g = gen_a(x)
    for _ in range(k + 1):
        val = next(g)
    return val

def gen_b():
    i = 1
    p = 1
    while True:
        p *= (2 + 1/i)
        yield p
        i += 1

def calc_b(n):
    g = gen_b()
    for _ in range(n):
        val = next(g)
    return val

def gen_c(a):
    D0 = 1
    D1 = a
    yield D1
    while True:
        D2 = a * D1 - D0
        yield D2
        D0, D1 = D1, D2

def calc_c(a, n):
    if n == 1:
        return a
    if n == 2:
        return a*a - 1
    g = gen_c(a)
    for _ in range(n):
        val = next(g)
    return val

def gen_d():
    a1, a2 = 1, 1
    yield a1
    yield a2
    k = 3
    while True:
        ak = a2 + a1 / (2 ** k)
        yield ak
        a1, a2 = a2, ak
        k += 1

def calc_d(n):
    g = gen_d()
    S = 0
    for k in range(1, n + 1):
        ak = next(g)
        S += ak * math.factorial(k) / k
    return S

def gen_e(x):
    k = 1
    term = x
    yield term
    while True:
        term = -term * x * k / (k + 1)
        yield term
        k += 1

def calc_e(x, eps):
    g = gen_e(x)
    S = 0
    while True:
        term = next(g)
        if abs(term) < eps:
            break
        S += term
    return S

if __name__ == "__main__":
    print("a) x_k:")
    x = float(input("Введіть x: "))
    k = int(input("Введіть k: "))
    print("Результат:", calc_a(x, k))
    
    print("\nb) P_n:")
    n = int(input("Введіть n: "))
    print("Результат:", calc_b(n))

    print("\nc) Determinant:")
    a = float(input("Введіть a: "))
    n = int(input("Введіть n: "))
    print("Результат:", calc_c(a, n))

    print("\nd) Сума:")
    n = int(input("Введіть n: "))
    print("Результат:", calc_d(n))

    print("\ne) ln(1+x):")
    x = float(input("Введіть x (|x|<1): "))
    eps = float(input("Введіть точність eps: "))
    approx = calc_e(x, eps)
    exact = math.log(1 + x)

    print("Ряд:", approx)
    print("math.log:", exact)
    print("Похибка:", abs(approx - exact))