# SayWhere

**“I’m on the flyover. The crash is below me.”**

[**Open the Round 1 PDF**](SayWhere_Presentation.pdf) · [Download the editable PowerPoint with speaker notes](https://github.com/rehancodes-web/SayWhere/raw/refs/heads/main/SayWhere_Presentation.pptx) · [Sources by slide](Research/Sources.md)

Team Code Larpers · Rehan Nadaf and Hrishikesh · iQOO Builders Cup India · Open Innovation

SayWhere is a proposed Android training drill for riders who witness a crash at a stacked junction. The rider marks two places, checks the road and practises a short sentence a listener can act on. The phone chooses which question to ask first. Its camera can independently read a printed landmark so the rider can catch a mismatch before repeating a number.

**In a real emergency, call 112 first and follow the operator.** The proposed drill contacts nobody. This submission contains screen concepts and desk research. No Android build, dispatcher integration or user-study result is claimed.

![SayWhere concept screen](Images/Cover.png)

## One point, two roads

At Bengaluru’s Silk Board junction, [Silk Board Flyover](https://www.openstreetmap.org/way/40696221) and [Outer Ring Road](https://www.openstreetmap.org/way/27555707) share DIGIPIN 4P3-JM5-6MP8 at their mapped crossing. Even the caller’s exact altitude would leave the incident road uncertain.

![Same fictional incident, compared scene by scene](Images/With_And_Without_SayWhere.png)

## What the evidence changed

| Question | Desk result | Design decision |
|---|---|---|
| [Can the track identify a layer?](Research/Level_Study.md) | At 8 m simulated shift and 4 m margin, 297 correct, 27 wrong and 396 unknown out of 720. | Start manually. Never use the caller’s level to assign the crash. |
| [Is adaptive order worth it?](Research/Test_Methods.md) | At 8 m shift and 10 m radius, 765 vs 844 prompts with ideal answers. When names are unknown, 891 vs 844. | Let a witness bypass names. Test the interaction against paper. |
| [Can AI verify a sign?](Research/Tests/Hard_Sign_Graded.csv) | Windows OCR accepted all 15 cropped labels as plausible fragments. | Compare a separate entry with the scan and omit disputed details. |

## Read the pitch

Slides 1–13 form the live pitch. Slides 14–24 cover prior work, 20 failure modes, the map audit, sensitivity tests, AI, adoption, the original solution map and source links. The PowerPoint and PDF contain the same slides.

- **Innovation** · Slides 5, 9, 14 and 20 compare the two-location report, question order and alternatives.
- **Mobile relevance** · Slides 6–8, 10 and 21 show the manual path, optional foreground track and on-device sign check.
- **Feasibility** · Slides 8–11 and 19 accompany the [five-day plan](Research/Build_Plan.md) and [reproducible tests](Research/Tests/).
- **Real-world impact** · Slides 3, 12 and 22 lead to the [pilot protocol](Research/Pilot_Plan.md), [printable practice cards](Research/Practice_Cards.pdf) and [blank score sheet](Research/Pilot_Scores.csv).

The [original 32 design ideas](Research/Problem_Tree.md) explain why we chose witness communication. We do not know the local rate of wrong-road reports or how this tool would affect response times.

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL 1.0. See the [geographic audit](Research/Geography.md) for coverage and assumptions.
