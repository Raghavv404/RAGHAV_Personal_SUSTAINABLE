# Estimating Embodied Emissions - Week 3 Lab Notes
**Author:** Raghav Verma  
**Course:** Sustainable Computing (SUSCOMP-2026)  
**Location:** Ljubljana, Slovenia  
**Grid Carbon Intensity Factor:** 0.235 kg CO₂e/kWh (IJS Center for Energy Efficiency / Slovenian national baseline)

---

## Apple MacBook Air 13" (M1, 2020)

### 1. Device Manufacture & Embodied Carbon Look-up
* **Data Source:** Apple Product Environmental Report (PER) for the MacBook Air (M1, 2020).
* **Embodied Footprint:** **158 kg CO₂e** (approx. 76% attributed to production/manufacturing, 8% transportation, 15% use phase, and <1% end-of-life).
* **Reason for Choice:** Manufacturer LCA data following ISO 14040/14044 standards provides the most rigorous, device-specific lifecycle accounting available.

### 2. Use vs. Embodied Emissions Amortization Table
* **Annual Energy Use:** 24.684 kWh/year (calculated in Week 2)
* **Yearly Use Footprint:** $24.684 \text{ kWh} \times 0.235 \text{ kg CO}_2\text{e/kWh} = \mathbf{5.801 \text{ kg CO}_2\text{e/year}}$

| Time Span | Cumulative Energy Consumption (kWh) | Cumulative Use GHG Emissions (kg CO₂e) | Total Embodied GHG Emissions (Manufacturing) | Amortized Embodied Footprint (per year) |
| :--- | :--- | :--- | :--- | :--- |
| **1 Year** | 24.684 kWh | 5.801 kg CO₂e | 158.0 kg CO₂e | 158.00 kg CO₂e/yr |
| **3 Years** | 74.052 kWh | 17.402 kg CO₂e | 158.0 kg CO₂e | 52.67 kg CO₂e/yr |
| **5 Years** | 123.420 kWh | 29.004 kg CO₂e | 158.0 kg CO₂e | 31.60 kg CO₂e/yr |
| **10 Years** | 246.840 kWh | 58.008 kg CO₂e | 158.0 kg CO₂e | 15.80 kg CO₂e/yr |

---

## Apple iPhone 16

### 1. Device Manufacture & Embodied Carbon Look-up
* **Data Source:** Apple Product Environmental Report for iPhone 16 series.
* **Embodied Footprint:** **61 kg CO₂e** (reflecting high recycled content and lower-carbon shipping initiatives).
* **Reason for Choice:** Official manufacturer disclosure provides the most reliable primary source for modern smartphone production impacts.

### 2. Use vs. Embodied Emissions Amortization Table
* **Annual Energy Use:** 6.680 kWh/year (calculated in Week 2)
* **Yearly Use Footprint:** $6.680 \text{ kWh} \times 0.235 \text{ kg CO}_2\text{e/kWh} = \mathbf{1.570 \text{ kg CO}_2\text{e/year}}$

| Time Span | Cumulative Energy Consumption (kWh) | Cumulative Use GHG Emissions (kg CO₂e) | Total Embodied GHG Emissions (Manufacturing) | Amortized Embodied Footprint (per year) |
| :--- | :--- | :--- | :--- | :--- |
| **1 Year** | 6.680 kWh | 1.570 kg CO₂e | 61.0 kg CO₂e | 61.00 kg CO₂e/yr |
| **3 Years** | 20.040 kWh | 4.709 kg CO₂e | 61.0 kg CO₂e | 20.33 kg CO₂e/yr |
| **5 Years** | 33.400 kWh | 7.850 kg CO₂e | 61.0 kg CO₂e | 12.20 kg CO₂e/yr |
| **10 Years** | 66.800 kWh | 15.700 kg CO₂e | 61.0 kg CO₂e | 6.10 kg CO₂e/yr |

---

## Home Wi-Fi Router

### 1. Device Manufacture & Embodied Carbon Look-up
* **Data Source:** Industry Life Cycle Assessment (LCA) benchmarks and ICT equipment aggregation studies (e.g., Quantum Lifecycle / Ecoinvent database proxies for consumer networking hardware).
* **Embodied Footprint:** **80 kg CO₂e** (reflecting multi-layer PCB manufacturing, plastic/metal casing synthesis, and global component logistics).
* **Reason for Choice:** In the absence of a dedicated manufacturer environmental datasheet from generic router vendors, peer-reviewed LCA benchmarks provide a dependable ball-park estimate.

### 2. Use vs. Embodied Emissions Amortization Table
* **Annual Energy Use:** 70.080 kWh/year (calculated in Week 2)
* **Yearly Use Footprint:** $70.080 \text{ kWh} \times 0.235 \text{ kg CO}_2\text{e/kWh} = \mathbf{16.469 \text{ kg CO}_2\text{e/year}}$

| Time Span | Cumulative Energy Consumption (kWh) | Cumulative Use GHG Emissions (kg CO₂e) | Total Embodied GHG Emissions (Manufacturing) | Amortized Embodied Footprint (per year) |
| :--- | :--- | :--- | :--- | :--- |
| **1 Year** | 70.080 kWh | 16.469 kg CO₂e | 80.0 kg CO₂e | 80.00 kg CO₂e/yr |
| **2 Years** | 140.160 kWh | 32.938 kg CO₂e | 80.0 kg CO₂e | 40.00 kg CO₂e/yr |
| **5 Years** | 350.400 kWh | 82.344 kg CO₂e | 80.0 kg CO₂e | 16.00 kg CO₂e/yr |
| **10 Years** | 700.800 kWh | 164.688 kg CO₂e | 80.0 kg CO₂e | 8.00 kg CO₂e/yr |

---

## Reflections

Comparing our assets reveals a striking dichotomy between manufacturing-heavy assets and operation-heavy assets:

1. **The Dominance of Embodied Carbon in Short Lifespans:** For personal computing hardware like the MacBook Air and iPhone 16, the manufacturing footprint dwarfs the use-phase emissions over typical short replacement cycles. For instance, in year 1, the MacBook’s embodied footprint (158 kg CO₂e) is over **27 times higher** than its annual operational electricity footprint (~5.8 kg CO₂e). This underscores why hardware longevity is paramount—keeping a laptop for 5 to 10 years effectively dilutes the heavy upfront environmental toll of extraction and manufacturing.
2. **The Inversion in Always-On Infrastructure:** Conversely, the home Wi-Fi router tells a completely different story. Because it runs continuously at 8W without power-saving sleep states, its operational carbon footprint accumulates rapidly. Over a 10-year lifespan, cumulative energy emissions (164.7 kg CO₂e) actually exceed its manufacturing footprint (80 kg CO₂e). 
3. **The Power of Longevity:** Ultimately, these calculations highlight that sustainable computing cannot focus solely on low-power modes or clean energy grids. For high-embodied devices (laptops, phones), extending device lifespan is the single most effective tool for mitigating total lifetime carbon costs.

---

## References
1. Apple Inc. *MacBook Air (M1, 2020) Product Environmental Report*. ISO 14040/14044 lifecycle assessment.
2. Apple Inc. *iPhone 16 Product Environmental Report*. Corporate sustainability disclosures.
3. Quantum Lifecycle / Ecoinvent LCA Proxies. *Calculating the Carbon Footprint of Your IT Equipment & Network Hardware*.
4. IJS Center for Energy Efficiency. *National Electricity Grid Carbon Intensity Baseline for Slovenia (0.235 kg CO₂e/kWh)*.