import numpy as np

from utils import plot_method_demo, test_methods, print_results, plot_errors
from methods import (left_rectangles,
                     right_rectangles,
                     middle_rectangles,
                     trapezoidal,
                     simpson,
                     simpson_38,
                     boole_rule,
                     monte_carlo)


def run():
    # Функция для интегрирования
    f = np.sin
    a, b = 0, np.pi
    true_value = 2.0  # точное значение ∫ sin(x) dx от 0 до pi

    # Методы
    methods = {
        "Левые прямоугольники": left_rectangles,
        "Правые прямоугольники": right_rectangles,
        "Средние прямоугольники": middle_rectangles,
        "Трапеции": trapezoidal,
        "Симпсон": simpson,
        # "Симпсон 3/8": simpson_38,
        "Метод Буля": boole_rule,
        "Монте-Карло": monte_carlo
    }

    n_values = [4, 8, 16, 32]  # разные разбиения для демонстрации

    for name, method in methods.items():
        plot_method_demo(f, a, b, name, n_values)

    results = test_methods(f, a, b, true_value, n_values, methods)
    print_results(true_value, n_values, results)
    plot_errors(n_values, results)


if __name__ == "__main__":
    run()
