
"""Инженерный валидатор (вариант Б)."""
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from well_valid import config, validators

def main() -> None:
    print("ВАЛИДАТОР ТЕХНОЛОГИЧЕСКОГО РЕЖИМА (ВАРИАНТ Б)")
    print("=" * 45)
    q = w = p_res = p_bhp = h = None

    while True:
        print("\nМЕНЮ")
        print("1 — ввод параметров")
        print("2 — классификация по обводнённости")
        print("3 — режим по давлениям")
        print("4 — сводка")
        print("5 — справка")
        print("0 — выход")
        choice = input("Выбор: ").strip()

        match choice:
            case "1":
                q = validators.input_bounded("Дебит жидкости Qк, м³/сут: ", "Qк", *config.Q_RANGE)
                w = validators.input_bounded("Обводнённость W, %: ", "W", *config.W_RANGE)
                p_res = validators.input_bounded("Пластовое давление Pпл, МПа: ", "Pпл", *config.P_RES_RANGE)
                p_bhp = validators.input_bounded("Забойное давление Pзаб, МПа: ", "Pзаб", *config.P_BHP_RANGE)
                h = validators.input_bounded("Глубина H, м: ", "H", *config.H_RANGE)

                # Упражнение 6 (Вариант Б)
                if p_bhp < p_res + 2.0:
                    print("[ПРЕДУПРЕЖДЕНИЕ] Pзаб < Pпл + 2.0: депрессия аномально мала!")
                print("[ok] Параметры приняты.")

            case "2":
                if w is None: print("[предупреждение] Введите параметры.")
                else: print(f"W = {w:.1f}% -> {validators.classify_well(w)}")

            case "3":
                if p_res is None or p_bhp is None: print("[предупреждение] Введите параметры.")
                else:
                    status, dp = validators.check_mode(p_res, p_bhp)
                    print(f"Депрессия ΔP = {dp:.2f} МПа; режим: {status}")
                    validators.print_action(status, dp, q if q is not None else 0.0)

            case "4":
                if None in (q, w, p_res, p_bhp, h): print("[предупреждение] Введите параметры.")
                else: print(f"Qк={q:.1f} | W={w:.1f}% | Pпл={p_res:.2f} | Pзаб={p_bhp:.2f} | H={h:.0f}")

            case "5":
                print("Справка: 1-ввод, 2-классификация, 3-режим, 4-сводка, 5-справка, 0-выход")

            case "0":
                print("Выход.")
                break
            case _:
                print("[ошибка] Неизвестный пункт меню.")

if __name__ == "__main__":
    main()
