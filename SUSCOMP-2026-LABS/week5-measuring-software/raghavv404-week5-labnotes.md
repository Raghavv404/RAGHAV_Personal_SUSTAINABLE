# Week 5 lab notes: Measuring software energy consumption

**GitHub username:** raghavv404
**Measurements taken:** 1 December 2026

## 1. Introduction and method

I measured how much energy the same kind of work (matrix multiplication) uses when it is written in different ways and run on different parts of the computer:

- **Part A:** pure Python loops and NumPy
- **Part B:** PyTorch on the CPU and on the GPU
- **Part C:** Part A again with a second meter

### Machine

| Item | Value |
|---|---|
| Model | MacBook Air (MacBookAir10,1) |
| CPU | Apple M1, 8 cores (4 performance, 4 efficiency), integrated GPU |
| Memory | 8 GB |
| OS | macOS 15.6 |
| Power | Charger connected, Low Power Mode off, battery charging from 23% to 87% |
| Software | Python 3.12.16, NumPy 2.5.5, PyTorch 2.15.0, macmon 0.12.1, CodeCarbon 3.3.3 |

### Meters

| Meter | `scope`: what it covers | `mode`: measured or estimated |
|---|---|---|
| macmon | SoC: CPU + GPU + Neural Engine | "measured (OS power model)": power figures reported by macOS, not an external power meter |
| CodeCarbon | CPU only | `CPU:cpu_load`: an **estimate** calculated from CPU load |

### How I kept the measurements clean

- **Warm-up:** each workload ran once for 5 s, unmeasured.
- **Repeats:** 5 rounds of 8 tests, 30 s per test, with 5 s pauses.
- **Alternating order:** each round started with a different test.
- **Baseline:** idle was measured with both meters in every round.
- **Quiet start:** the runs began only after the average SoC power was below 2 W in two 20 s checks in a row. The 2 W limit was my own choice.

### Problems with this data

The conditions were not as clean as the lab asks for:

1. **Four runs are invalid.** The Mac slept for about 15 minutes during each of them. `measure.py` flagged them and `analyse.py` skips them, so four tests have **4 valid runs instead of 5**. The invalid runs are shown in the tables but are not in the means or SDs.
2. **The lid was closed after round 1.** Rounds 2–5 ran while macOS was briefly awake in the background, so round 1 was measured under different conditions.
3. **Other apps were open.** Chrome, WhatsApp, Wispr Flow and Claude were running, and macOS background jobs were active.

I tried to repeat the experiment on 27 December, but it stopped after 23 of 40 runs when Chrome was opened. I did not mix those runs with these results (see Reflections).

## 2. Results

Energy per GFLOP is energy divided by work done, where one n × n multiplication is 2n³ floating-point operations. All SDs are sample standard deviations.

### 2.1 Idle (macmon)

**Goal:** find how much power the chip uses when no test is running.

```bash
python measure.py --csv runs.csv --label idle -- python workload.py idle --seconds 30
```

| Round | Time (s) | Energy (J) | Energy (Wh) | Avg power (W) | Valid? |
|---|---|---|---|---|---|
| 1 | 30.07 | 26.4 | 0.0073 | 0.88 | yes |
| 2 | 30.06 | 10.5 | 0.0029 | 0.35 | yes |
| 3 | 30.08 | 13.2 | 0.0037 | 0.44 | yes |
| 4 | 30.07 | 23.0 | 0.0064 | 0.76 | yes |
| 5 | 30.08 | 24.2 | 0.0067 | 0.80 | yes |
| **Mean** (n=5) | 30.07 | 19.4 | 0.0054 | 0.65 | |
| **SD** (n=5) | 0.01 | 7.1 | 0.0020 | 0.24 | |

### 2.2 Pure Python (macmon)

**Goal:** measure 120 × 120 matrix multiplication written as Python loops.

```bash
python measure.py --csv runs.csv --label python -- python workload.py python-matmul --seconds 30
```

| Round | Time (s) | Energy (J) | Energy (Wh) | Avg power (W) | Work (reps) | Speed (GFLOP/s) | Energy per GFLOP (J) | Valid? |
|---|---|---|---|---|---|---|---|---|
| 1 | 30.08 | 178.8 | 0.0497 | 5.95 | 509 | 0.0585 | 101.7 | yes |
| 2 | 30.05 | 198.2 | 0.0551 | 6.60 | 501 | 0.0577 | 114.5 | yes |
| 3 | 30.08 | 183.9 | 0.0511 | 6.11 | 500 | 0.0576 | 106.4 | yes |
| 4 | 30.06 | 176.8 | 0.0491 | 5.88 | 511 | 0.0589 | 100.1 | yes |
| 5 | 30.09 | 175.8 | 0.0488 | 5.84 | 502 | 0.0578 | 101.3 | **no, Mac slept** |
| **Mean** (n=4) | 30.07 | 184.5 | 0.0512 | 6.13 |  | 0.0582 | 105.7 | |
| **SD** (n=4) | 0.01 | 9.6 | 0.0027 | 0.32 |  | 0.0006 | 6.4 | |

### 2.3 NumPy (macmon)

**Goal:** measure the same 120 × 120 multiplication using NumPy. Its checksum matched the Python version (296208.0), so both gave the same result.

```bash
python measure.py --csv runs.csv --label numpy -- python workload.py numpy-matmul --seconds 30
```

| Round | Time (s) | Energy (J) | Energy (Wh) | Avg power (W) | Work (reps) | Speed (GFLOP/s) | Energy per GFLOP (mJ) | Valid? |
|---|---|---|---|---|---|---|---|---|
| 1 | 30.19 | 290.0 | 0.0805 | 9.60 | 2,147,734 | 247.42 | 39.07 | yes |
| 2 | 30.20 | 262.2 | 0.0728 | 8.68 | 2,201,508 | 253.61 | 34.46 | yes |
| 3 | 30.13 | 262.2 | 0.0728 | 8.70 | 2,172,071 | 250.22 | 34.94 | yes |
| 4 | 30.20 | 264.1 | 0.0734 | 8.74 | 2,191,833 | 252.50 | 34.86 | yes |
| 5 | 30.17 | 263.3 | 0.0731 | 8.73 | 2,159,611 | 248.79 | 35.28 | yes |
| **Mean** (n=5) | 30.18 | 268.4 | 0.0745 | 8.89 |  | 250.51 | 35.72 | |
| **SD** (n=5) | 0.03 | 12.1 | 0.0034 | 0.40 |  | 2.56 | 1.89 | |

### 2.4 PyTorch on the CPU (macmon)

**Goal:** get a CPU result to compare with the GPU, using 2048 × 2048 matrices.

```bash
python measure.py --csv runs.csv --label torch-cpu -- python workload.py torch-matmul --device cpu --seconds 30
```

| Round | Time (s) | Energy (J) | Energy (Wh) | Avg power (W) | Work (reps) | Speed (GFLOP/s) | Energy per GFLOP (mJ) | Valid? |
|---|---|---|---|---|---|---|---|---|
| 1 | 31.78 | 243.4 | 0.0676 | 7.66 | 1,420 | 813.02 | 9.98 | yes |
| 2 | 32.05 | 208.0 | 0.0578 | 6.49 | 1,469 | 840.82 | 8.24 | yes |
| 3 | 31.80 | 217.6 | 0.0604 | 6.84 | 1,425 | 815.42 | 8.89 | **no, Mac slept** |
| 4 | 31.68 | 212.6 | 0.0590 | 6.71 | 1,492 | 853.87 | 8.29 | yes |
| 5 | 31.57 | 208.3 | 0.0579 | 6.60 | 1,486 | 850.83 | 8.16 | yes |
| **Mean** (n=4) | 31.77 | 218.1 | 0.0606 | 6.87 |  | 839.64 | 8.67 | |
| **SD** (n=4) | 0.21 | 17.0 | 0.0047 | 0.54 |  | 18.60 | 0.87 | |

### 2.5 PyTorch on the GPU (macmon)

**Goal:** run the same PyTorch multiplication on the M1 GPU. The checksum matched the CPU version (2147625728.0).

```bash
python measure.py --csv runs.csv --label torch-gpu -- python workload.py torch-matmul --device mps --seconds 30
```

| Round | Time (s) | Energy (J) | Energy (Wh) | Avg power (W) | Work (reps) | Speed (GFLOP/s) | Energy per GFLOP (mJ) | Valid? |
|---|---|---|---|---|---|---|---|---|
| 1 | 33.17 | 398.8 | 0.1108 | 12.02 | 2,721 | 1557.69 | 8.53 | yes |
| 2 | 32.42 | 386.0 | 0.1072 | 11.91 | 2,901 | 1661.18 | 7.75 | yes |
| 3 | 32.84 | 377.6 | 0.1049 | 11.50 | 2,812 | 1610.11 | 7.82 | yes |
| 4 | 33.93 | 374.2 | 0.1039 | 11.03 | 2,871 | 1643.73 | 7.59 | yes |
| 5 | 33.10 | 375.9 | 0.1044 | 11.36 | 2,848 | 1630.72 | 7.68 | yes |
| **Mean** (n=5) | 33.09 | 382.5 | 0.1062 | 11.56 |  | 1620.69 | 7.87 | |
| **SD** (n=5) | 0.55 | 10.2 | 0.0028 | 0.41 |  | 39.85 | 0.38 | |

### 2.6 Idle (CodeCarbon)

**Goal:** get the idle baseline for the second meter.

```bash
python measure.py --csv runs.csv --label idle --meter codecarbon -- python workload.py idle --seconds 30
```

| Round | Time (s) | Energy (J) | Energy (Wh) | Avg power (W) | Valid? |
|---|---|---|---|---|---|
| 1 | 30.04 | 359.6 | 0.0999 | 11.97 | yes |
| 2 | 30.27 | 271.5 | 0.0754 | 8.97 | **no, Mac slept** |
| 3 | 30.04 | 323.9 | 0.0900 | 10.78 | yes |
| 4 | 30.05 | 300.1 | 0.0834 | 9.99 | yes |
| 5 | 30.04 | 271.7 | 0.0755 | 9.04 | yes |
| **Mean** (n=4) | 30.04 | 313.8 | 0.0872 | 10.45 | |
| **SD** (n=4) | 0.00 | 37.2 | 0.0103 | 1.24 | |

### 2.7 Pure Python (CodeCarbon)

**Goal:** repeat the Python test with the second meter.

```bash
python measure.py --csv runs.csv --label python --meter codecarbon -- python workload.py python-matmul --seconds 30
```

| Round | Time (s) | Energy (J) | Energy (Wh) | Avg power (W) | Work (reps) | Speed (GFLOP/s) | Energy per GFLOP (J) | Valid? |
|---|---|---|---|---|---|---|---|---|
| 1 | 30.08 | 405.2 | 0.1125 | 13.47 | 506 | 0.0582 | 231.7 | yes |
| 2 | 30.05 | 489.4 | 0.1359 | 16.29 | 499 | 0.0575 | 283.8 | yes |
| 3 | 30.06 | 318.0 | 0.0883 | 10.58 | 509 | 0.0586 | 180.8 | yes |
| 4 | 30.04 | 501.8 | 0.1394 | 16.70 | 502 | 0.0578 | 289.2 | yes |
| 5 | 30.07 | 318.7 | 0.0885 | 10.60 | 511 | 0.0588 | 180.5 | yes |
| **Mean** (n=5) | 30.06 | 406.6 | 0.1129 | 13.53 |  | 0.0582 | 233.2 | |
| **SD** (n=5) | 0.01 | 88.7 | 0.0246 | 2.96 |  | 0.0005 | 53.0 | |

### 2.8 NumPy (CodeCarbon)

**Goal:** repeat the NumPy test with the second meter.

```bash
python measure.py --csv runs.csv --label numpy --meter codecarbon -- python workload.py numpy-matmul --seconds 30
```

| Round | Time (s) | Energy (J) | Energy (Wh) | Avg power (W) | Work (reps) | Speed (GFLOP/s) | Energy per GFLOP (mJ) | Valid? |
|---|---|---|---|---|---|---|---|---|
| 1 | 30.44 | 424.5 | 0.1179 | 13.94 | 2,099,700 | 241.87 | 58.50 | yes |
| 2 | 30.08 | 374.0 | 0.1039 | 12.43 | 2,168,113 | 249.77 | 49.91 | yes |
| 3 | 30.08 | 324.4 | 0.0901 | 10.78 | 2,201,939 | 253.66 | 42.62 | yes |
| 4 | 30.09 | 477.3 | 0.1326 | 15.86 | 2,134,843 | 245.93 | 64.69 | **no, Mac slept** |
| 5 | 30.08 | 309.7 | 0.0860 | 10.29 | 2,242,314 | 258.31 | 39.96 | yes |
| **Mean** (n=4) | 30.17 | 358.1 | 0.0995 | 11.86 |  | 250.90 | 47.75 | |
| **SD** (n=4) | 0.18 | 52.1 | 0.0145 | 1.66 |  | 6.96 | 8.31 | |

### 2.9 Summary

From `python analyse.py runs.csv --baseline python`:

| Meter | Test | Avg power (W) | Speed (GFLOP/s) | Energy per GFLOP | Above idle, per GFLOP | Energy compared with Python |
|---|---|---|---|---|---|---|
| macmon | python | 6.13 ± 0.32 | 0.058 | 106 ± 6.45 J | 94.6 J | – |
| macmon | numpy | 8.89 ± 0.40 | 250.51 | 35.7 ± 1.89 mJ | 33.1 mJ | 2,958× less |
| macmon | torch-cpu | 6.87 ± 0.54 | 839.64 | 8.67 ± 0.87 mJ | 7.85 mJ | 12,192× less |
| macmon | torch-gpu | 11.56 ± 0.41 | 1,620.69 | 7.87 ± 0.38 mJ | 7.43 mJ | 13,424× less |
| CodeCarbon | python | 13.53 ± 2.96 | 0.058 | 233 ± 53 J | 53.4 J | – |
| CodeCarbon | numpy | 11.86 ± 1.66 | 250.90 | 47.7 ± 8.31 mJ | 5.85 mJ | 4,884× less |

Mean idle power was 0.65 W with macmon and 10.45 W with CodeCarbon.

## 3. Worked example

NumPy, round 2, macmon: *E* = 262.20 J, *t* = 30.198 s, 2,201,508 multiplications.

1. **Average power:** *P* = *E* / *t* = 262.20 / 30.198 = **8.68 W**
2. **Energy in Wh:** 262.20 / 3600 = **0.0728 Wh**
3. **Idle energy over the same time:** 0.646 W × 30.198 s = 19.5 J
4. **Energy above idle:** 262.20 − 19.5 = **242.7 J**
5. **Work done:** 2 × 120³ × 2,201,508 / 10⁹ = **7,608 GFLOP**
6. **Energy per GFLOP:** 262.20 / 7,608 = 0.0345 J = **34.5 mJ**

These match the round 2 row in section 2.3.

## 4. Comparison

### NumPy and Python

NumPy used about **2,958 times less energy per GFLOP** than pure Python (35.7 mJ and 106 J). This was **not** because power went down: NumPy drew about 1.45 times more power (8.89 W and 6.13 W). It saved energy because it was about **4,300 times faster**.

### GPU and CPU in PyTorch

This is a fair comparison because both used the same library, matrix size and number format.

- The GPU was **1.93 times faster** but drew **1.68 times more power**.
- It used about **9% less energy per GFLOP** (7.87 mJ and 8.67 mJ), or about 5% less above idle.
- The saving came from finishing sooner, but the extra power cancelled most of the benefit.

The 9% difference is about the same size as the CPU test's SD (0.87 mJ), so it is only weak evidence that the GPU saves energy. The GPU did use less in all four rounds where both runs were valid. Its speed advantage is much clearer.

### GPU and NumPy

The GPU test used about **4.5 times less energy per GFLOP** than NumPy (7.87 mJ and 35.7 mJ). It drew 1.30 times more power but was 6.5 times faster. However, this is **not only a GPU effect**. The PyTorch tests used larger matrices (2048 instead of 120) and 32-bit numbers instead of 64-bit. PyTorch on the CPU already used about 4.1 times less energy per GFLOP than NumPy.

## 5. Scaling up to 100 TFLOP per year

For 100,000 GFLOP per year, using the macmon means:

- Energy (kWh) = energy per GFLOP × 100,000 / 3,600,000
- Run time (s) = 100,000 / speed

| Version | Total energy (kWh/year) | Above idle (kWh/year) | Run time |
|---|---|---|---|
| Python | 2.94 | 2.63 | 1,718,904 s (19.9 days) |
| NumPy | 0.000992 | 0.000920 | 399 s (6.7 min) |
| PyTorch, CPU | 0.000241 | 0.000218 | 119 s (2.0 min) |
| PyTorch, GPU | 0.000219 | 0.000206 | 62 s (1.0 min) |

Moving from Python to NumPy saves about 2.93 kWh per year. After that, moving to the GPU saves less than 0.001 kWh, so at this amount of work nearly all the benefit comes from no longer using pure Python loops. These figures cover only the SoC and assume the speed and power stay the same. The whole laptop would use more, especially during 20 days of running Python.

## Reflections

**What surprised me.** NumPy drew more power than Python and still used thousands of times less energy per GFLOP. The small energy saving from the GPU also surprised me: it almost doubled the speed but saved only about 9% of the energy.

**How the two meters compared.** CodeCarbon gave higher power for every test:

| Test | macmon (W) | CodeCarbon (W) | CodeCarbon / macmon |
|---|---|---|---|
| idle | 0.65 | 10.45 | 16.2× |
| python | 6.13 | 13.53 | 2.2× |
| numpy | 8.89 | 11.86 | 1.3× |

If the only difference were what each meter covers, CodeCarbon should read **lower**, because it covers just the CPU while macmon also includes the GPU and Neural Engine. The main reason is that CodeCarbon was estimating. Its debug log showed that it assumed a maximum CPU power of **85 W** for this Mac. Its formula never goes below 10% of that, so it reports at least **8.5 W** even when the Mac is idle.

The formula also depends on CPU load, not on what the CPU is doing. That is a likely reason why CodeCarbon put Python above NumPy, while macmon showed the opposite. Its results varied much more too: the SD for Python was 2.96 W, compared with 0.32 W for macmon. The meters were used in separate runs, so some of the difference could also come from background activity.

**Which meter I trust.** I trust **macmon** more for this Mac, because it uses power figures from the system, its idle value is believable and its Python and NumPy runs varied less. It is still based on Apple's power model, and I did not check it against an external meter. CodeCarbon found the same overall result (NumPy uses thousands of times less energy per GFLOP), but I would not trust its watt values here.

**What the meters cannot see.** Neither main figure includes the screen, storage, Wi-Fi, the rest of the laptop or energy lost in the charger. Memory is also left out of both main figures, although both tools report a separate memory value in the `extra` column. The CodeCarbon figure leaves out the GPU as well. Neither meter covers the network, remote servers or the energy used to make the laptop.

**What I would do differently.** Conditions affected the results. In round 1, with the lid open, every macmon test except Python had its highest energy, and NumPy and both PyTorch tests used the most energy per GFLOP. I did not test whether the lid was the cause. In the unfinished repeat on 27 December, the battery was at 5–7% on a 15 W charger. NumPy ran at about 134 GFLOP/s instead of 251, and the GPU at about 429 instead of 1,621. The likely reason is that macOS limited the chip's power, but I did not confirm this. Next time I would charge the battery first, keep the lid open, close all other apps and complete all 40 runs without using the Mac.

## Acknowledgement

This lab is based on materials from the Sustainable Computing course by Adrian Friday, Lancaster University. I used Claude (an AI assistant) to write the scripts that automated the runs, analyse the data and draft this report. All results come from real measurements on my own laptop and are in `runs.csv`.
