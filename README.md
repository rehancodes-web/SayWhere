# SayWhere

**“I’m on the flyover. The crash is below me.”**

[**Open the Round 1 PDF**](SayWhere_Presentation.pdf) · [Download the editable PowerPoint with speaker notes](https://github.com/rehancodes-web/SayWhere/raw/refs/heads/main/SayWhere_Presentation.pptx) · [Sources by slide](Research/Sources.md)

Team Code Larpers · Rehan Nadaf and Hrishikesh · iQOO Builders Cup India · Open Innovation

SayWhere is an Android concept for crash witnesses, starting with delivery riders. They practise marking the caller and crash separately. If both roads are elevated, the phone asks for a name. If a name is missing, it asks about the level. Only confirmed details enter a short report.

The phone matches a recent GPS path to offline roads when available. Camera AI cross-checks a printed sign. In drills, local speech recognition and Gemma can flag swapped caller and crash details. No cloud inference is planned. Missing model or history? Use manual fields or say unknown.

**In a real emergency, call 112 first and follow the operator.** The proposed drill contacts nobody. This submission contains screen concepts and desk research. No Android build, dispatcher integration or user-study result is claimed.

![SayWhere concept screen](Images/Cover.png)

## One point, two roads

At Bengaluru’s Silk Board junction, [Silk Board Flyover](https://www.openstreetmap.org/way/40696221) and [Outer Ring Road](https://www.openstreetmap.org/way/27555707) share DIGIPIN 4P3-JM5-6MP8 at their mapped crossing. Even the caller’s exact altitude would leave the incident road uncertain.

[Compare the same fictional incident with and without SayWhere](Images/With_And_Without_SayWhere.png)

## What the evidence changed

| Question | Desk result | Design decision |
|---|---|---|
| [Does the question rule transfer?](Research/Test_Methods.md#three-additional-bengaluru-areas) | Across 832 additional simulated cases at an 8 m shift, ideal replies saved 20 prompts, all around Hebbal. The other two areas tied. | Test a second location and unfamiliar road names before expanding. |
| [Can the track identify a layer?](Research/Level_Study.md) | At 8 m simulated shift and 4 m margin, 297 correct, 27 wrong and 396 unknown out of 720. | Start manually. Never use the caller’s level to assign the crash. |
| [Could a single match still be wrong?](Research/Tests/Radius_Check.csv) | At an 18 m simulated shift, a wider check suppressed 215 wrong matches but also lost 97 correct ones. At 25 m it still left 48 errors. | Keep uncertainty visible and require confirmation. |
| [Is adaptive order worth it?](Research/Test_Methods.md) | At 8 m shift and 10 m radius, 765 vs 844 prompts with ideal answers. When names are unknown, 891 vs 844. | Let a witness bypass names. Test the interaction against paper. |
| [Can AI verify a sign?](Research/Tests/Hard_Sign_Graded.csv) | Windows OCR accepted all 15 cropped labels as plausible fragments. | Compare a separate entry with the scan and omit disputed details. |

## Round 1 reading guide

The [23-slide presentation](SayWhere_Presentation.pdf) is the complete idea submission. Slide 9 maps the four equal criteria to the pitch.

| Criterion | Where to look |
|---|---|
| Innovation | Slides 13–15 compare two positions, [crossing-specific questions](Research/Tests/Drill_Audit.csv) and existing location systems. |
| Mobile relevance | Slides 10–12 and 16 show the phone workflow and [on-device design](Research/Build_Plan.md). |
| Feasibility | Slides 11–12 and 17 separate the five-day scope from optional models and [desk tests](Research/Test_Methods.md). |
| Real-world impact | Slides 3, 18 and 19 describe the users and [proposed study](Research/Pilot_Plan.md) with [practice cards](Research/Practice_Cards.pdf) and a [blank score sheet](Research/Pilot_Scores.csv). The [scorer](Research/Tests/Pilot_Score.py) requires a correct road supported by what the rider said. |

The [original 32 design ideas](Research/Problem_Tree.md) explain why we chose witness communication. We do not know the local rate of wrong-road reports or how this tool would affect response times.

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL 1.0. See the [geographic audit](Research/Geography.md) for coverage and assumptions.
