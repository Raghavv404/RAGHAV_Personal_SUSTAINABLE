"""Summarise the recorded Lab 9 results (mean and sample standard deviation, n = 3)."""
import csv
from statistics import mean, stdev

def ms(v, d=4):
    return f"{mean(v):.{d}f} ± {stdev(v):.{d}f}"

print("== Matrix multiplication")
M = {"cpu": dict(t=[22.608, 21.947, 21.520], g=[111, 114, 116], j=[133, 129, 127], m=[53.29, 51.73, 50.73]),
     "gpu": dict(t=[7.219, 7.754, 8.227], g=[3463, 3224, 3039], j=[483, 518, 548], w=[66.9, 66.8, 66.6], m=[19.31, 20.73, 21.93])}
for dev, r in M.items():
    print(dev, {k: ms(v, 3) for k, v in r.items()}, "gCO2e as run:", ms([j / 3.6e6 * 360 for j in r["j"]], 5),
          "| per 25 TFLOP:", round(mean(r["m"]) * 25000 / 1000 / 3.6e6 * 360, 4))
print("speed ratio", mean(M["gpu"]["g"]) / mean(M["cpu"]["g"]), "mJ ratio", mean(M["cpu"]["m"]) / mean(M["gpu"]["m"]))
print("CPU mJ/GFLOP with 205 W:", mean(M["cpu"]["m"]) * 205 / 165)
print("GPU power / limit", mean(M["gpu"]["w"]) / 70)

print("== MNIST download (MB = 1e6 bytes)")
mac = [1.600193, 1.559194, 0.923897]
print("mac", ms(mac, 3), "s", ms([11.490434 / t for t in mac], 2), "MB/s")
print("colab", ms([0.04, 0.05, 0.03], 3), "s", ms([x * 1.048576 for x in (296, 200, 338)], 0), "MB/s (wget MiB converted)")

print("== Training")
R = list(csv.DictReader(open("training-runs.csv")))
IDLE_C, IDLE_G = 0.44792098218642834, 34.916636509727226
S = {}
for L in ("dataloader", "slices"):
    for d in ("cpu", "cuda"):
        rows = [r for r in R if r["loading"] == L and r["device"] == d]
        S[L, d] = {k: [float(r[k]) for r in rows] for k in rows[0] if k not in ("device", "loading")}
        s = S[L, d]
        print(L, d, {k: ms(s[k]) for k in ("time_s", "mse", "cpu_util_%", "gpu_util_%", "cpu_wh", "gpu_wh", "total_wh", "above_idle_wh", "mwh_per_epoch", "g_co2e", "g_co2e_ref")})
        t = mean(s["time_s"])
        print("   s/epoch", t / mean(s["epochs"]), "GPU W", mean(s["gpu_wh"]) * 3600 / t, "GPU share %", 100 * mean(s["gpu_wh"]) / mean(s["total_wh"]),
              "above-idle mWh/epoch", mean(s["above_idle_wh"]) * 1000 / mean(s["epochs"]), "above-idle share %", 100 * mean(s["above_idle_wh"]) / mean(s["total_wh"]),
              "Montreal g", mean(s["total_wh"]) / 1000 * 11.36)
        print("   total with 205 W CPU:", mean(s["cpu_wh"]) * 205 / 165 + mean(s["gpu_wh"]))
for d in ("cpu", "cuda"):
    a, b = S["dataloader", d], S["slices", d]
    print(d, "slices vs dataloader: time/epoch x", (mean(a["time_s"]) / 10) / (mean(b["time_s"]) / 100), "energy/epoch x", mean(a["mwh_per_epoch"]) / mean(b["mwh_per_epoch"]))
for L in ("dataloader", "slices"):
    print(L, "cuda vs cpu: time", mean(S[L, "cuda"]["time_s"]) / mean(S[L, "cpu"]["time_s"]), "energy", mean(S[L, "cuda"]["total_wh"]) / mean(S[L, "cpu"]["total_wh"]))

print("== Large batch")
B = list(csv.DictReader(open("largebatch-runs.csv")))
for d in ("cpu", "cuda"):
    rows = [r for r in B if r["device"] == d]
    f = lambda k: [float(r[k]) for r in rows]
    print(d, {k: ms(f(k)) for k in ("time_s", "mse", "gpu_util_%")}, "mWh/epoch", ms([(float(r["cpu_wh"]) + float(r["gpu_wh"])) * 10 for r in rows]))
print("Lowest/highest region", 641.42 / 11.36, "360/11.36", 360 / 11.36, "360/220", 360 / 220)
print("Dataset MB/s", 211.011981 / 2.5, "load/download", 9.79 / 2.5)

print("== synchronize() test (second VM)")
q, full = [0.0024004, 0.0033786, 0.0021255], [6.347576, 6.540534, 6.761853]
print("without", ms(q, 5), "with", ms(full, 3), "ratio", mean(full) / mean(q))
