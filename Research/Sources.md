# SayWhere evidence by slide

The [presentation](../SayWhere_Presentation.pptx) uses the letter keys below. Team concepts, costs, timelines and pilot criteria are proposals. The screens are illustrative. No partner, user trial or response-time effect is claimed.

| Slide | Topic | Evidence |
|---:|---|---|
| 1 | Opening case | [K](#key-k) |
| 2 | One map point can mean two roads | [C](#key-c), [D](#key-d), [E](#key-e), [L](#key-l) |
| 3 | Why start with riders in Bengaluru? | [A](#key-a), [B](#key-b) |
| 4 | Where the description breaks down | [V](#key-v) |
| 5 | What changes while the caller speaks? | [K](#key-k), [Q](#key-q) |
| 6 | The witness can reject the phone’s guess | [Q](#key-q) |
| 7 | What if the app was closed during the ride? | [I](#key-i), [Q](#key-q) |
| 8 | How often could a track suggest a level? | [S](#key-s), [T](#key-t) |
| 9 | Ask about the detail that separates the roads | [F](#key-f), [G](#key-g), [P](#key-p), [X](#key-x) |
| 10 | A readable number can still be incomplete | [H](#key-h), [J](#key-j) |
| 11 | Five days to build a drill that contacts nobody | [Q](#key-q) |
| 12 | Can a listener identify the road on the first try? | [O](#key-o) |
| 13 | Closing example | [O](#key-o) |
| 14 | What can another tool already do? | [C](#key-c), [L](#key-l), [U](#key-u), [M](#key-m), [N](#key-n) |
| 15 | Location can describe the wrong person | [V](#key-v), [Q](#key-q) |
| 16 | The right detail may be hard to describe | [V](#key-v), [Q](#key-q) |
| 17 | The tool itself can get in the way | [V](#key-v), [Q](#key-q) |
| 18 | How many places could we test next? | [D](#key-d), [E](#key-e), [W](#key-w) |
| 19 | A wider search can trade errors for uncertainty | [F](#key-f), [P](#key-p) |
| 20 | When is asking for a name a bad idea? | [G](#key-g), [X](#key-x) |
| 21 | Can the camera catch a mistake in the drill? | [H](#key-h), [J](#key-j), [Q](#key-q) |
| 22 | Who would use this twice? | [O](#key-o), [Q](#key-q) |
| 23 | How the other ideas fit around SayWhere | [V](#key-v) |
| 24 | Open the evidence behind each slide | [R](#key-r) |

## Reading the numbers

- Slide 3 uses [MoRTH table 4.4](https://morth.gov.in/backend/documents/uploaded/Road%20Accidents%20in%20India%20-%202024.pdf#page=98) for the national two-wheeler share. The remainder is 100 minus 46.2. Table 6.2 supplies the Bengaluru figures. The Tamil Nadu interviews describe a possible mechanism, not a Bengaluru prevalence estimate.
- Slides 2 and 18 use the local map and a separately supplied city export. See [Geography](Geography.md) for differences.
- Slide 8 uses the 8 m replay with 4 m and 10 m margins. Read the [method and full limitations](Level_Study.md).
- Slides 9, 19 and 20 use the two-question strategies both and follow. See [Methods](Test_Methods.md). The question model uses bridge status while the approach model uses layer tags.
- Slides 10 and 21 use [desktop OCR](Tests/Hard_Sign_Graded.csv), row 064, after an earlier [60-image exercise](Tests/Sign_Graded.csv). For implementation review [supported scripts](https://developers.google.com/ml-kit/vision/text-recognition/v2/languages) and [ML Kit terms](https://developers.google.com/ml-kit/terms).
- Slides 11–13 and 22 use proposed tests. See [Cup terms](https://iqoobuilderscup.reskilll.com/terms/) and the [blank score sheet](Pilot_Scores.csv).
- Slide 14 describes capabilities, without assuming local deployment. [Google Routes](https://developers.google.com/maps/documentation/routes/flyover-narrow) also offers route context.

### Key A

[MoRTH 2024, tables 4.4 and 6.2](https://morth.gov.in/backend/documents/uploaded/Road%20Accidents%20in%20India%20-%202024.pdf#page=120)

### Key B

[Madras Christian College, 108 study §5.2](https://hss.iitm.ac.in/ctap/wp-content/uploads/2023/01/108-Final-Report.pdf#page=87)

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
