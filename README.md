# Vibration Trend Classification and Onset Estimation

[![make.fun](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)
[![reward](https://make.fun/badge/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08/ayangg88/vibration-trend-classification-v2/reward.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)

Compact Python 3.13 (stdlib only) entry for the make.fun bounty
"Vibration Trend Classification and Onset Estimation" — one JSON line in,
one JSON line out (`label` + `onset_time`).

## How it works

Work in log10(values). A floor cut separates inactive (low) readings from
active ones; rules A/B (too few active readings, or active span under 14
days) give `insufficient_data`. Glitches (isolated >0.35 dex jumps from both
neighbours) are dropped, noise sigma comes from MAD of short-lag diffs, and
a median level curve (grid step max(2, span/400), ±14-day windows) is built.
The departure is the first grid point where the curve clears
`base + delta` (delta from sigma and curve wobble) and stays up, with guards
against restart transients, returns to an earlier level, and oscillation.
Base is refined in two stages before the departure. If the curve finds
nothing, a short elevated reading run is tried as a spike; a short elevated
tail at the very end is rule C (`insufficient_data`). The onset is the
bracket between the first confirmed elevated reading and the previous clean
reading, back-extrapolated for gradual rises by a least-squares line fit
over the first 15 days of the rise (bounded to the bracket). Shape is read
off the post-departure curve: recovered to near base is `spike_recovery`,
still climbing is `sustained_rise`, otherwise `step_stable`.

## Run

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Deterministic, no dependencies, ~0.25 s on a 30,000-point case.

Referral code: `ye9vf8mj`
