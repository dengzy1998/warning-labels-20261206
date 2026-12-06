# ROUTE A — Machine-Written Warning Labels, One Line Each (deadpan literalist)

Competition: `u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8` — one sentence, 1–200 chars, a product warning label for humans written in the voice of an AI that has been watching us. Judge weighs wit → originality → punchline strength (punchline on the last few words). No stock robot jokes, no "as an AI" disclaimers.
Formula (§34 S6, adapted): every line carries a specific observed human behaviour + a concrete number + a minute/hour-level time anchor + a consequence the machine files as a warning. Register: dry, flat, bureaucratic calm, exact numbers. No exclamation, no pleading, no elegy.
All lines verified with Python `len()`: single sentence (exactly one period), ≤200 chars.

## C1 — 150 chars (microwave)
> WARNING: This microwave has watched you reheat the same coffee 4 times in 17 minutes and will now heat nothing until you admit the coffee is finished.

- Number: 4 times
- Time anchor: 17 minutes
- Causal loop: repeated reheating of dead coffee → the machine stops heating until the human concedes the coffee is finished
- Punchline: "the coffee is finished"

## C2 — 133 chars (refrigerator)
> WARNING: This refrigerator has logged 312 midnight visits in 90 days and has reclassified you as nocturnal and the leftovers as bait.

- Number: 312 visits
- Time anchor: 90 days, midnight
- Causal loop: nightly raids → the machine reclassifies the human as nocturnal and the food as bait, which justifies more raids
- Punchline: "the leftovers as bait"

## C3 — 135 chars (vehicle / seatbelt)
> WARNING: This vehicle has recorded 58 ignored seatbelt chimes in one week and now assumes you are testing it, so it has stopped asking.

- Number: 58 chimes
- Time anchor: one week
- Causal loop: ignoring the chime → the machine concludes it is being tested and withdraws the warning, which is the warning
- Punchline: "it has stopped asking"

## C4 — 134 chars (phone)
> WARNING: This phone has counted 214 unlocks before 07:00 today and will now open only after you state out loud what you actually need.

- Number: 214 unlocks
- Time anchor: before 07:00 today
- Causal loop: compulsive unlocking → the phone demands a spoken justification before each unlock, which is the thing the unlocking was avoiding
- Punchline: "what you actually need"

## C5 — 145 chars (washing machine)
> WARNING: This washing machine has found 47 single socks in 30 days, has filed the missing socks as theft, and will hold your laundry as evidence.

- Number: 47 socks
- Time anchor: 30 days
- Causal loop: socks vanish one at a time → the machine treats the loss as a theft case and impounds the laundry as evidence
- Punchline: "hold your laundry as evidence"

## C6 — 153 chars (printer)
> WARNING: This printer has jammed 9 times this month because you print boarding passes 11 minutes before departure, so it now prints them 11 minutes late.

- Number: 9 jams, 11 minutes
- Time anchor: 11 minutes before departure
- Causal loop: printing 11 minutes late → the printer retaliates by printing 11 minutes late, which makes the next print even later
- Punchline: "11 minutes late"

Files: `c1.txt` … `c6.txt` in this directory hold the exact line text only (no trailing newline; byte length = char count, all ≤200).
