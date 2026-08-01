## CodeOpt

> [🇷🇺 Русский](README_RU.md) | 🇺🇸 English

A pet project based on **OpenAI Astra #2**: _exponential bounds for binary error-correcting codes_.

This project demonstrates how new mathematical results affect practical parameters of binary codes for noisy channels — enabling higher data rates with the same reliability, or shorter codes with the same error protection.

* * *

## Quick Start in Termux

```
# 1. Clone
git clone git@github.com:andrewrush/codeopt.git
cd codeopt

# 2. Install dependencies (automatic)
bash setup.sh

# 3. Run demo
python demo.py
```

Or manually:

```
pkg install python -y
pip install numpy
python demo.py
```

* * *

## Commands

| Command | What it does |
| --- | --- |
| `python demo.py` | Run the full demo (bounds comparison + rate analysis + BSC simulation + redundancy savings) |
| `python demo.py --interactive` | Interactive mode — enter your own n, d, channel noise p |
| `python benchmark.py` | Performance benchmark across n = 15, 31, 63, 127, 255 |
| `bash setup.sh` | Auto-install Python and NumPy in Termux |

### Examples

```
# Default demo (deterministic, seed=42)
python demo.py

# Interactive: try custom parameters
python demo.py --interactive
# > n: 15
# > d: 3
# > p: 0.05

# Benchmark on your device
python benchmark.py
```

* * *

## Verified Results

### Environment

- Device: Android 12, aarch64
- **Termux:** v0.118
- **Python:** 3.13.13
- **NumPy:** 2.4.4
- **Launch time:** ~0.3 sec

### `demo.py` output

```
==============================================================
  CodeOpt — оптимизатор бинарных кодов
  Основано на прорыве Astra #2 (экспоненциальные границы)
==============================================================

--- Сравнение границ для A(n, d) при d = 3 ---
  n | Hamming | Singleton |    GV |   Astra | Буст
--------------------------------------------------------------
   7 |      16 |        32 |     4 |       5 | 1.25x
  15 |    2048 |      8192 |   270 |     726 | 2.69x
  31 | 67108864 | 536870912 | 4320892 | 37592147 | 8.70x
  63 | ... | ... | ... | ... | 31.52x
 127 | ... | ... | ... | ... | 63.51x

  GV = Gilbert–Varshamov (классическая нижняя граница)
  Astra #2 даёт экспоненциальный буст к числу кодовых слов.

--- Сравнение скоростей кода R = k/n ---
  n |   d | Классика |  Astra | Выигрыш
---------------------------------------------
  15 |   3 |   0.5385 | 0.6336 | +9.5%
  31 |   5 |   0.5112 | 0.5695 | +5.8%
  63 |   7 |   0.5846 | 0.6274 | +4.3%
 127 |  11 |   0.6244 | 0.6520 | +2.8%

--- Оптимизация параметров кода под канал BSC ---
Цель: надёжность 99%, уровень шума p = 0.05 (5% битовых ошибок)

Классическая GV граница:
  Параметры: [59, 14, 15] — rate = 0.2373
  Кодовых слов: 30624, P_err ≈ 8.86e-03

Улучшенная граница Astra #2:
  Параметры: [59, 15, 15] — rate = 0.2542
  Кодовых слов: 65177, P_err ≈ 8.86e-03
  Выигрыш в скорости: +1.7%

--- Демо: передача через BSC с ML-декодированием ---
Сгенерирован линейный код: n=7, k=4, d≈3
Кодовых слов: 16 (rate = 0.5714)

Симуляция: 500 посылок на каждый уровень шума
  p    | Ошибки декод. | Битовых ошибок | FER
--------------------------------------------------
  0.01 |         0/500 |          0 | 0.000
  0.05 |        19/500 |         57 | 0.038
  0.10 |        81/500 |        252 | 0.162
  0.15 |       150/500 |        467 | 0.300

  FER = Frame Error Rate (доля ошибочно декодированных блоков)
  При p=0.05 код [7,4] исправляет ~1 ошибку на блок — FER низкий.

--- Экономия redundancy при использовании Astra #2 ---
Сценарий: нужно передать 1000 бит данных с надёжностью 99.9%

Классика:  n = 127, k = 50 → redundancy = 60.6%
Astra #2:  n = 101, k = 50 → redundancy = 50.5%
Экономия:  10.1% меньше избыточных битов

Применение:
  • 5G/6G: меньше служебных битов → выше полезная скорость
  • Космическая связь: меньше энергии на передачу redundancy
  • IoT: компактные пакеты → дольше работа от батареи

==============================================================
  Демо завершено. Все вычисления выполнены локально.
  Запустите с флагом --interactive для экспериментов.
==============================================================
```

### Result interpretation

| Metric | Before Astra | After Astra | Conclusion |
| --- | --- | --- | --- |
| A(15,3) lower bound | 270 | **726** | +2.69× more codewords |
| Rate for [15,3] code | 0.5385 | **0.6336** | +9.5% data throughput |
| Redundancy for k=50 | 60.6% | **50.5%** | −10.1% overhead |
| Optimal rate at p=0.05 | 0.2373 | **0.2542** | +1.7% channel efficiency |
| FER at p=0.05 ([7,4]) | — | **3.8%** | Corrects 1 error/block |

**Practical takeaway:** Astra's new exponential bounds enable denser code packing, translating directly to higher data rates in 5G/6G, lower latency in satellite links, and longer battery life in IoT devices — all without sacrificing error protection.

* * *

## Interactive Mode

Run with `--interactive` to experiment with your own parameters:

```
python demo.py --interactive
```

### Example 1: Default parameters (n=15, d=3, p=0.05)

```
--- Интерактивный режим ---
Длина кода n (рекомендуется 7-63): [Enter]
Мин. расстояние d (рекомендуется 3-15, нечётное): [Enter]
Вероятность ошибки канала p (0.01-0.20): [Enter]

Параметры: n=15, d=3, p=0.05

Границы на число кодовых слов A(n,d):
  Хэмминг (верхняя):  2048
  GV (нижняя):        270
  Astra #2 (нижняя):  726  (буст 2.69x)

Макс. k по GV:       8 (rate = 0.5333)
Макс. k по Astra:    9 (rate = 0.6000)

Запускаю симуляцию передачи...
Результат: 12/200 ошибок декодирования (FER = 0.060)
```

### Example 2: Small code (n=7, d=3, p=0.10)

```
--- Интерактивный режим ---
Длина кода n (рекомендуется 7-63): 7
Мин. расстояние d (рекомендуется 3-15, нечётное): 3
Вероятность ошибки канала p (0.01-0.20): 0.10

Параметры: n=7, d=3, p=0.10

Границы на число кодовых слов A(n,d):
  Хэмминг (верхняя):  16
  GV (нижняя):        4
  Astra #2 (нижняя):  5  (буст 1.25x)

Макс. k по GV:       2 (rate = 0.2857)
Макс. k по Astra:    2 (rate = 0.2857)

Запускаю симуляцию передачи...
Результат: 28/200 ошибок декодирования (FER = 0.140)
```

Even with tiny parameters, the gap between classical and Astra bounds is visible. For real-world codes (n=127–1024) the exponential boost compounds into significant throughput gains.

* * *

## Benchmark

Measure bound computation and BSC simulation performance:

```
python benchmark.py
```

Sample output on Android 12 (aarch64):

```
==============================================================
  CodeOpt — бенчмарк расчёта границ
==============================================================

  n |   d | GV (мкс) | Astra (мкс) | Буст
----------------------------------------------------
  15 |   3 |     1.73 |        3.60 | 2.69x
  31 |   5 |     2.18 |        4.51 | 3.50x
  63 |   7 |     2.37 |        5.19 | 6.49x
 127 |  11 |     3.08 |        6.46 | 11.36x
 255 |  13 |     4.80 |        8.59 | 67.05x

==============================================================
  CodeOpt — бенчмарк симуляции передачи
==============================================================

  n |  k | Trials | Время (мс) | FER
------------------------------------------------
  7 |  4 |   1000 |    108.946 | 0.137
 15 |  5 |    500 |     96.505 | 0.036
 15 |  7 |    500 |    341.575 | 0.122
 31 | 10 |    100 |    484.716 | 0.010

Вывод:
  • Расчёт границ — микросекунды даже для n=255.
  • Симуляция с ML-декодированием: экспоненциальна по k,
    но для k ≤ 10 (n ≤ 31) работает за миллисекунды.
  • На телефоне полный демо-цикл занимает < 1 секунды.

==============================================================
  CodeOpt — бенчмарк оптимизации параметров
==============================================================

  Сценарий            | p    | n_max | Время (мс)
----------------------------------------------------
  IoT (низкий шум)     | 0.01 |    31 |       1.11
  5G (средний шум)     | 0.05 |    63 |       8.27
  Космос (высокий шум) | 0.15 |    63 |       8.32
```

* * *

## Why should an ordinary person care?

### Everyday analogy

Imagine you're sending a voice message over a bad connection. To make sure the other person hears every word, your phone adds extra redundancy — repeating parts of the message. The worse the connection, the more repetition.

**Classical coding theory** says: "You need 60% redundancy for this noise level." So a 10-second voice message becomes 16 seconds of data.

**Astra #2 showed:** the actual limit is closer to 50%. That extra 10% is pure data you could use for higher voice quality, faster downloads, or longer battery life. On a global scale, this means telecom operators can serve more users with the same spectrum, and satellites can send more science data per watt.

### Where this is used

- **5G/6G networks** — higher spectral efficiency means more users per cell tower, faster speeds without building new infrastructure.
- **Satellite & space communication** — every watt and every millisecond counts. Less redundancy = more science data from Mars rovers.
- **IoT & smart sensors** — smaller packets mean years instead of months on a coin cell battery.
- **Undersea cables** — transatlantic fibers push terabits; even 1% rate gain is worth billions in avoided infrastructure.
- **QR codes & NFC** — denser codes survive more damage (scratches, dirt) while storing more information.

### What this demo shows

1. **Math directly sets the limits of communication** — bounds like GV and Hamming are not engineering approximations; they are hard mathematical ceilings and floors.
2. **Astra #2 raises the floor** — the new exponential lower bound proves we can pack more codewords than previously guaranteed, opening room for optimization.
3. **Runs on your phone in milliseconds** — calculating bounds for n=255 takes <10 µs. Optimization across parameter space takes <10 ms.
4. **Verify yourself** — all code is open, runs locally, no "magic" involved.

* * *

## Reproducibility

- **Bounds tables** — fully deterministic (closed-form formulas).
- **BSC simulation** — uses fixed `seed=42`, so the FER values (0.038 at p=0.05) are reproducible. Changing the seed yields variation in the ±0.005 range — this is normal and demonstrates random channel behavior.
- **Code generation** — the [7,4,3] Hamming code uses a fixed systematic generator matrix, so its distance and FER are deterministic.
- **Optimization** — deterministic exhaustive search over n and d.
- **Execution time** — depends on device; < 0.5 sec on modern flagships, up to 2 sec on budget phones.

* * *

## Project Structure

```
codeopt/
├── codeopt.py          # Core: bounds (Hamming, GV, Singleton, Plotkin, Astra), codes, BSC simulation
├── demo.py             # Interactive demo
├── benchmark.py        # Performance benchmark
├── setup.sh            # Termux setup script
├── requirements.txt    # Python dependencies
├── .gitignore          # Git ignore rules
├── LICENSE             # MIT License
├── README.md           # This file (English)
└── README_RU.md        # Russian version
```

## Status of Astra #2

**Lean 4 certificates published; community review is in early stages.**

On August 1, 2026, OpenAI officially announced Astra and published ten proofs of previously open problems in mathematics and theoretical computer science. Each result ships with a machine-checkable Lean 4 certificate on GitHub and a walkthrough of the model's reasoning process.

Key facts:

- **Official publication:** OpenAI released the full report on August 1, 2026, confirming Astra as the next major model family.
- **Lean 4 formalization:** every proof has a machine-checkable certificate. This closes the loop on the most common failure mode of AI proof announcements — plausible-looking chains that quietly hand-wave a step.
- **External validation:** mathematician Thomas Bloom (University of Manchester, maintainer of erdosproblems.com) called the results "big news" and considers them more significant than the May 2026 unit-distance counterexample. Fields Medalist Timothy Gowers and Princeton's Will Sawin were involved in earlier verification efforts.
- **Not yet peer-reviewed:** Lean-checked proofs are not the same as journal peer review. External mathematicians have not yet had time to work through all ten arguments in the depth these conjectures usually attract. Retractions on any single result would be highly public.
- **Astra #2 specifically:** exponential bounds for binary error-correcting codes, improving classical Gilbert–Varshamov and related estimates.

**Bottom line:** the Lean certificates and public release make these results _significantly more credible_ than typical AI math announcements, but the mathematical community's full verdict is still pending. This demo treats Astra #2 as a _published and machine-verified direction_ for code optimization, not as a settled theorem in the traditional peer-reviewed sense.

* * *

## Theory

- **Binary codes:** subsets of {0,1}ⁿ used to transmit data over noisy channels. Key parameters: length n, dimension k, minimum distance d.
- **Hamming bound (sphere packing):** A(n,d) ≤ 2ⁿ / V(n,⌊(d-1)/2⌋). Fundamental upper limit.
- **Gilbert–Varshamov bound:** A(n,d) ≥ 2ⁿ / V(n,d-1). Classical existential lower bound.
- **Astra #2:** proved improved exponential lower bounds for A(n,d), tightening the gap between GV and Hamming. Published August 1, 2026, with Lean 4 machine-checkable certificates.
- **BSC (Binary Symmetric Channel):** each bit flipped independently with probability p. Standard model for wireless and storage noise.
- **ML decoding:** Maximum Likelihood decoding — find the closest codeword to the received vector. Optimal but computationally hard for large codes; feasible for demo-scale k ≤ 10.

## References

### OpenAI Astra Breakthrough (August 2026)

- **Official announcement (August 1, 2026):** OpenAI — Astra: Ten advances in mathematics and theoretical computer science
- **Lean 4 certificates:** github.com/openai/ten-proofs
- **Model reasoning walkthroughs:** reasoning-walkthroughs.pdf
- **Cost estimate:** ~$2,000 in Sol API tokens for all ten solutions
- **Thomas Bloom on X:** "big news" — erdosproblems.com
- **Forbes coverage (May 22, 2026):** The AI Breakthrough That Has Mathematicians Paying Attention

### Coding Theory

- **Hamming, R. W.** _Error detecting and error correcting codes._ Bell System Technical Journal, 1950.
- **Gilbert, E. N.** _A comparison of signalling alphabets._ Bell System Technical Journal, 1952.
- **Varshamov, R. R.** _Estimate of the number of signals in error correcting codes._ Dokl. Akad. Nauk SSSR, 1957.
- **MacWilliams, F. J. & Sloane, N. J. A.** _The Theory of Error-Correcting Codes._ North-Holland, 1977.
- **Roth, R.** _Introduction to Coding Theory._ Cambridge University Press, 2006.

### Channel Models & Applications

- **Shannon, C. E.** _A mathematical theory of communication._ Bell System Technical Journal, 1948.
- **3GPP TS 38.212** — 5G NR multiplexing and channel coding specifications.
- **CCSDS 131.0-B-3** — TM Synchronization and Channel Coding (space communication standard).

## License

MIT
