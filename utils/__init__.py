import numpy as np
import matplotlib.pyplot as plt


def plot_method_demo(f, a, b, method_name, n_values):
    """
    Строит холст из 4 подграфиков для одного метода
    при разных n (число разбиений).
    """
    x = np.linspace(a, b, 400)
    y = f(x)

    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    axes = axes.ravel()

    for i, n in enumerate(n_values):
        ax = axes[i]
        ax.plot(x, y, 'b', label="f(x)")
        ax.set_title(f"{method_name}, n={n}")
        ax.fill_between(x, 0, y, color="lightgray", alpha=0.5)

        h = (b - a) / n

        if method_name == "Левые прямоугольники":
            for j in range(n):
                x0 = a + j * h
                y0 = f(x0)
                ax.bar(x0, y0, width=h, align="edge", alpha=0.3, color="red", edgecolor="k")

        elif method_name == "Правые прямоугольники":
            for j in range(n):
                x0 = a + j * h  # левый край всё ещё j*h
                y0 = f(a + (j + 1) * h)  # высота берём в правой точке
                ax.bar(x0, y0, width=h, align="edge", alpha=0.3, color="red", edgecolor="k")

        elif method_name == "Средние прямоугольники":
            for j in range(n):
                x0 = a + j * h
                y0 = f(a + (j + 0.5) * h)
                ax.bar(x0, y0, width=h, align="edge", alpha=0.3, color="red", edgecolor="k")

        elif method_name == "Трапеции":
            for j in range(n):
                x0, x1 = a + j*h, a + (j+1)*h
                ax.plot([x0, x1], [f(x0), f(x1)], "r-")

        elif method_name == "Симпсон":
            # Для наглядности показываем куски парабол
            for j in range(0, n, 2):
                x0, x1, x2 = a + j*h, a + (j+1)*h, a + (j+2)*h
                px = np.linspace(x0, x2, 50)
                # интерполяция параболой через три точки
                coeffs = np.polyfit([x0, x1, x2], [f(x0), f(x1), f(x2)], 2)
                py = np.polyval(coeffs, px)
                ax.plot(px, py, "r--")

        elif method_name == "Симпсон 3/8":
            # показываем кусочные кубики (интерполяция 3-й степени)
            for j in range(0, n, 3):
                x_nodes = [a + (j+k)*h for k in range(4)]
                y_nodes = [f(xx) for xx in x_nodes]
                px = np.linspace(x_nodes[0], x_nodes[-1], 100)
                coeffs = np.polyfit(x_nodes, y_nodes, 3)
                py = np.polyval(coeffs, px)
                ax.plot(px, py, "r--")

        elif method_name == "Метод Буля":
            # показываем кусочные 4-й степени полиномы
            for j in range(0, n, 4):
                x_nodes = [a + (j+k)*h for k in range(5)]
                y_nodes = [f(xx) for xx in x_nodes]
                px = np.linspace(x_nodes[0], x_nodes[-1], 100)
                coeffs = np.polyfit(x_nodes, y_nodes, 4)
                py = np.polyval(coeffs, px)
                ax.plot(px, py, "r--")

        elif method_name == "Монте-Карло":
            x_plot = np.linspace(a, b, 200)
            ymax = f(x_plot).max()
            x_rand = np.random.uniform(a, b, n)
            y_rand = np.random.uniform(0, ymax, n)
            under_curve = y_rand <= f(x_rand)
            ax.scatter(x_rand[under_curve], y_rand[under_curve], color="green", s=20, alpha=0.6)
            ax.scatter(x_rand[~under_curve], y_rand[~under_curve], color="red", s=20, alpha=0.6)

        ax.grid()
        ax.legend()

    fig.suptitle(f"Геометрическая интерпретация: {method_name}", fontsize=14)
    plt.tight_layout()
    plt.show()


def test_methods(f, a, b, true_value, n_values, methods):
    """
    Тестирует заданные методы интегрирования.

    Возвращает словарь с результатами:
    {название метода: [(приближённое значение, ошибка), ...], ...}
    """
    results = {}
    for name, method in methods.items():
        results[name] = []
        for n in n_values:
            approx = method(f, a, b, n)
            error = abs(true_value - approx)
            results[name].append((approx, error))
    return results


def print_results(true_value, n_values, results):
    """Печатает таблицу результатов."""
    print("Численное интегрирование f(x) = sin(x) на [0, pi]")
    print(f"Точное значение: {true_value:.6f}\n")
    for name, values in results.items():
        print(f"{name}:")
        for (n, (approx, error)) in zip(n_values, values):
            print(f"  n={n:4d}  I≈{approx:.6f}, ошибка={error:.2e}")
        print()


def plot_errors(n_values, results):
    """Строит график ошибок в логарифмических координатах."""
    plt.figure(figsize=(8, 6))
    for name, values in results.items():
        errors = [err for _, err in values]
        plt.loglog(n_values, errors, marker="o", label=name)

    plt.xlabel("Число разбиений n")
    plt.ylabel("Ошибка")
    plt.title("Сравнение погрешностей методов интегрирования")
    plt.grid(True, which="both", ls="--")
    plt.legend()
    plt.show()