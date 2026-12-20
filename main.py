
"""Валидатор технологических параметров нефтяной скважины (вариант А). N=34"""
Q_RANGE = (0.0, 1000.0)
W_RANGE = (0.0, 100.0)
P_RANGE = (0.0, 100.0)
H_RANGE = (800.0, 3000.0)  # изменено с 500-4000

def input_bounded(prompt: str, name: str, lo: float, hi: float) -> float:
    """Циклический ввод числа в диапазоне [lo; hi] с проверкой границ."""
    while True:
        raw = input(prompt).strip().replace(",", ".")
        if raw == "":
            print(f"[пропуск] Пустая строка. Поле '{name}' обязательно.")
            continue
        try:
            value = float(raw)
        except ValueError:
            print(f"[ошибка] '{raw}' – не число. Введите число.")
            continue
        if value < lo:
            print(f"[ошибка] {name} = {value:g} меньше минимума {lo:g}.")
            continue
        elif value > hi:
            print(f"[ошибка] {name} = {value:g} больше максимума {hi:g}.")
            continue
        else:
            return value

def classify_well(w_pct: float) -> str:
    """Классификация скважины по обводнённости (if-elif-else)."""
    if w_pct < 5:
        return "нефтяная (маловодная)"
    elif w_pct < 30:
        return "условно-безводная"
    elif w_pct < 80:
        return "обводнённая"
    else:
        return "водяная (эксплуатация нерациональна)"

def main() -> None:
    print("ВАЛИДАТОР ПАРАМЕТРОВ СКВАЖИНЫ (ВАРИАНТ А)")
    print("=" * 40)
    q = w = p = h = None

    while True:
        print("\nМЕНЮ")
        print("1 – ввод параметров")
        print("2 – классификация скважины")
        print("3 – сводка")
        print("5 – справка") 
        print("0 – выход")
        choice = input("Выбор: ").strip()

        match choice:
            case "1":
                q = input_bounded("Дебит жидкости Qж, м³/сут: ", "Qж", *Q_RANGE)
                w = input_bounded("Обводнённость W, %: ", "W", *W_RANGE)
                p = input_bounded("Пластовое давление Pпл, МПа: ", "Pпл", *P_RANGE)
                h = input_bounded("Глубина H, м: ", "H", *H_RANGE)
               
                if p > 80:
                    print("[ПРЕДУПРЕЖДЕНИЕ] Аномально высокое давление, проверьте данные!")
                print("[ok] Параметры приняты.")
            case "2":
                if w is None:
                    print("[предупреждение] Сначала введите параметры (пункт 1).")
                else:
                    print(f"Обводнённость {w}% -> {classify_well(w)}")
            case "3":
                if q is None:
                    print("[предупреждение] Сначала введите параметры (пункт 1).")
                else:
                    print(f"Qж={q:.2f} | W={w:.2f}% | Pпл={p:.2f} | H={h:.0f}")
            case "5":
                print("Справка: 1-ввод, 2-классификация, 3-сводка, 5-справка, 0-выход")
            case "0":
                print("Выход.")
                break
            case _:
                print("[ошибка] Неизвестный пункт меню.")

if __name__ == "__main__":
    main()
