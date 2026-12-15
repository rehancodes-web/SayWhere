# SayWhere • Full problem and solution map

These are the 32 design hypotheses in the team’s original road-crash tree. The focus is item 17, with item 22 as the proposed evaluation channel. No feature count is an outcome measure. The evidence column holds only figures checked against their source on 15 December 2026 (A is MoRTH 2024, B the Tamil Nadu 108 study; the rest are listed in [Sources](Sources.md)). A dash means no checked figure yet.

## Prevent • Rear visibility, following distance and fatigue

| ID | Problem | Proposed response | Checked evidence |
|---|---|---|---|
| 1 | Rear radar needs extra hardware | RearEye would reuse a mounted spare phone for a rear view. | Two-wheeler riders were 46.2% of people killed in 2024 (A) |
| 2 | A vehicle closes from behind | Test a closing-speed warning and vibration on recorded scenes. | Rear-end crashes caused 21.1% of road deaths in 2024 (A) |
| 3 | A rider follows too closely | Brake Buffer would estimate the gap using the forward camera. | — |
| 4 | Sudden braking at junctions | Group repeated braking events to flag junctions for review. | Riders reported Bengaluru AI signals skipping amber in 2025; the cause is disputed |
| 5 | Long shifts go untracked | WakeWing would log hours and suggest a break. | Truck drivers average about 12 h a day, and almost half keep driving when tired (SaveLIFE 2020) |
| 6 | Older vehicles lack fatigue alerts | Assess optional on-device fatigue cues across vehicle types. | A March 2025 draft rule covers drowsiness warnings on new buses and trucks only |
| 7 | An alarm offers no exit plan | A voice prompt would suggest a safe rest stop. | — |

Vehicle warnings need controlled testing. Never encourage a tired driver to continue.

## Prevent • Rider pressure and hazards that go unreported

| ID | Problem | Proposed response | Checked evidence |
|---|---|---|---|
| 8 | Delivery deadlines encourage risk | Rider mode would flag speed or wrong-way travel after validation. | Bengaluru police booked 1.46 lakh cases against delivery riders in 2023–25 |
| 9 | Work-related crashes go unrecorded | Let a rider mark a trip as on duty and decide whether to share it. | — |
| 10 | Near misses leave no record | Near-Miss Atlas would group hard stops and swerves by road. | — |
| 11 | Dangerous sites remain unfixed | Track reports, days open and independently confirmed repairs. | Long-term fixes on 5,036 of 13,795 highway black spots (Rajya Sabha, Mar 2025) |
| 12 | Local streets have uneven coverage | Compare anonymised events per trip across city roads. | — |
| 13 | Potholes are hard to document | Prepare an editable report with a location, photo and impact data. | 2,385 pothole deaths in 2024, up 10.4% (A) |
| 14 | Riders set off without helmets | Offer a voluntary helmet check before a ride. | 54,122 people killed in 2024 were not wearing a helmet (A, table 3.3) |

Review exposure, privacy and false alarms. Keep urgent help available regardless of checks.

## Detect • A crash must be noticed, identified and located

| ID | Problem | Proposed response | Checked evidence |
|---|---|---|---|
| 15 | A rider cannot raise the alarm | Relay would test motion-based crash detection, a voice check and a cancel window on simulated two-wheeler traces. | — |
| 16 | The rider cannot identify themselves | Offer an opt-in emergency card and a family alert with permission. Assess privacy before storing any event history. | A single Bhopal case: the family learned of a death 72 h later |
| 17 | A witness cannot name the road | SayWhere separates caller and incident, compares road levels and directions, checks signs and prepares an editable read-back. | Rural ambulance drivers in Tamil Nadu named unclear location details as a cause of delay (B) |

Location reporting is the first scope. No automatic emergency call or family alert is active.

## Help • What keeps a witness from helping?

| ID | Problem | Proposed response | Checked evidence |
|---|---|---|---|
| 18 | Fear of police questioning | Samaritan Shield would show a reviewed rights card and QR link. | In 2018, 62% of hesitant bystanders cited police or legal hassles (SaveLIFE) |
| 19 | No record of assistance | Offer a signed, time-stamped receipt. It cannot prove what happened. | In 2018, 64% of police surveyed took helpers' details (SaveLIFE) |
| 20 | Reward forms are difficult | Prepare a Rah-Veer draft only after checking current eligibility. | Up to ₹25,000, at most five awards a person a year (MoRTH guidelines) |
| 21 | Urgent care feels unfamiliar | Explore clinician-approved offline voice prompts in local languages. | Bleeding is estimated at nearly 40% of road-injury trauma deaths (Indian Pediatrics 2023) |
| 22 | Few opportunities to practise | Use five-minute, fictional witness drills at rider induction. | In 2018, 84% did not know the Good Samaritan law (SaveLIFE) |
| 23 | Separate tools interrupt the handoff | Link the location card to approved guidance, referral and records. | — |
| 24 | Recording can distract from helping | Open Help before the optional sign scanner. Never require video. | Koppal, 2017: a teen lay bleeding about 25 min while people filmed |

Rights, rewards and medical content require independent review. A drill does not certify a responder.

## Route • Delays can continue after the first call

| ID | Problem | Proposed response | Checked evidence |
|---|---|---|---|
| 25 | No local help has arrived | Explore opt-in alerts for trained responders under dispatcher control. | At one Maharashtra hospital, 20.6% arrived within the golden hour; a Puducherry study found 55% |
| 26 | Transport is delayed | Provide access to operator-led transport decisions, with clinical review. | Ambulances took 25–35 min on core national highways (2024 survey) |
| 27 | The nearest facility may lack care | Check trauma services, CT and specialist capability with a data owner. | — |
| 28 | The receiving team lacks context | Send a minimal pre-arrival card only to an accepting facility. | — |
| 29 | Repeated transfers cost time | Test referral options with authorised staff and verified availability. | A reported study of 1,474 NIMHANS neurotrauma patients: 95.2% came through 1–3 other hospitals |
| 30 | Injury severity is unclear | Study clinician-led triage prompts. No automated camera diagnosis. | — |
| 31 | Paperwork can delay admission | Offer a reviewed summary of treatment obligations and escalation. | — |
| 32 | Cashless coverage is uneven | Map verified scheme coverage gaps separately from care decisions. | PM RAHAT covers up to ₹1.5 lakh per victim for 7 days (PIB 2026) |

A map cannot confirm readiness or acceptance. Clinical and dispatch teams retain control.
