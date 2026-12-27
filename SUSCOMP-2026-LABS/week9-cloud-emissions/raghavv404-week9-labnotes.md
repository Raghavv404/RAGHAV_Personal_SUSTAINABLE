# Week 9 – Measuring Cloud Emissions

## Introduction

This lab estimates the energy and emissions of code running on a Google Colab virtual machine (VM). It covers GPU start-up, matrix multiplication, grid carbon intensity, data transfer, and training a small model in two ways on the CPU and GPU.

**Main results**

- For matrix multiplication, the GPU was about 28.5 times faster and used about 2.5 times less energy per GFLOP than the CPU estimate.
- For the small model, the GPU was slower than the CPU with `DataLoader`. With `slices`, it was 40% faster and used 39% less energy.
- In the CPU training runs, about 90% of the counted energy went to a GPU that was reserved but not used.
- The same energy would cause about 32 times fewer emissions in Montréal than in Las Vegas, using Google's 2025 grid values.

## Setup and method

| Item | Value |
|---|---|
| Date | 1 December 2026, 21:26–21:49 CET for the main Colab session |
| **Region** | **Las Vegas, Nevada, US (`us-west4`)** |
| GPU | NVIDIA Tesla T4, 15,360 MiB memory, 70 W limit (driver 580.82.07, CUDA 13.0) |
| CPU | Intel Xeon @ 2.00 GHz, 2 vCPUs, 2 threads per core |
| Local machine | MacBook Air M1 in Slovenia |
| Second session | The Dalles, Oregon, US; Tesla T4; 22:24–22:25 CET. Used only for the `synchronize()` test |
| Third session | North Charleston, South Carolina, US (`us-east1`); CPU only; 27 December 2026, 14:35–14:37 CET. Used only for the upload test |
| Grid intensity for the VM | 360 g CO₂e/kWh (Google, 2025) |
| Grid intensity for Slovenia | 220 g CO₂e/kWh (my Week 2 value) |

I used the course version of the notebook updated on 23 November 2026. Two values were changed: CPU power (205 W to 165 W) and the Slovenian grid value (250 to 220). Extra cells were added for CPU details, printing all results, and the optional large-batch and `synchronize()` tests.

The matrix, training, `synchronize()`, MNIST download and upload tests were run three times. Results are mean ± sample standard deviation (n = 3). GPU start-up, idle power, the larger dataset's download and loading times, and the location, ping and traceroute checks were done once, so they have no standard deviation. `analyse_results.py` calculates the summary values, except those for the upload, which were calculated separately.

### CPU power estimate

Colab hides the exact CPU model. `lscpu` shows family 6, model 85, 38.5 MiB of L3 cache, and AVX-512 without `avx512_vnni`. This points to an Intel Skylake server chip. The closest match I found was the Xeon Platinum 8173M, with 28 cores and 56 threads. [A reseller lists it at 2.00 GHz and 165 W](https://parts.theserverstore.com/products/intel-xeon-platinum-8173m-cpu-28-core-2ghz-lga-3647-sr37q?redirect=1), but I found no source confirming that this is Colab's chip. **The model and 165 W are therefore assumptions.**

`CPU power = 165 W × 2 / 56 = 5.89 W`

With the notebook's example of 205 W, this would be 7.32 W, and all CPU energy estimates would be 24% higher.

### What is included

- **GPU:** power comes from NVIDIA's own readings. The matrix test uses the GPU's energy counter. The training test samples power about every 0.2 s and adds it up over time.
- **CPU:** energy is only an estimate. The matrix test assumes both vCPUs are fully busy. The training test uses the measured CPU utilisation, and assumes power rises in proportion to it.
- **Not included:** memory, storage, network equipment, cooling, other data-centre overhead and the emissions from making the hardware. Real emissions would be higher.

## 1. GPU start-up cost

| Step | Time (s) |
|---|---|
| `torch.cuda.is_available()` | 0.13785 |
| First use of the GPU | 0.26288 |
| Second use of the GPU | 0.00017 |

The first use took about 1,500 times longer than the second because it also had to create the CUDA context. Many short programs would pay this cost each time, while one longer program pays it once.

| GPU state | Performance state | Power |
|---|---|---|
| Before any program used it | P8 | 11 W |
| After the CUDA context was created | P0 | 29.46 W |
| 20 s idle test, after the matrix tests | Not recorded | 34.9 W |

With a context open, the GPU used about 2.7 times more power, even though it was not doing any work at the time of the reading. The later idle reading was higher, but I did not test why.

At 34.9 W, an idle GPU would use `34.9 × 24 / 1000 = 0.84 kWh` per day. At 360 g/kWh, that is about 0.30 kg CO₂e. **A reserved GPU still uses energy, so the session should be closed when it is not needed.**

## 2. CPU vs GPU: matrix multiplication

Each run multiplies 5000 × 5000 matrices, 10 times on the CPU and 100 times on the GPU. The GPU does 10 times more work, so total times and joules should not be compared directly. GFLOP/s and mJ per GFLOP allow a fair comparison of the work done.

| Run | CPU s | CPU GFLOP/s | CPU J | CPU mJ/GFLOP | GPU s | GPU GFLOP/s | GPU J | GPU W | GPU mJ/GFLOP |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.608 | 111 | 133 | 53.29 | 7.219 | 3,463 | 483 | 66.9 | 19.31 |
| 2 | 21.947 | 114 | 129 | 51.73 | 7.754 | 3,224 | 518 | 66.8 | 20.73 |
| 3 | 21.520 | 116 | 127 | 50.73 | 8.227 | 3,039 | 548 | 66.6 | 21.93 |
| **Mean** | 22.025 | 113.7 | 129.7 | 51.92 | 7.733 | 3,242 | 516.3 | 66.8 | 20.66 |
| **Std dev** | 0.548 | 2.5 | 3.1 | 1.29 | 0.504 | 213 | 32.5 | 0.2 | 1.31 |

- **Speed:** the GPU was about 28.5 times faster.
- **Energy:** the GPU used about 2.5 times less energy per GFLOP. With a 205 W CPU estimate, the CPU value would be 64.5 mJ/GFLOP, so the GPU would use about 3.1 times less.
- **Power:** the GPU averaged 66.8 W, or 95% of its 70 W limit.
- **Change between runs:** GPU speed fell by 12% from run 1 to run 3, while power stayed almost the same. Heat could be a cause, but I did not record temperature or clock speed during the runs.

This comparison counts only the processor doing the work. The reserved GPU also uses power during the CPU test. As a rough check, adding 34.9 W of idle GPU power to the CPU test gives about 360 mJ/GFLOP. Adding a fully busy CPU to the GPU test gives about 22.5 mJ/GFLOP. The GPU setup would then use about 16 times less energy, but this is a calculation, not a direct measurement.

**Compared with Week 5:** my MacBook averaged about 1.5–2.1 W for its CPU and GPU together, so the T4's power was roughly 32–46 times higher. The tasks and measurement methods were different, so this does not show which machine is more efficient. Energy per unit of work matters more than power alone.

### Emissions

`g CO₂e = J / 3,600,000 × 360`

| Device | As run | For the same 25 TFLOP |
|---|---|---|
| CPU (estimated) | 0.0130 ± 0.0003 g (2.5 TFLOP) | 0.130 g |
| GPU (measured) | 0.0516 ± 0.0033 g (25 TFLOP) | 0.052 g |

The GPU's total is higher only because it did 10 times more work. The CPU value for 25 TFLOP is scaled up from the smaller test. Neither value includes the idle power of the other processor.

### Optional: timing without `synchronize()`

Instead of removing `synchronize()`, I recorded two times in each run: one before calling it and one after. Each run did the same 100 multiplications. This used a **second Colab session** because the first one had disconnected. It also had a Tesla T4, but was in **The Dalles, Oregon**, so these times should not be compared directly with the table above.

| Run | Without `synchronize()` (s) | With `synchronize()` (s) |
|---|---|---|
| 1 | 0.0024 | 6.348 |
| 2 | 0.0034 | 6.541 |
| 3 | 0.0021 | 6.762 |
| **Mean ± std dev** | 0.0026 ± 0.0007 | 6.550 ± 0.207 |

Without `synchronize()`, the timer recorded only about 0.003 s because it stopped once the work was queued, not when it was finished. The GPU would look about 2,500 times faster than it was. An energy reading taken at that point would also miss most of the work.

## 3–4. VM location and carbon intensity

`ipinfo.io` placed the VM in Las Vegas, which the notebook matched to `us-west4`. Google's 2025 data gives **360 g CO₂e/kWh** and 65% carbon-free energy (CFE). CFE includes Google's clean-energy contracts, while the grid value is for the local electricity supply. I used the grid value for the emissions calculations.

| Region | Grid intensity in 2025 (g CO₂e/kWh) | Note |
|---|---|---|
| Montréal (`northamerica-northeast1`) | 11.36 | Lowest |
| Zürich (`europe-west6`) | 21.20 | Close to Slovenia |
| Milan (`europe-west8`) | 202.03 | Closest to Ljubljana |
| **Las Vegas (`us-west4`)** | **360.00** | **My VM** |
| Johannesburg (`africa-south1`) | 641.42 | Highest |

The highest value is about 56 times the lowest, a difference of 630.06 g/kWh. Milan is the closest region, about 420 km from Ljubljana in a straight line. Zürich is about 480 km away, but its grid intensity is about 9.5 times lower than Milan's. **The closest region is not always the cleanest.**

### Live values

These [Electricity Maps](https://app.electricitymaps.com/map) values are for 1 December 2026 at 21:30 CET (12:30 in Las Vegas). The site marked them as preliminary. The Nevada Power Company area was used for the VM's region.

| Area | Live intensity (g/kWh) | Carbon-free | Main sources | Yearly value used (g/kWh) |
|---|---|---|---|---|
| Nevada Power Company | 248 | 59% | Solar 2.4 GW, gas 1.5 GW, imports 1.4 GW | 360 |
| Slovenia | 383 | 57% | Nuclear 0.7 GW, coal 0.7 GW, hydro 0.4 GW; imports 1.0 GW | 220 |

Nevada's live value was 31% below its yearly value, and solar was its largest source at midday. Slovenia's was 74% above my Week 2 value. It was night, with no solar, and coal supplied as much power as nuclear. Slovenia has the lower yearly value, but **at that moment its grid was dirtier than Nevada's**. When code runs can matter as well as where.

The live and yearly values come from different sources. Electricity Maps uses lifecycle emissions and includes traded electricity, so differences in method could explain part of the gap.

## 5. Data transfer

The MNIST file is 11,490,434 bytes (11.49 MB). `wget` was not installed on my Mac, so I used `curl`. Here, 1 MB = 1,000,000 bytes. I converted the speeds shown by `wget`, which uses 1 MB = 1,048,576 bytes.

| Transfer | Run 1 | Run 2 | Run 3 | Mean ± std dev | Speed |
|---|---|---|---|---|---|
| Google storage to Mac (`curl`) | 1.600 s | 1.559 s | 0.924 s | 1.361 ± 0.379 s | 9.0 ± 3.0 MB/s |
| Google storage to Colab (`wget`) | 0.04 s | 0.05 s | 0.03 s | 0.040 ± 0.010 s | 292 ± 74 MB/s |
| Mac to Colab (Files panel, first 9 MB of the file, third session) | 9.673 s | 5.885 s | 7.278 s | 7.612 ± 1.916 s | 1.2 ± 0.3 MB/s |

**How the upload was measured:** this differs from the notebook. The upload tool used could not reach the `files.upload()` button and had a 10 MB limit. Instead, the first 9,000,000 bytes of `mnist.npz` were uploaded through Colab's Files panel. A timer in the browser ran from the start of the first upload request to the end of the last, so choosing the file is not included. One earlier upload is left out because the timer was not yet running. Checksums showed that every uploaded copy matched the original.

Because of the different file size, the upload should be compared by speed, not time. It was about 7 times slower than the direct download to my Mac. Colab sent the file as nine requests, one after another, and encoding made the data 33% larger (12.0 MB sent for a 9 MB file). In run 1, a single request took 5.2 s, while most took 0.5–0.7 s, which explains much of the variation. The upload was also done on a different day and to a VM in another region, so this is only a rough comparison.

**Download from Colab to Mac (`files.download()`):** I noticed that downloading the file from Colab was slower than downloading it directly from Google storage. This is only an observation, because the notebook cannot time this download.

Downloading from Google storage took about 34 times less time on Colab than on my Mac. This is only a rough comparison: `curl`'s time includes connecting to the server, while `wget`'s covers only the transfer and is rounded to 0.01 s. The Mac waited about 0.33 s before its first data arrived. Its speed also depends on my home connection.

For machine learning on Colab, I would download data directly from cloud storage, ideally near the VM. Going through my laptop adds another transfer over my home internet. Location can affect speed, but these tests do not show where the MNIST file is stored. I also did not measure network energy, so I cannot say how much energy this would save.

### Ping and traceroute

Both tests used `www.storage.googleapis.com`, as in the notebook.

| Measurement | Colab VM | Mac |
|---|---|---|
| Server reached | `104.154.125.27` | `142.251.38.155` |
| Ping: min / mean / max | 0.266 / 0.330 / 0.408 ms | 19.352 / 21.178 / 23.618 ms |
| Ping: variation shown by the tool | 0.045 ms | 1.693 ms |
| Packet loss | 0% | 0% |
| Hops to the server | 11 (hops 2–10 did not reply) | 5 |
| Final hop | 0.332 ms (one reply) | 27.393 and 21.477 ms |

The Colab result suggests a very close server, probably in or near the same region. The Mac's result falls between the notebook's 1–10 ms and 30–80 ms ranges. Its route passed through `google.peering.cz`, and `prg` in the final server's name may mean Prague. This suggests a server in Central Europe, but does not prove it.

**These results do not show where MNIST is stored.** The server that replies may only be a nearby entry point to Google's network. Also, `wget` used `storage.googleapis.com` and a different address (`142.250.101.207`). Fewer hops do not mean a faster route either: Colab had 11 hops but a much lower delay. Routers that did not reply can still forward traffic. The Mac's route also varied, with hop 4 returning two different servers.

## 6. Training energy

### What `ResourceLogger` does

`ResourceLogger` runs in a background thread while the model trains. About every 0.2 s, it saves the time, CPU utilisation, GPU utilisation, GPU memory activity and GPU power. `gpu_mem` shows how busy the memory is, not how much is used. `start()` clears the old data and starts recording, while `stop()` ends the thread. The helper functions then use these samples to estimate energy.

The logger uses a little CPU itself. It can also miss short changes in power between samples, as well as some time at the start and end of a run. This matters most in short runs.

### Downloading and loading the data

Downloading the YearPredictionMSD file (211,011,981 bytes) took 2.5 s. Unzipping it and reading the CSV took **9.79 s, about 3.9 times longer**. In this session, improving how the file is read would probably help more than a faster download. One option is to convert it once to a faster format, such as Parquet or `.npy`, but I did not test this. Neither step is included in the training energy.

### Idle baseline

Over 20 s, the CPU used 0.45 W (estimated) and the GPU used 34.92 W (measured), for a total of **35.36 W**.

### Training results

Each setup was run three times, alternating between setups. The batch size was 2,048. `dataloader` ran for 10 epochs and `slices` for 100, so they should be compared **per epoch**.

| Setup | Run | Time (s) | MSE | GPU util. (%) | CPU Wh | GPU Wh | Total Wh | Above idle Wh | mWh/epoch |
|---|---|---|---|---|---|---|---|---|---|
| dataloader, CPU | 1 | 32.717 | 0.9608 | 0.00 | 0.0348 | 0.3137 | 0.3485 | 0.0271 | 34.848 |
| dataloader, CPU | 2 | 31.215 | 0.9557 | 0.04 | 0.0318 | 0.2995 | 0.3313 | 0.0247 | 33.134 |
| dataloader, CPU | 3 | 31.244 | 0.9562 | 0.04 | 0.0315 | 0.3010 | 0.3325 | 0.0256 | 33.249 |
| dataloader, GPU | 1 | 35.869 | 0.9592 | 16.99 | 0.0368 | 0.3535 | 0.3903 | 0.0379 | 39.030 |
| dataloader, GPU | 2 | 36.015 | 0.9595 | 17.01 | 0.0375 | 0.3558 | 0.3933 | 0.0395 | 39.327 |
| dataloader, GPU | 3 | 35.400 | 0.9598 | 17.41 | 0.0363 | 0.3495 | 0.3858 | 0.0381 | 38.584 |
| slices, CPU | 1 | 30.515 | 0.8271 | 0.07 | 0.0310 | 0.2926 | 0.3236 | 0.0239 | 3.236 |
| slices, CPU | 2 | 30.519 | 0.8286 | 0.03 | 0.0311 | 0.2924 | 0.3234 | 0.0236 | 3.234 |
| slices, CPU | 3 | 31.386 | 0.8272 | 0.05 | 0.0332 | 0.3001 | 0.3332 | 0.0249 | 3.332 |
| slices, GPU | 1 | 18.834 | 0.8267 | 13.12 | 0.0193 | 0.1849 | 0.2042 | 0.0192 | 2.042 |
| slices, GPU | 2 | 18.160 | 0.8273 | 13.59 | 0.0193 | 0.1778 | 0.1971 | 0.0187 | 1.971 |
| slices, GPU | 3 | 18.283 | 0.8269 | 13.56 | 0.0175 | 0.1801 | 0.1976 | 0.0180 | 1.976 |

Mean ± standard deviation:

| Setup | Time (s) | GPU util. (%) | CPU Wh | GPU Wh | Total Wh | Above idle Wh | mWh/epoch |
|---|---|---|---|---|---|---|---|
| dataloader, CPU | 31.73 ± 0.86 | 0.03 ± 0.02 | 0.0327 ± 0.0018 | 0.3047 ± 0.0078 | 0.3374 ± 0.0096 | 0.0258 ± 0.0012 | 33.74 ± 0.96 |
| dataloader, GPU | 35.76 ± 0.32 | 17.14 ± 0.24 | 0.0369 ± 0.0006 | 0.3529 ± 0.0031 | 0.3898 ± 0.0037 | 0.0385 ± 0.0008 | 38.98 ± 0.37 |
| slices, CPU | 30.81 ± 0.50 | 0.05 ± 0.02 | 0.0318 ± 0.0012 | 0.2950 ± 0.0044 | 0.3268 ± 0.0056 | 0.0241 ± 0.0007 | 3.27 ± 0.06 |
| slices, GPU | 18.43 ± 0.36 | 13.42 ± 0.26 | 0.0187 ± 0.0010 | 0.1809 ± 0.0036 | 0.1996 ± 0.0039 | 0.0186 ± 0.0006 | 2.00 ± 0.04 |

Emissions per run, using total energy. The Montréal values are means calculated from the same energy results.

| Setup | Las Vegas, 360 g/kWh (`g_co2e`) | Slovenia, 220 g/kWh (`g_co2e_ref`) | Montréal, 11.36 g/kWh |
|---|---|---|---|
| dataloader, CPU (10 epochs) | 0.1215 ± 0.0034 g | 0.0742 ± 0.0021 g | 0.0038 g |
| dataloader, GPU (10 epochs) | 0.1403 ± 0.0013 g | 0.0858 ± 0.0008 g | 0.0044 g |
| slices, CPU (100 epochs) | 0.1176 ± 0.0020 g | 0.0719 ± 0.0012 g | 0.0037 g |
| slices, GPU (100 epochs) | 0.0719 ± 0.0014 g | 0.0439 ± 0.0009 g | 0.0023 g |

### Was the GPU faster with `dataloader`?

**No.** The GPU took 13% longer than the CPU and used 16% more total energy. Its average utilisation was only 17%. `DataLoader` fetches samples one by one in Python and then joins them into batches. The large improvement with `slices` suggests that data handling takes most of the time, rather than the model's calculations. On the GPU, the data is already in GPU memory, so each sample also needs its own small GPU operation. That could explain why the GPU was slower, but I did not profile the code.

### How much did `slices` help?

| Device | Time per epoch: dataloader → slices | Time reduction | Energy reduction per epoch |
|---|---|---|---|
| CPU | 3.17 s → 0.308 s | 10.3 times | 10.3 times |
| GPU | 3.58 s → 0.184 s | 19.4 times | 19.5 times |

**With `slices`, the GPU wins.** It took 40% less time than the CPU and used 39% less total energy. Changing how the data was supplied helped both devices, and had a bigger effect than choosing the CPU or GPU. The GPU's 13% utilisation shows that this small model still did not keep it busy.

The MSE fell from about 0.96 to 0.83. `slices` ran for 10 times as many epochs, so this does not show that it learns better per epoch.

### How much energy did the unused GPU use?

In both types of CPU run, the GPU accounted for **about 90% of the total energy**, even though its utilisation was close to 0%. Its average power was about 34.5 W, close to the 34.9 W measured when idle. It was slightly lower partly because the logger's samples do not cover the full training time. Since idle power is subtracted for the full time, `above_idle_wh` is also slightly too low.

Above-idle energy was only about 7–10% of the total. The two values answer different questions:

- **`total_wh`** includes the energy used to keep the VM's CPU share and GPU running. I would report this as the main result because the GPU was reserved for my session.
- **`above_idle_wh`** estimates the extra energy used by the training itself. It helps when comparing code, but hides the cost of reserving a GPU. It also depends on one idle test, and that power can change.

I would report both, with total energy as the main result. For a CPU-only task, a session without a GPU would avoid its idle power. Both values still leave out the parts listed in the method.

### What would change in the cleanest region?

If energy use stayed the same, emissions in Montréal would be `11.36 / 360 = 3.2%` of those in Las Vegas, or **96.8% lower**. The GPU `dataloader` run would fall from 0.1403 g to 0.0044 g. Different hardware or cooling could change the real result, and moving the data would add some energy. A cleaner region reduces emissions, but does not make the code use less energy.

### Optional: larger batches

`slices` was run for 100 epochs with a batch size of 65,536, three times on each device.

| Device | Time (s) | GPU util. (%) | MSE | mWh/epoch |
|---|---|---|---|---|
| CPU | 23.79 ± 1.07 | 0.02 ± 0.02 | 0.9914 ± 0.0039 | 2.56 ± 0.11 |
| GPU | 0.75 ± 0.05 | 47.6 ± 4.3 | 0.9954 ± 0.0045 | 0.108 ± 0.003 (**unreliable**) |

Compared with a batch size of 2,048, CPU time fell by 23% and energy per epoch by 22%. The GPU was about 25 times faster, and its utilisation rose from 13% to 48%.

Each GPU run had **only 4 power samples**, and the notebook warned that this was too few. The small standard deviation only shows that the three runs were similar, not that the energy value is accurate. Four samples cannot cover the whole run, so the value may be too low. The GPU utilisation value also comes from these few samples. I started a longer test with 2,000 epochs, but Colab disconnected, so there are no results from it.

The larger batch also gave worse results: GPU MSE rose from 0.827 to 0.995. With about 463,810 training rows, each epoch has 8 weight updates instead of 227. With the same learning rate and number of epochs, the model gets far fewer chances to learn. **Lower energy per epoch does not always mean less energy to reach the same accuracy.** A fair test would train both versions to the same MSE.

## Reflections

- **Changing the code had the biggest effect.** `slices` cut energy per epoch by about 10 times on the CPU and 20 times on the GPU. The same GPU was the worse choice with one data-loading method and the better choice with the other.
- **Large tasks use the GPU better.** It was much faster for matrix multiplication, but mostly idle when training the small model.
- **Reserved hardware has a cost.** I would not choose a GPU session for CPU work, and I would close it after use.
- **Location and time both matter.** Yearly averages favour Slovenia over Nevada, but the live values showed the opposite. For flexible work, I would check both before choosing where and when to run it.
- **Three similar runs do not guarantee an accurate result.** All the main results came from one VM, so they do not show how results vary between VMs. They also share the same CPU power assumption. In the large-batch GPU test, the values were close together but still unreliable.
- **Cloud results are harder to check.** In Week 5, I could choose the machine. Here, Google chose the region and hid the exact CPU, other users may have shared the host, and the session disconnected partway through. The next two were in different states, Oregon and South Carolina instead of Nevada. The GPU power readings are more direct than the CPU estimates, but they do not measure the whole server.

## Acknowledgement of AI assistance

Claude (Anthropic) ran the notebook and the upload test in my Google Colab account, and the network tests on my Mac. It also wrote the extra notebook cells and the analysis script, analysed the results and drafted this report. All reported measurements come from those runs. The comparison of the Colab download with the direct download is my own observation. The test that did not finish is marked, and no values were made up for it.
