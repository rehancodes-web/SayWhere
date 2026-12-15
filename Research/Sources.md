# SayWhere • evidence for the 23-slide Round 1 presentation

[PowerPoint](../SayWhere_Presentation.pptx) · [PDF](../SayWhere_Presentation.pdf)

The problem graph and screens are original design proposals. Figures below describe public records or simulations. The proposed Android workflow has no measured user outcomes.

| Slides | Claim and source |
|---|---|
| 1–2 | [Silk Board crossing 1](Crossings.csv), [method and DIGIPIN](Geography.md), keys C, D, E and K. The call is fictional. |
| 3–4 | [MoRTH table 4.4](https://morth.gov.in/backend/documents/uploaded/Road%20Accidents%20in%20India%20-%202024.pdf#page=98) and table 6.2 in A. Study B, table 5.7, response 5 discusses absent callers. [Slovenian medical call data](https://pmc.ncbi.nlm.nih.gov/articles/PMC11415876/) supply the 9.3% figure. None of these sources estimates the local frequency of wrong-road calls. |
| 5–8 | [Original problem tree](Problem_Tree.md), [design responses](Build_Plan.md), [sign failures](Test_Methods.md), [Google crash detection](https://support.google.com/pixelphone/answer/7055029), I–N. Red indicates team priorities. |
| 9–10 | Official scoring R, [practice protocol](Pilot_Plan.md), [112](https://www.mha.gov.in/emergency-response-support-system-erss). Mock controls are inert. |
| 11–12 | [Device design and technical documentation](Build_Plan.md), F–J. Only map and Windows OCR results are measured. |
| 13 | [First question](Tests/Red_Team_Results.csv), [two-question comparison](Test_Methods.md) and [wider check](Tests/Radius_Check.csv). The first prompt isolated 414 vs 338 targets. Up to two prompts isolated 433 for either order. 124 − 45 = 79 fewer second questions. See F, G, X and [source code](Tests/Radius_Check.py). |
| 14–15 | C, K–N, U. [Google Routes flyover context](https://developers.google.com/maps/documentation/routes/flyover-narrow). The ELS specification allows altitude and vertical accuracy. The table describes task fit and assumes no particular Indian centre receives those fields. |
| 16 | [Level replay](Level_Study.md), S and T. The two margins are 4 and 10 metres. Map labels generate and score the same traces. |
| 17 | [Additional map areas](Geography.md#additional-study-areas-for-slides-17-and-19), [52 pairs and 832 trials per setting](Tests/Transfer.csv), [reproduction](Tests/Transfer.py). [Proposed build](Build_Plan.md) and [Cup terms](https://iqoobuilderscup.reskilll.com/terms/). [60 exploratory](Tests/Sign_Graded.csv) plus [180 challenge](Tests/Hard_Sign_Graded.csv) images. Test 064 illustrates a hidden digit. |
| 18–20 | [Study plan](Pilot_Plan.md), [practice cards](Practice_Cards.pdf) and [blank score sheet](Pilot_Scores.csv). See the [scorer](Tests/Pilot_Score.py) and [three-area results](Test_Methods.md#three-additional-bengaluru-areas). [Swiggy FY 2024–25, printed pp. 126–127](https://www.swiggy.com/corporate/wp-content/uploads/2025/07/Swiggy-Annual-Report-FY-2024-25.pdf#page=65) confirms periodic rider workshops only. No partnership, booking, price or outcome is claimed. |
| 21–23 | Team statements, proposed prototype demonstration and this source index. |

## Additional reporting for slides 3 and 15

- [MoRTH • Road Accidents in India 2024, para 1.3: 1,77,175 killed](https://morth.gov.in/backend/documents/uploaded/Road%20Accidents%20in%20India%20-%202024.pdf#page=34)
- [Metličar, Žula and Fijačko, Resuscitation Plus 20 (2024), 100766](https://pmc.ncbi.nlm.nih.gov/articles/PMC11415876/) · [PubMed 39309749](https://pubmed.ncbi.nlm.nih.gov/39309749/). Two Slovenian medical dispatchers logged 1,270 calls over two months. Of 905 eligible calls, 84 came from callers away from the scene (84 ÷ 905 = 9.28%, rounded to 9.3%). This measures caller separation across medical calls. It gives no estimate of Indian road crashes, stacked-road confusion, dispatch errors or the likely benefit of SayWhere.
- [Deccan Herald • Karnataka 108 fills in the caller's location](https://www.deccanherald.com/amp/story/india%2Fkarnataka%2Freal-time-tracking-gives-ambulance-services-faster-route-4016052)

## Source register

### Key A

[MoRTH 2024, tables 4.4 and 6.2](https://morth.gov.in/backend/documents/uploaded/Road%20Accidents%20in%20India%20-%202024.pdf#page=120)

### Key B

[Madras Christian College, 108 study table 5.7](https://hss.iitm.ac.in/ctap/wp-content/uploads/2023/01/108-Final-Report.pdf#page=90)

### Key C

[India Post DIGIPIN](https://www.indiapost.gov.in/documents/offerings/intiatives/DIGIPIN_Technical_document.pdf)

### Key D

[© OpenStreetMap contributors, ODbL](https://www.openstreetmap.org/copyright)

### Key E

[Silk Board crossing pairs](Crossings.csv)

### Key F

[Question-order results](Tests/Red_Team_Results.csv)

### Key G

[Follow-up counts](Tests/Second_Questions.csv)

### Key H

[Windows OCR results](Tests/Hard_Sign_Graded.csv)

### Key I

[Android location history constraints](https://developers.google.com/android/reference/com/google/android/gms/location/FusedLocationProviderClient)

### Key J

[ML Kit text recognition](https://developers.google.com/ml-kit/vision/text-recognition/v2/android)

### Key K

[ERSS 112](https://www.mha.gov.in/emergency-response-support-system-erss)

### Key L

[Android ELS altitude fields](https://developers.google.com/android/els/reference/http-spec)

### Key M

[Amap elevated roads](https://www.alibabacloud.com/blog/amaps-transformation-from-navigation-positioning-to-high-precision-positioning_596546)

### Key N

[PolyU multilayer positioning](https://research.polyu.edu.hk/en/publications/barometer-assisted-smartphone-localization-for-vehicle-navigation/)

### Key O

[Pilot plan](Pilot_Plan.md)

### Key P

[Question test methods](Test_Methods.md)

### Key Q

[Build plan](Build_Plan.md)

### Key R

[Cup rubric](https://iqoobuilderscup.reskilll.com/)

### Key S

[Level replay](Tests/Level_Results.csv)

### Key T

[Level algorithm](Tests/Level_Replay.py)

### Key U

[what3words](https://support.what3words.com/en/articles/1522114)

### Key V

[32 design hypotheses](Problem_Tree.md)

### Key W

[Geographic audit](Geography.md)

### Key X

[Unknown-name replay](Tests/Unknown_Names.csv)
