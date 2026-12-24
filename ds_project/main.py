"""Простой расчёт среднего значения без сторонних библиотек."""

from statistics import mean


def main() -> None:
    values = [10, 12, 15, 18, 20]
    print(f"Количество значений: {len(values)}")
    print(f"Среднее значение: {mean(values):.1f}")


if __name__ == "__main__":
    main()
