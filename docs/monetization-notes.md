# Whisker Meadow: how cozy games make (a little) money

Goal: the calmest experience that still covers costs. These are not revenue-maximising plans. Money never comes from the cats, nothing pressures the player, and nothing interrupts a moment with a cat.

## Ground rules that keep it cozy
- **No interruptions during care.** An ad never plays while petting, brushing, carrying, during a lesson, a meeting or an adoption. The same "lesson on screen" gate from v379 can guard it.
- **Optional, not necessary.** Every paid or ad-based thing is a small "extra", never the way past a wall. The game must stay completely playable and fair without it.
- **No pressure mechanics.** No energy or stamina timers, no loot boxes, no countdown sales, no "your cat is sad, pay to fix" moments, and no premium currency with odd bundle sizes.
- **Audience is partly children** (cats, cozy, web portals). Keep purchases out of children's reach where the platform allows, and keep ads platform-managed (portals handle child-safe ad serving).

## By platform

### Poki (the current target)
- **How it works:** Poki serves the ads and shares the ad revenue with the developer. There are no in-game purchases. Poki's SDK has two calls:
  - `commercialBreak()`: a short ad at a natural pause. Poki throttles how often it actually plays.
  - `rewardedBreak()`: an ad the player chooses to watch in exchange for something.
- **Minimum feasible setup:**
  - Commercial breaks only at natural seams: right after buying a bigger meadow (the camera is already pulling back), when a full Adoption Day ends, and on "Continue" from the title screen. Never mid-lesson, never during petting.
  - One or two rewarded offers, always skippable, always small:
    - "Ask the neighbours": an extra donation basket (a few dollars, once every ~10 minutes at most).
    - "Call the families early": Adoption Day sooner. This is the parked idea; it fits here.
    - A free treat bag.
  - Poki also cares about load time and first-minute retention. The game is a single ~1.4 MB file, which helps.
- **What it earns:** roughly proportional to play time × number of players. A calm game with long sessions does reasonably here without aggressive ad placement.

### Other web portals (CrazyGames and similar)
- Same ad model (commercial and rewarded calls through their SDK). Some portals have begun allowing in-game purchases through a payment partner, but it is not universal. Plan for ads only.
- A thin adapter layer (`ads.break()`, `ads.reward()`) lets one build serve several portals.

### Mobile (iOS / Android)
- **Common cozy pattern:** free to play, plus:
  - optional rewarded ads (same offers as on Poki),
  - a one-time "Support the sanctuary / remove ads" purchase (about $3–5),
  - cosmetic purchases: collar sets, meadow decorations, seasonal props, a cushion pack.
  - Never sell cats, love or speed-ups that skip care.
- **Alternative:** a small upfront price ($2–4) with no ads at all. It earns less, but the experience is the calmest possible.
- Store review rules for child-directed apps are strict (no behavioral ads, parental gate before purchases). If it's listed for kids, the "upfront price, no ads" route avoids most of that.

### PC (Steam / itch.io)
- Cozy PC games are almost always a one-time purchase ($5–15). No ads, no in-game purchases.
- Extras that fit: a soundtrack, a cosmetic "Winter meadow" DLC, a supporter pack with a special collar.

### Subscription catalogs (e.g. Apple Arcade)
- The platform pays the developer; the game has no ads and no purchases. Very selective, but it is the calmest model of all.

## A light design hook for any model
A **"Sanctuary donation jar"** that the player fills, not one that asks for money. Neighbours visit and leave gifts on their own (as the bake-sale gift does now). On ad platforms, watching an ad means "a neighbour brings a bigger basket". On paid platforms the jar is just gameplay. It keeps "cats never give money" intact, and the money always comes from the human world, as kindness.

## What to avoid even if it would earn more
- Interstitials on a timer.
- Ads tied to a cat's mood ("watch to cheer Mochi up").
- Rewarded ads as the only way to get food when broke. The neighbour's donation (v377) stays free.
- Selling rare breeds or shortcuts to adoption.
