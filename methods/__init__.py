def left_rectangles(f, a, b, n):
    """Метод левых прямоугольников."""
    h = (b - a) / n
    return h * sum(f(a + i*h) for i in range(n))


def right_rectangles(f, a, b, n):
    """Метод правых прямоугольников."""
    h = (b - a) / n
    return h * sum(f(a + i*h) for i in range(1, n+1))


def middle_rectangles(f, a, b, n):
    """Метод средних прямоугольников."""
    h = (b - a) / n
    return h * sum(f(a + (i+0.5)*h) for i in range(n))


def trapezoidal(f, a, b, n):
    """Метод трапеций."""
    h = (b - a) / n
    return h * (0.5*f(a) + sum(f(a + i*h) for i in range(1, n)) + 0.5*f(b))


def simpson(f, a, b, n):
    """Метод Симпсона. Требует чётного n."""
    if n % 2 != 0:
        n += 1
    h = (b - a) / n
    return h/3 * (
        f(a) + f(b)
        + 4*sum(f(a + i*h) for i in range(1, n, 2))
        + 2*sum(f(a + i*h) for i in range(2, n-1, 2))
    )

import numpy as np


def simpson_38(f, a, b, n):
    """Метод Симпсона 3/8 (правило 3/8). Требует, чтобы n делилось на 3."""
    if n % 3 != 0:
        n += 3 - (n % 3)  # увеличиваем до ближайшего кратного 3
    h = (b - a) / n
    return (3*h/8) * (
        f(a) + f(b)
        + 3*sum(f(a + i*h) for i in range(1, n) if i % 3 != 0)
        + 2*sum(f(a + i*h) for i in range(3, n, 3))
    )


def boole_rule(f, a, b, n):
    """Метод Буля (правило Ньютона–Котса 5-й степени). Требует, чтобы n делилось на 4."""
    if n % 4 != 0:
        n += 4 - (n % 4)
    h = (b - a) / n
    result = 0
    for i in range(0, n, 4):
        x0, x1, x2, x3, x4 = a + i*h, a + (i+1)*h, a + (i+2)*h, a + (i+3)*h, a + (i+4)*h
        result += (2*h/45) * (7*f(x0) + 32*f(x1) + 12*f(x2) + 32*f(x3) + 7*f(x4))
    return result


def monte_carlo(f, a, b, n):
    """Метод Монте-Карло для интегрирования."""
    x_rand = np.random.uniform(a, b, n)
    return (b - a) * np.mean(f(x_rand))
