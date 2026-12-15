# SayWhere

> “I’m on the flyover. The crash is below me.”

A witness and an injured rider can be on different roads at the same horizontal position. SayWhere is a proposed Android tool for describing the incident road to an emergency call-taker. **Call 112 first. Never wait for a scan or a location fix.** The first build is a training drill that contacts no one.

**[Download the Round 1 PowerPoint](https://github.com/rehancodes-web/SayWhere/raw/refs/heads/main/SayWhere.pptx)** · [View the evidence index](research/Sources.md) · [Read the study methods](research/Methods.md) · [Build and test plan](research/Build-Plan.md)

![SayWhere at Silk Board](assets/cover.png)

## The idea in one crossing

At Bengaluru’s Silk Board junction, the [flyover](https://www.openstreetmap.org/way/40696221) and [Outer Ring Road](https://www.openstreetmap.org/way/27555707) pass through one horizontal point. Both yield DIGIPIN 4P3-JM5-6MP8. The application would compare plausible roads, choose a clarifying question and leave doubtful details out of the witness’s description.

![The same fictional incident with and without the proposed tool](assets/comparison.png)

## What the team tested

In 720 simulated cases with an 8 m shift and a 10 m search radius, both strategies isolated the intended map segment 433 times. The adaptive strategy used a second question in 45 cases, compared with 124 for level-first. With an 18 m shift and the same radius, both produced 215 wrong single matches. That is why a suggestion must remain editable and unconfirmed details must stay out.

These are map simulations with ideal answers. The [synthetic sign tests](research/Bench/challenge-graded.csv) ran on Windows. No Android field accuracy, emergency integration, response-time reduction or lives saved is claimed.

## In the presentation

- Slides 1–14 cover the main problem, one incident, phone interaction, evidence, limitations and proposed pilot.
- Slides 15–19 connect [all 32 research questions](research/Branches.md) to possible interventions.
- Slides 20–27 cover the experiments, future workflows, safeguards and open questions.
- Slides 28–29 link the [four Round 1 criteria](https://iqoobuilderscup.reskilll.com/) to slides and primary evidence.

The PowerPoint includes speaker notes. The [pilot protocol](research/Pilot.md) uses fictional scenes and no live emergency calls.

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), licensed under ODbL 1.0. See [geographic methods](research/Geography.md) for extract dates, boundaries and assumptions.
