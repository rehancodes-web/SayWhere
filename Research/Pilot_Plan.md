# SayWhere • Proposed rider induction pilot

**Question.** Can a listener identify the incident road from the first description, with fewer follow-ups and no delay before the simulated call?

Use ten consenting adults as witnesses. Assign a fresh listener to each witness. Rotate three fictional scenes across the three methods in [Pilot_Scores.csv](Pilot_Scores.csv). Keep the listener blind to the method, source diagram and correct answer. Do not use real emergency numbers, personal information, traffic exposure or patient images. All simulated call controls are inert, and the app opens on "Training simulation. No one will be contacted."

## Materials and masking

Print only pages 1–5 of [the practice cards](Practice_Cards.pdf) single-sided for the initial pilot. Reserve pages 6–8 for a separate assessment. Give the witness only their current scene. Keep the diagram identical across methods. Cut page 5 into three slips. A listener gets the relevant slip plus the caller pin (the caller road from the facilitator table) every time, never the answer key. Use a partition so the listener cannot see the method. Do not record names, speech or video. Assign one listener per witness across three runs and withhold feedback until the end. Record any disclosure of the method.

- A. **Pin only**. The witness explains the scene unaided. No printed prompts.
- B. **Paper**. Add page 4, a fixed level-then-name script and a sentence with blanks.
- C. **SayWhere**. Add the proposed adaptive prompts and editable sentence from the same information. Keep scanning, speech coaching and live sensor suggestions off. Run only after the drill is built. A facilitator reading from a card cannot count as an app result.

All three start with the same inert contact control. Reveal the diagram, start the timer, and record the first press. Then ask for the initial description. Record the listener's first choice before allowing any clarifying questions. The witness may end the task at any time.

## Facilitator key

| Scene | Caller | Incident | Other choice | Landmark |
|---|---|---|---|---|
| X | Lake Flyover | Depot Road below | Lake Service Road | Gate 4 |
| Y | Garden Flyover | Market Ramp above | Canal Road | Pillar 7 |
| Z | Station Link | Station Link as well | River Road or Park Road | Exit 2 |

Scene Y forces a distinction between two elevated roads. Z prevents the shortcut of always picking a different road. For the mapping rule, group ground roads together and both elevated layers together. Give “unknown” the same prominence in each arm. The exercise tests the entire workflow. It cannot identify the effect of question order alone.

## Scoring before any data collection

Use the [30 blank rows](Pilot_Scores.csv) in assigned order. Each witness gets each method and each scene once. Include all six possible method orders. Each method appears three or four times in each position and each scene. No real calls or participants have been used.

- Log times in seconds since scene reveal. Count the first choice as correct only if it matches the key and the initial report describes that road unambiguously. Record correct, wrong, unknown or incomplete. Retain stopped attempts in the denominator. Count each asserted false or unsupported detail separately, including invented directions.
- Record tool prompts, listener follow-ups and reason for a stop. Report counts by scene, the paired wins and losses per witness, median start and completion times plus individual delays. Never fill a missing time with zero.
- Advance only if SayWhere produces at least two more correct initial reports out of ten than paper, no additional wrong details, no later median mock contact, and no safety stop. Report the pin comparison too. Treat any missing safety timing as inconclusive. Review individual delays before continuing. If paper ties or wins, keep paper. These are team design criteria. Ten pairs cannot establish a population effect.
- Stop for any outgoing action, required task before mock contact, or unconfirmed detail inserted as fact. A follow-up with unfamiliar roads and another with no tool after two weeks should test familiarity and recall separately.
- Evaluate the camera in a separate, counterbalanced sign exercise under the [build plan](Build_Plan.md). Avoid changing multiple features during the primary trial.

## Recording and checking decisions

Use an observer alongside the listener. The observer records the listener’s first choice and whether the initial words uniquely support that choice, before seeing the key for scoring. Do not record audio. In scene X, “below the flyover” leaves two possible ground roads. A guess of Depot Road is still wrong unless the report resolves it. In Z, “the incident is on my road” is sufficient if the supplied caller pin identifies Station Link.

Keep the blank schedule in the repository. Use a private copy for any future exercise. Never commit participant results.

| Column | Allowed entry |
|---|---|
| First road | Exact choice printed on the slip, or `unknown` or `incomplete` |
| Words support choice | `yes` only if the first description uniquely identifies that choice. Otherwise `no`. |
| First outcome | `correct` only for the supported key. Any other named choice is `wrong`. Preserve `unknown` and `incomplete`. |
| Start seconds, Read-back seconds | Time since scene reveal to first mock contact and to end of description. No negative or imputed times. |
| Wrong details, Tool prompts, Listener follow-ups | Whole counts including zero. Count each unsupported assertion separately from the listener’s choice. |
| Method revealed | `yes` or `no`. Review any loss of masking. |
| Stop reason | Leave blank unless a stop occurred. Record only the reason category, without personal information. |

From Research, run `python Tests/Pilot_Score.py --self-test` to exercise 12 synthetic boundary cases without writing results. Run `python Tests/Pilot_Score.py path/to/private-copy.csv` for a completed pilot. The [scorer](Tests/Pilot_Score.py) checks the schedule, answer key, supported choices, missing values, stops and eligibility for a larger drill. It reports paired wins, losses and individual delayed starts. Review these even if the median passes. Missing data or broken masking prevent a pass. A stop takes priority. The sample cannot establish effectiveness at population scale.

## Does the skill transfer after two weeks?

Recruit new participants for an independent training comparison. Randomly allocate equal-duration paper or phone training. Keep the first three cases for training. After two weeks, use pages 6–8 of the practice pack only with people unfamiliar with those cases. Alternate R-first and S-first within each group. A masked listener gets a slip and the caller’s road. Keep the method and diagram hidden. No aids, coaching or feedback during the test. R requires distinguishing two elevated roads and S tests whether the rider can report a shared road.

Use the same first-choice criterion as the first pilot. For each group report how many completed both cases, how many got both right, unsupported details and time to first mock contact. Publish attrition separately. Compare the share getting both right among all assigned riders and among completers. Never count a missed visit as success. The 30-row scorer is only for the original pilot. A separate study would need its own roster and sample-size plan. Retention after practice would still leave real call behaviour untested.

## Proposed adoption

[Swiggy’s FY 2024–25 annual report, printed pages 126–127](https://www.swiggy.com/corporate/wp-content/uploads/2025/07/Swiggy-Annual-Report-FY-2024-25.pdf#page=65) describes periodic road-safety workshops for delivery partners. This is a precedent for training. No partner, customer, price or booking is confirmed.

Offer one five-minute exercise in a Bengaluru fleet training session. Use one minute to explain the fictional drill, two to attempt a call, one to reverse the two roles and one to review errors. Keep this separate from the longer controlled study. For a later local exercise compare a Hebbal scene with one from an area where both orders tied in the [map study](Test_Methods.md#three-additional-bengaluru-areas). Include a rider who does not know a road name.

Record trainer preparation and delivery minutes, rider time, phone setup, printing, translation and map review. Divide actual session cost by completed exercises for each method. Compare cost per rider who later gets both unseen cases right. Report an undefined cost if nobody succeeds. Require a repeat booking and an acceptable cost agreed with the trainer before expanding. If paper ties or wins, keep it. Any live use requires a separate service, privacy and safety review.
