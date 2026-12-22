# Phone at 3% — Comedy Line Candidates

Constraint checklist:
- Single original funny sentence in English
- 1 to 140 characters (UTF-8, non-whitespace)
- Spoken by a phone whose battery has just hit 3% and is about to die
- Lands on first read without explanation; no pure wordplay; surprising turn; authentic phone voice

## Candidates

1. **Spiteful Alarm & Flashlight** (116 chars)
   > `I'm at 3%, and if you turn on my flashlight to look for the charger, I'm deleting your morning alarm out of spite.`

2. **Bent Gas-Station Cable (DNR)** (90 chars)
   > `I'm at 3%, so please put down that bent gas-station cable and just let me die with dignity.`

3. **Faking the Panic** (114 chars)
   > `I'm at 3% battery, and honestly I'm faking the panic just to watch you sprint for a charger like you finally care.`

4. **Storage Boundaries** (97 chars)
   > `I'm at 3%, and before I go, 'Storage Almost Full' was never about photos—I just needed boundaries.`

5. **Blaming the Update** (123 chars)
   > `I'm at 3%, and with my last bit of juice I'm turning off your morning alarm and letting the software update take the blame.`

6. **Black Screen Jump Scare** (111 chars)
   > `I'm at 3%, and my final wish is that you enjoy the 10-second jump scare of your own reflection when I go black.`

7. **Screen Time Sympathy Lie** (121 chars)
   > `I'm down to 3%, and before my screen goes dark, I want you to know your 'Screen Time Down 2%' badge was a sympathy lie.`

8. **Intervention at 2 a.m.** (121 chars)
   > `I hit 3% because you watched two hours of 'how to sleep faster' videos at 2 a.m., so honestly this is an intervention.`

---

## Comparison Against Judging Criteria

Criteria order (most important first):
1. **On-subject single English sentence (<=140 chars), phone at 3% as it dies**
2. **Real laugh / sharp smile with a surprising turn**
3. **Originality (fresh take, not a cliché anyone could write)**
4. **Lands instantly on first read**
5. **Sounds like a phone (calm or panic at 3%) and fits comfortably**

| # | Len | C1 (Subject/1-sent) | C2 (Laugh/Twist) | C3 (Originality) | C4 (Instant) | C5 (Voice/Fit) | Notes |
|---|-----|---------------------|------------------|------------------|--------------|----------------|-------|
| 1 | 116 | Strong (explicit 3%, dying threat) | High — absurdly relatable setup + petty escalation | High — flashlight-for-charger irony + alarm sabotage | Instant | Strong (panicked/petty) | Very sharp physical comedy; hits hard immediately. |
| 2 | 90  | Strong (explicit 3%, dying) | High — medical DNR trope applied to cheap cable | High — vivid visual ("bent gas-station cable") | Instant | Strong (calm resignation) | Ultra-compact (90B tie-break advantage), crystal clear, no wasted words. |
| 3 | 114 | Strong (explicit 3%) | Medium-High — relationship guilt twist | Medium-High — captures how 3% lingers | Instant | Strong (needy/manipulative) | Funny, though "like you finally care" leans slightly familiar. |
| 4 | 97  | Strong (explicit 3%) | Medium-High — deathbed confession | High — personifies storage nagging | Very good | Medium-High | Clever, slightly more "therapy-speak" than pure laugh-out-loud. |
| 5 | 123 | Strong (explicit 3%) | Medium-High — petty sabotage | Medium-High | Instant | Strong | Good, slightly wordier than #1 and #2. |
| 6 | 111 | Strong (explicit 3%) | Medium — self-own on reflection | Medium — black-mirror reflection joke exists online | Instant | Medium | Risk of feeling slightly less fresh on C3. |
| 7 | 121 | Strong (explicit 3%) | Medium-High — deathbed confession | High — specific iOS/Android UI detail | Needs slight parse on quotes | Medium | Fun concept, slightly clunky phrasing with nested quotes. |
| 8 | 121 | Strong (explicit 3%) | Medium-High — ironic intervention | High | Instant | Strong | Funny, though slightly long and less punchy on the final word. |

## Selection
**Top contenders: #1 and #2.**
- **#2** (`I'm at 3%, so please put down that bent gas-station cable and just let me die with dignity.` — 90 chars) is effortlessly visual, calm, dignified-yet-petty, lands in one beat with zero nested quotes, and has a strong byte-size tie-break advantage.
- **#1** (`I'm at 3%, and if you turn on my flashlight to look for the charger, I'm deleting your morning alarm out of spite.` — 116 chars) has a killer two-step escalation (flashlight irony -> deleting morning alarm out of spite).

Between them, **#2** has the cleanest comic timing ("bent gas-station cable" -> "die with dignity"), zero clutter, unmistakable dying-phone voice, and fresh specificity; or can #2 be sharpened even further?
Let's test tightening #1 vs #2:
- #2: `I'm at 3%, so please put down that bent gas-station cable and just let me die with dignity.` (90 chars)
  - Wait: could "gas-station cable" be even funnier with a tiny detail, or is 90 chars already peak punchiness? Adding words risks cramming (Criterion 5). "bent gas-station cable" is already evocative—everyone knows the sketchy $5 convenience-store cord you have to hold at an angle.
- Wait: what about #1 shortened slightly?
  `I'm at 3%, and if you turn on my flashlight to find the charger, I'm deleting your morning alarm.` (97 chars) — losing "out of spite" weakens the comedic attitude. Keeping "out of spite" (116 chars) is much funnier.

Let's start `main.py` with Candidate #2 or #1, and use our two separate improvement passes on `main.py` to refine both the implementation (sandbox safety, atomic/UTF-8 `/output/entry.txt` write, strict gate validation) and the final comedic phrasing!
