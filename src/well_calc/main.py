"""Инженерный калькулятор технологического режима (вариант Б)."""
from well_calc import config

def input_number(prompt: str, lo: float, hi: float) -> float:
    while True:
        raw = input(prompt).strip().replace(",", ".")
        if not raw:
            print("Пустая строка — введите число.")
            continue
        try:
            value = float(raw)
        except ValueError:
            print(f"'{raw}' не число. Повторите.")
            continue
        if lo <= value <= hi:
            return value
        print(f"Значение должно быть в диапазоне [{lo}; {hi}].")

def calc_q_oil(q_liq: float, w_cut: float) -> float:
    return q_liq * (1 - w_cut)

def calc_q_water(q_liq: float, w_cut: float) -> float:
    return q_liq * w_cut

def calc_rho_mix(w_cut: float) -> float:
    return config.OIL_DENSITY * (1 - w_cut) + config.WATER_DENSITY * w_cut

def calc_p_hydro(rho_mix: float, depth: float) -> float:
    return rho_mix * config.G * depth / config.PA_TO_MPA

def calc_drawdown(p_res: float, p_bhp: float) -> float:
    return p_res - p_bhp

def main() -> None:
    print("ИНЖЕНЕРНЫЙ КАЛЬКУЛЯТОР ТЕХНОЛОГИЧЕСКОГО РЕЖИМА")
    print("=" * 52)
    q_liq = input_number("Дебит жидкости Qж, м³/сут: ", 0.0, 1000.0)
    w_pct = input_number("Обводнённость, %: ", 0.0, 100.0) # Упр 1
    depth = input_number("Глубина скважины H, м: ", 0.0, 5000.0)
    p_res = input_number("Пластовое давление Pпл, МПа: ", 0.0, 100.0)
    p_bhp = input_number("Забойное давление Pзаб, МПа: ", 0.0, 100.0)

    w_cut = w_pct / 100.0
    q_oil = calc_q_oil(q_liq, w_cut)
    q_water = calc_q_water(q_liq, w_cut)
    rho_mix = calc_rho_mix(w_cut)
    p_hydro = calc_p_hydro(rho_mix, depth)
    drawdown = calc_drawdown(p_res, p_bhp)
    m_oil = q_oil * config.OIL_DENSITY / 1000 # Упр 6

    print("\nСВОДКА РАСЧЁТА")
    print("-" * 52)
    print(f"{'Показатель':<28}{'Значение':>14}")
    print("-" * 52)
    
    # Упр 7: Вырожденный случай для нефти
    if w_cut == 1.0:
        print(f"{'Дебит нефти':<28}{0.0:>12.2f} м³/сут (нефти нет)")
    else:
        print(f"{'Дебит нефти':<28}{q_oil:>12.2f} м³/сут")
        
    print(f"{'Масса нефти (Упр 6)':<28}{m_oil:>12.2f} т/сут")
    print(f"{'Дебит воды':<28}{q_water:>12.2f} м³/сут")
    print(f"{'Плотность смеси':<28}{rho_mix:>12.1f} кг/м³")
    print(f"{'Забойное (гидрост.) давление':<28}{p_hydro:>12.2f} МПа")
    print(f"{'Депрессия на пласт':<28}{drawdown:>12.2f} МПа")

    if drawdown < 0:
        print("(!) Забойное давление выше пластового — вероятно фонтанирование.")
    elif drawdown == 0: # Упр 7: Вырожденный случай для J
        print(f"{'Коэфф. продуктивности J':<28}депрессия нулевая, J не определён")
    else:
        productivity = q_liq / drawdown
        print(f"{'Коэфф. продуктивности J':<28}{productivity:>12.3f} м³/(сут·МПа)")

    # Упр 5: Текстовая диаграмма
    print("\nСтруктура жидкости:")
    oil_hashes = int((1 - w_cut) * 20)
    water_hashes = 20 - oil_hashes
    print(f"Нефть: {'#' * oil_hashes:<20} {100 - w_pct:.1f} %")
    print(f"Вода:  {'#' * water_hashes:<20} {w_pct:.1f} %")

if __name__ == "__main__":
    main()
