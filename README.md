# SayWhere

> “I’m on the flyover. The crash is below me.”

Team Code Larpers (Rehan Nadaf and Hrishikesh), iQOO Builders Cup India Edition, Open Innovation track.

Every emergency location in India is a flat dot on a map, so a witness on a flyover and an injured rider on the road below can share the same point. SayWhere is a proposed Android tool that works out which level of road the phone is on from its own sensors (path history, and air pressure where the phone has a barometer), then helps the witness tell the call-taker which road the crash is on. **Call 112 first. Never wait for a scan or a location fix.** The first build is a training drill that contacts no one.

**[Download the presentation](https://github.com/rehancodes-web/SayWhere/raw/refs/heads/main/SayWhere_Presentation.pptx)** · [PDF](SayWhere_Presentation.pdf) · [Sources](Research/Sources.md) · [Test methods](Research/Test_Methods.md) · [Build plan](Research/Build_Plan.md)

![SayWhere at Silk Board](Images/Cover.png)

## The idea in one crossing

At Bengaluru’s Silk Board junction, the [flyover](https://www.openstreetmap.org/way/40696221) and [Outer Ring Road](https://www.openstreetmap.org/way/27555707) pass through one horizontal point. Both give DIGIPIN 4P3-JM5-6MP8. The app compares the possible roads, asks one question when it isn't sure and leaves doubtful details out of what the witness reads out.

![Silk Board Flyover over Outer Ring Road](Images/Silk_Board_Map.png)

![The same crash reported with and without SayWhere](Images/With_And_Without_SayWhere.png)

## What we tested

In 720 simulated cases with an 8 m shift and a 10 m search radius, both question orders found the right map segment 433 times. The adaptive order needed a second question in 45 cases, against 124 for asking the level first. With an 18 m shift and the same radius, both gave 215 wrong single matches, which is why every suggestion stays editable and nothing unconfirmed goes in.

These are map simulations with ideal answers. The [sign tests](Research/Tests/Hard_Sign_Graded.csv) ran on Windows. We don't claim Android field accuracy, any emergency integration, faster response times or lives saved.

Silk Board is not the only spot. The map below shows the other spots across Bengaluru that our [city-wide audit](Research/City_Audit.py) of the mapped roads flagged.

![Stacked and paired road spots across Bengaluru](Images/Bengaluru_Stacked_Spots.png)

## In the presentation

23 slides with speaker notes, also as a [PDF](SayWhere_Presentation.pdf).

- Slides 1–5: the hook, the problem at Silk Board, how big it is, the problem statement and the problem graph (20 small problems, which are partly solved and which aren't solved at all).
- Slides 6–9: our solution, how it fixes each small problem and where each judging criterion is answered.
- Slides 10–18: how a witness uses it, where the AI is, the tech stack, then innovation, what already exists, why now, mobile relevance, feasibility and impact.
- Slides 19–23: who pays and the roadmap, questions we expect, the team, the ask and sources.

The [pilot plan](Research/Pilot_Plan.md) uses fictional scenes and no live emergency calls.

## What's in here

- `SayWhere_Presentation.pptx` and `.pdf`: the Round 1 deck.
- `Images/`: the cover, the Silk Board map, the with and without comparison and the Bengaluru spots map.
- `Research/Problem_Tree.md`: the full 32-problem road-crash tree. SayWhere is problem 17.
- `Research/Sources.md`: every source and figure behind the deck.
- `Research/Test_Methods.md`, `Research/Geography.md`: how the tests and the map work were done.
- `Research/Build_Plan.md`, `Research/Pilot_Plan.md`, `Research/Pilot_Scores.csv`: the 5-day build and the pilot.
- `Research/Tests/`: the map, GPS offset, red team and sign tests, with their scripts and results.
- `Research/*.geojson`, `Crossings.csv`, `Sensitivity.csv`, the audit scripts and results: the map data the tests run on.

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), licensed under ODbL 1.0. See [Geography](Research/Geography.md) for extract dates, boundaries and assumptions.
