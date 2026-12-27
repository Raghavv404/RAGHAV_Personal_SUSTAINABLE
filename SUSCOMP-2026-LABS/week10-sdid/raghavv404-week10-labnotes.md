# Week 10 lab notes: Sustainable Digital Interaction Design (SDID)

**GitHub username:** raghavv404
**Service studied:** LifeCache, a fictional AI-assisted life archive

C1–C10, E1–E5 and R1–R7 refer to the principles and questions in Preist, Schien and Blevis (CHI 2016).

## Warm-up

LifeCache relies on nine of the ten cornucopian principles, most strongly on **C8 (Eternal)** and **C9 (Ephemeral)**.

| Principle | LifeCache feature that relies on it |
|---|---|
| C1 Personal | Every user has a separate archive of their own life. |
| C3 Instant | Searches such as "When did I last meet Alex?" are expected to give an answer straight away. |
| C4 Shareable | The legacy archive is passed on to other people after death. |
| C5 High quality | Smart-glasses video and phone photos are kept in their original quality. |
| C6 Pervasive | Phone, wearables and smart glasses all feed one synced archive. |
| C7 Continuous access | Capture and memory search are meant to work anywhere, at any time. |
| C8 Eternal | "Never lose a moment": data is kept for a lifetime and beyond. |
| C9 Ephemeral | Ambient voice notes are saved automatically, even if nobody will ever play them. |
| C10 Rich, cross-modal | AI summaries combine photos, audio, location and messages, with capture running in the background. |

I left out **C2 (Variety)** because LifeCache does not offer a large catalogue of content to choose from. It does share the "store everything, decide later" attitude behind C2.

## Part A

### E1: Does the design encourage infrastructural expansion or obsolescence?

**Yes.** Continuous smart-glasses video needs much more upload and storage capacity, and because nothing is deleted, the storage must grow every year. AI indexing also needs more computing power in data centres. Older phones without enough battery or processing power for all-day capture could be replaced early, so it encourages device obsolescence too.

### E2: Does the design encourage increased infrastructural use?

**Yes.** Automatic capture creates uploads even when the user does nothing, so use is no longer limited by their attention. The AI summaries add regular processing on top, and the search feature becomes more useful the more is recorded, which encourages people to record more.

### E3: Does the design mitigate or reduce infrastructural use in some way?

**Mostly no, but it depends on details that the concept does not give.** Nothing in the description limits quality, deletes data or moves work to off-peak times. Smart-glasses video could be uploaded overnight, and a short AI summary could replace watching hours of video. That only saves storage if the original recording is then deleted, which goes against the "never lose a moment" promise.

### E4: Does the design encourage digital waste, or avoidance of it?

**It strongly encourages waste.** Ambient voice notes and smart-glasses video are uploaded without anyone deciding whether they matter, which is what Preist et al. call "uploading content that is never accessed". The waste happens twice: once when the data is uploaded and again for every year it is stored. AI search makes old data easier to find, but most recordings would probably still never be opened.

### E5: Does the design promote the sharing of infrastructure?

**Mostly no.** The archives are private, so if five friends record the same dinner with smart glasses, LifeCache stores five videos. The cloud servers are shared between users, which is more efficient than everyone owning a server, but this is normal for cloud services and not a benefit of this design. A family could share one legacy archive, but this would need careful consent and privacy rules.

## Part B

### R1: Worldwide use and planetary boundaries

**Step 1: assumed capture per person per day**

| Data | Assumption | GB/day |
|---|---|---:|
| Photos | 20 photos × 3 MB | 0.06 |
| Smart-glasses video | 2 hours of 1080p × 3 GB/hour | 6.00 |
| Audio | 8 hours compressed × 30 MB/hour | 0.24 |
| Location, messages, emails, documents | Rough allowance | 0.02 |
| **Total** | | **6.32** |

**Other assumptions:** 365 days a year, 1 GB = 1,000 MB, nothing is deleted, and one copy is stored. The archive size is taken at the end of the year. The emission factor stays the same for 10 years, and all 8 billion people use the service. Network traffic, AI processing and the capture devices are not included.

**Steps 2–4: archive size and emissions**

| | Calculation | Year 1 | Year 10 |
|---|---|---:|---:|
| Archive per person | 6.32 × 365 × years | 2,307 GB | 23,068 GB |
| Per person, low | × 0.04 kg CO₂e/GB-year | 92 kg/year | 923 kg/year |
| Per person, high | × 2 kg CO₂e/GB-year | 4,614 kg/year | 46,136 kg/year |
| World, low | × 8 billion people | **738 Mt/year** | **7,382 Mt/year** |
| World, high | × 8 billion people | **36,909 Mt/year** | **369,088 Mt/year** |

**Step 5: comparison**

| Compared with | Year 1 (low to high) | Year 10 (low to high) |
|---|---:|---:|
| My week 2 footprint: 22.32 kg CO₂e/year per person | 4 to 207 times | 41 to 2,067 times |
| Digital infrastructure in 2007: 253 Mt CO₂e/year | 3 to 146 times | 29 to 1,459 times |

My week 2 figure covers only the electricity used by my laptop, phone and router, not their manufacture, so it is not a full digital footprint.

**Conclusion.** Even with the lowest factor, storage alone would cause about three times the emissions of the whole 2007 digital infrastructure in the first year. The high year 10 result is several times larger than all of today's global greenhouse gas emissions (roughly 50–60 thousand Mt a year). It is therefore not a realistic forecast, but a sign that this service could not be built for everyone.

The worst part is that the archive never stops growing. Just to keep year 10 emissions at the year 1 level, storage would have to become 10 times cleaner per GB, or about 23% cleaner every year. I can only imagine LifeCache staying within limits if the video is mostly removed and the archive has a maximum size. Video is 95% of the data in this estimate.

### R2: Can the service deal with reduced infrastructure?

**Not as described.** Uploading 6 GB a day needs a good connection, and AI search over a cloud archive would stop working when the network or data centre is unavailable. Users who rely on it as their memory would lose it exactly when things go wrong. It would be more robust if a small text index were kept on the phone and only media needed the cloud.

### R3: Does the business model assume continued growth?

**Yes.** "Your life, safely remembered" promises storage for a lifetime, so costs rise every year for each user, even if no new users join. The legacy archive must also be kept after the person who paid for it has died. If storage stops getting cheaper, or energy or hardware becomes scarce, the company would have to raise prices, delete memories or close. Users could then lose their archive or be locked into paying for it.

### R4: What is the societal value, and when does it justify the use?

The strongest value is **memory support for people with dementia or a brain injury**, together with small family archives and oral history. For these uses, reminders, selected photos and voice notes could be worth their footprint even when infrastructure is limited. Recording every healthy person's day in HD has much less value to society and would be hard to justify in any restricted scenario. In a serious shortage, health care, emergency communication and basic messaging should come first.

### R5: Can a restricted version be imagined?

**Yes: a text-first life diary.** It would store short notes, places, dates and one small photo a day (about 0.5 MB), mostly on the user's own device. That is about 0.2 GB per year, more than 10,000 times less than my LifeCache estimate. It could still answer "When did I last meet Alex?", but could not replay the moment. It could work with unreliable internet or electricity, because it needs only a charged phone and an occasional backup. In a deeper collapse without working devices, a paper diary would be the better option.

### R6: Does it encourage a healthy relationship with technology?

**Mostly no.** LifeCache is sold as reducing cognitive burden, but people could stop trying to remember things and feel anxious when they are not recording. AI summaries also decide which parts of a life seem important, and they can be wrong. Ambient audio and smart glasses record other people who never agreed to it, which can make normal conversations less open. For someone with memory loss, the same dependency may be reasonable because it gives them more independence.

### R7: Is the service in tune with my values as a designer?

**Not in its current form.** I understand the wish to keep memories of family and friends, and I think the memory-support use is valuable. However, I cannot say with heart that saving every ordinary hour of video is worth emissions several times larger than those of my own devices. Forgetting is also a normal part of life. I would be willing to work on a smaller version in which people choose what matters, other people's consent is respected, and data can expire.

## Part C

Each change is first applied **on its own** to the original 6.32 GB per person per day.

### Change 1: Record moments, not hours

The smart glasses stop saving video continuously. They keep only the last 30 seconds in temporary memory, and the user taps to save a short clip. I assume 3 minutes of clips a day, which is 0.15 GB instead of 6 GB.

- **Improves E1 and E2:** much less upload and storage capacity is needed, and recording happens only when the user chooses it.
- **New estimate:** 0.06 + 0.15 + 0.24 + 0.02 = **0.47 GB/day** (93% less)
- **What the user loses:** moments they did not realise were important until later.

### Change 2: Turn speech into text on the device, then delete the audio

The phone transcribes voice snippets locally and deletes the recording after 24 hours. Eight hours of speech is about 0.0005 GB of text, assuming 9,000 words per hour and 6 bytes per word.

- **Improves E2 and E4:** raw audio is not uploaded or stored for years, but conversations can still be searched.
- **New estimate:** 0.06 + 6.00 + 0.0005 + 0.02 = **6.08 GB/day** (4% less)
- **What the user loses:** voices, tone and laughter, and the chance to check a wrong transcript. The phone also uses more battery.

The saving is small because video dominates, but audio becomes the largest part once Change 1 is made.

### Change 3: Weekly review, with deletion as the default

New photos, video and audio stay on the user's device for 7 days. Once a week, LifeCache suggests a few highlights, and anything the user does not choose is deleted. I assume that 10% is kept.

- **Improves E4 and E1:** unwanted data never reaches the cloud, and the archive grows more slowly.
- **New estimate for long-term storage:** 10% of 6.30 GB + 0.02 = **0.65 GB/day** (90% less). The device would need about 44 GB of temporary space.
- **What the user loses:** the "never lose a moment" promise, and a few minutes a week. Something deleted could turn out to matter later.

### All three together: LifeCache Lite

| Data | GB/day |
|---|---:|
| Photos (10% kept) | 0.006 |
| Video clips (10% kept) | 0.015 |
| Speech as text (all kept) | 0.0005 |
| Location, messages, emails, documents | 0.020 |
| **Total** | **about 0.04** |

| | Original | LifeCache Lite |
|---|---:|---:|
| Capture kept per person per day | 6.32 GB | 0.04 GB (about 150 times less) |
| World, year 1 | 738–36,909 Mt/year | 5–242 Mt/year |
| World, year 10 | 7,382–369,088 Mt/year | 48–2,424 Mt/year |

This is a big improvement, but Lite still grows every year, and with the high factor it passes the 253 Mt comparison in year 2. To really stay within limits, it would also need a **fixed maximum archive size**. These changes also do little for E5, because the archives are still separate.

## Reflections

**Different constraints.** Energy, materials and human attention limit a service in different ways, so improving one is not enough. Cleaner electricity would reduce the emissions of LifeCache's storage, but new drives, servers and smart glasses would still need raw materials. Attention is the limit that LifeCache ignores most: nobody has time to watch two hours of their own video every day, so most of it would be waste. My weekly review saves storage but costs some attention, so it has to stay short.

**Audience size.** A small footprint per person becomes large when multiplied by billions of users. In my estimate, 6.32 GB a day with the low factor is 92 kg per person in year 1. For 100,000 dementia patients, that is about 0.009 Mt a year, but for the whole world it is 738 Mt. A tool for a specific disease can therefore justify more data per person because the group is small and the benefit is high. An app for everyone needs strict limits from the start. Small services should still avoid waste, because they can grow or be copied.

**Three-levels model (Hilty and Aebischer).**

- **Direct effect:** the energy and materials needed to make and run the smart glasses, networks and data centres that store the video.
- **Enabling effect (induction):** automatic capture leads people to record and upload far more than they would have done by hand. There could also be a substitution effect if a digital archive replaces printed photo albums.
- **Systemic effect (rebound):** as storage becomes cheaper and more efficient, LifeCache can offer higher-quality video and longer recording, so total use rises and cancels the savings. Over time, being recorded all day could also become normal, making it hard for anyone to opt out.

**Main lesson.** The most important design decision was not how to store the data more efficiently, but whether to capture it at all.

## References

- C. Preist, D. Schien, E. Blevis, *Understanding and Mitigating the Effects of Device and Cloud Service Design Decisions on the Environmental Footprint of Digital Infrastructure*, CHI 2016. [doi:10.1145/2858036.2858378](https://doi.org/10.1145/2858036.2858378)
- L. M. Hilty, B. Aebischer, *ICT for Sustainability: An Emerging Research Field*, in *ICT Innovations for Sustainability*, Springer, 2015.
- The storage emission factor and the 253 Mt comparison are given in the lab brief. My footprint is from my week 2 lab notes.

## Acknowledgement

I used Claude (an AI assistant) to draft these notes and calculate the estimates. The capture amounts are assumptions, not measurements.
