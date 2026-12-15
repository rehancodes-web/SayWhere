# SayWhere

> “I’m on the flyover. The crash is below me.”

Every emergency location in India is a flat dot on a map, so a witness on a flyover and an injured rider on the road below can share the same point. SayWhere is a proposed Android tool that works out which level of road the phone is on from its own sensors (path history, and air pressure where the phone has a barometer), then helps the witness tell the call-taker which road the crash is on. **Call 112 first. Never wait for a scan or a location fix.** The first build is a training drill that contacts no one.

**[Download the Round 1 PowerPoint](https://github.com/rehancodes-web/SayWhere/raw/refs/heads/main/SayWhere_Presentation.pptx)** · [View the evidence index](Research/Sources.md) · [Read the study methods](Research/Test_Methods.md) · [Build and test plan](Research/Build_Plan.md)

![SayWhere at Silk Board](Images/Cover.png)

## The idea in one crossing

At Bengaluru’s Silk Board junction, the [flyover](https://www.openstreetmap.org/way/40696221) and [Outer Ring Road](https://www.openstreetmap.org/way/27555707) pass through one horizontal point. Both yield DIGIPIN 4P3-JM5-6MP8. The application would compare plausible roads, choose a clarifying question and leave doubtful details out of the witness’s description.

![Silk Board Flyover over Outer Ring Road](Images/Silk_Board_Map.png)

## What the team tested

In 720 simulated cases with an 8 m shift and a 10 m search radius, both strategies isolated the intended map segment 433 times. The adaptive strategy used a second question in 45 cases, compared with 124 for level-first. With an 18 m shift and the same radius, both produced 215 wrong single matches. That is why a suggestion must remain editable and unconfirmed details must stay out.

These are map simulations with ideal answers. The [synthetic sign tests](Research/Tests/Hard_Sign_Graded.csv) ran on Windows. No Android field accuracy, emergency integration, response-time reduction or lives saved is claimed.

## In the presentation

13 slides, also as a [PDF](SayWhere_Presentation.pdf). Each slide is tagged with the Round 1 criterion it answers.

- Slides 1–5: the problem at Silk Board, how big it is and why it matters now.
- Slides 6–9: how a witness uses SayWhere, what's new, why it needs a phone and how it compares.
- Slides 10–13: the 5-day build plan, the pilot, the questions we expect and the ask.

The PowerPoint includes speaker notes. The [pilot protocol](Research/Pilot_Plan.md) uses fictional scenes and no live emergency calls.

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), licensed under ODbL 1.0. See [geographic methods](Research/Geography.md) for extract dates, boundaries and assumptions.
