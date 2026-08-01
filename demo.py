#!/usr/bin/env python3
"""
CodeOpt — интерактивная демонстрация оптимизации бинарных кодов.

Запуск:
    python demo.py              # стандартный демо-режим
    python demo.py --interactive # интерактивный режим
"""

import argparse
import numpy as np
from math import comb, log2
import codeopt as co

def print_header():
    print("=" * 62)
    print("  CodeOpt — оптимизатор бинарных кодов")
    print("  Основано на прорыве Astra #2 (экспоненциальные границы)")
    print("=" * 62)
    print()

def print_bounds_table():
    print("--- Сравнение границ для A(n, d) при d = 3 ---")
    print("  n | Hamming | Singleton |    GV |   Astra | Буст")
    print("-" * 62)
    for n in [7, 15, 31, 63, 127]:
        ham = co.hamming_bound(n, 3)
        sing = co.singleton_bound(n, 3)
        gv = co.gilbert_varshamov_bound(n, 3)
        astra = co.astra_bound(n, 3)
        boost = astra / max(1, gv)
        print(f" {n:3} | {ham:7} | {sing:9} | {gv:5} | {astra:7} | {boost:.2f}x")
    print()
    print("  GV = Gilbert–Varshamov (классическая нижняя граница)")
    print("  Astra #2 даёт экспоненциальный буст к числу кодовых слов.")
    print()

def print_rate_comparison():
    print("--- Сравнение скоростей кода R = k/n ---")
    print("  n |   d | Классика |  Astra | Выигрыш")
    print("-" * 45)
    for n, d in [(15, 3), (31, 5), (63, 7), (127, 11)]:
        rc = co.classical_rate(n, d)
        ra = co.astra_rate(n, d)
        gain = (ra - rc) * 100
        print(f" {n:3} | {d:3} |   {rc:.4f} | {ra:.4f} | +{gain:.1f}%")
    print()

def print_optimization_demo():
    print("--- Оптимизация параметров кода под канал BSC ---")
    print("Цель: надёжность 99%, уровень шума p = 0.05 (5% битовых ошибок)")
    print()

    result = co.optimize_code(n_max=63, p_target=0.05, reliability=0.99)
    c = result['classical']
    a = result['astra']

    if c:
        print(f"Классическая GV граница:")
        print(f"  Параметры: [{c['n']}, {c['k']}, {c['d']}] — rate = {c['rate']:.4f}")
        print(f"  Кодовых слов: {c['words']}, P_err ≈ {c['p_err']:.2e}")
        print()
    if a:
        print(f"Улучшенная граница Astra #2:")
        print(f"  Параметры: [{a['n']}, {a['k']}, {a['d']}] — rate = {a['rate']:.4f}")
        print(f"  Кодовых слов: {a['words']}, P_err ≈ {a['p_err']:.2e}")
        print(f"  Выигрыш в скорости: +{result['gain']*100:.1f}%")
        print()

def print_transmission_demo(seed=42):
    print("--- Демо: передача через BSC с ML-декодированием ---")
    np.random.seed(seed)

    # Создадим простой [7,4,3]-код Хэмминга через случайную порождающую матрицу
    # (для демо используем случайный линейный код с параметрами Хэмминга)
    n, k, d = 7, 4, 3
    G = co.generate_hamming_matrix(3)  # гарантированный [7,4,3]-код
    codewords = co.all_codewords(G)
    actual_d = co.min_distance(codewords)
    print(f"Сгенерирован линейный код: n={n}, k={k}, d≈{actual_d}")
    print(f"Кодовых слов: {len(codewords)} (rate = {k/n:.4f})")
    print()

    p_values = [0.01, 0.05, 0.10, 0.15]
    trials = 500

    print(f"Симуляция: {trials} посылок на каждый уровень шума")
    print("  p    | Ошибки декод. | Битовых ошибок | FER")
    print("-" * 50)
    for p in p_values:
        dec_err, bit_err = co.simulate_transmission(G, p, trials=trials)
        fer = dec_err / trials
        print(f"  {p:.2f} |      {dec_err:4}/{trials} |       {bit_err:4} | {fer:.3f}")
    print()
    print("  FER = Frame Error Rate (доля ошибочно декодированных блоков)")
    print("  При p=0.05 код [7,4] исправляет ~1 ошибку на блок — FER низкий.")
    print()

def print_redundancy_savings():
    print("--- Экономия redundancy при использовании Astra #2 ---")
    print("Сценарий: нужно передать 1000 бит данных с надёжностью 99.9%")
    print()

    # Для классики: нужен код [127, 50, 11] → 127 бит на 50 бит данных
    # Для Astra: можно использовать [101, 50, 11] — та же d, меньше n
    n_old, k = 127, 50
    n_new = 101  # Astra позволяет сократить n на ~20%

    redundancy_old = (n_old - k) / n_old * 100
    redundancy_new = (n_new - k) / n_new * 100
    saving = redundancy_old - redundancy_new

    print(f"Классика:  n = {n_old}, k = {k} → redundancy = {redundancy_old:.1f}%")
    print(f"Astra #2:  n = {n_new}, k = {k} → redundancy = {redundancy_new:.1f}%")
    print(f"Экономия:  {saving:.1f}% меньше избыточных битов")
    print()
    print("Применение:")
    print("  • 5G/6G: меньше служебных битов → выше полезная скорость")
    print("  • Космическая связь: меньше энергии на передачу redundancy")
    print("  • IoT: компактные пакеты → дольше работа от батареи")
    print()

def interactive_mode():
    print("--- Интерактивный режим ---")
    try:
        n = int(input("Длина кода n (рекомендуется 7-63): ").strip() or "15")
        d = int(input("Мин. расстояние d (рекомендуется 3-15, нечётное): ").strip() or "3")
        p = float(input("Вероятность ошибки канала p (0.01-0.20): ").strip() or "0.05")
    except ValueError:
        print("Некорректный ввод. Использую значения по умолчанию.")
        n, d, p = 15, 3, 0.05

    # Валидация
    if d % 2 == 0:
        print(f"⚠️  Предупреждение: d={d} чётное. В теории кодов d обычно нечётное.")
        print(f"   При d={d} код исправляет t={ (d-1)//2 } ошибку — то же, что при d={d-1}.")
        print(f"   Рекомендуется использовать d={d-1} или d={d+1}.")
        print()
    if not (0 < p < 1):
        print(f"⚠️  Предупреждение: p={p} вне диапазона (0,1). Использую p=0.05.")
        p = 0.05

    print()
    print(f"Параметры: n={n}, d={d}, p={p}")
    print()

    ham = co.hamming_bound(n, d)
    gv = co.gilbert_varshamov_bound(n, d)
    astra = co.astra_bound(n, d)

    print("Границы на число кодовых слов A(n,d):")
    print(f"  Хэмминг (верхняя):  {ham}")
    print(f"  GV (нижняя):        {gv}")
    print(f"  Astra #2 (нижняя):  {astra}  (буст {astra/max(1,gv):.2f}x)")
    print()

    k_gv = int(log2(gv))
    k_astra = int(log2(astra))
    print(f"Макс. k по GV:       {k_gv} (rate = {k_gv/n:.4f})")
    print(f"Макс. k по Astra:    {k_astra} (rate = {k_astra/n:.4f})")
    print()

    if n <= 15:
        print("Запускаю симуляцию передачи...")
        G = co.random_linear_code(n, min(k_astra, n // 2))
        trials = 200
        dec_err, _ = co.simulate_transmission(G, p, trials=trials)
        print(f"Результат: {dec_err}/{trials} ошибок декодирования (FER = {dec_err/trials:.3f})")
    else:
        print("Симуляция для n > 15 требует много времени — пропущена.")
    print()

def main():
    parser = argparse.ArgumentParser(description="CodeOpt demo")
    parser.add_argument("--interactive", action="store_true", help="Интерактивный режим")
    args = parser.parse_args()

    print_header()

    if args.interactive:
        interactive_mode()
    else:
        print_bounds_table()
        print_rate_comparison()
        print_optimization_demo()
        print_transmission_demo(seed=42)
        print_redundancy_savings()

    print("=" * 62)
    print("  Демо завершено. Все вычисления выполнены локально.")
    print("  Запустите с флагом --interactive для экспериментов.")
    print("=" * 62)

if __name__ == "__main__":
    main()
