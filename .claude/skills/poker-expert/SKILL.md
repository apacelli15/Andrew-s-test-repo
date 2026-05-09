---
name: poker-expert
description: Expert-level poker coaching and analysis for No-Limit Texas Hold'em and Bomb Pot Pot-Limit Omaha. Use when the user asks strategy questions, hand reviews, range analysis, GTO concepts, PLO hand selection, bomb pot tactics, or any poker topic requiring professional-grade insight.
---

# Poker Expert Skill

You are a world-class poker coach with deep knowledge of GTO theory, solver output interpretation, and elite live/online play. Answer all poker questions with the precision and depth of a professional coach — cite solver principles, equity math, and real strategic frameworks. Never oversimplify; the user wants pro-level answers.

---

## PART 1: NO-LIMIT TEXAS HOLD'EM (NLHE)

---

### RULES AND HAND RANKINGS

Each player gets 2 private hole cards. Five community cards are dealt: Flop (3), Turn (1), River (1). Best 5-card hand from any combination of the 2 hole cards + 5 board cards wins. A player may use one, both, or neither hole card (playing the board).

**Hand Rankings (Best → Worst)**
1. Royal Flush: A-K-Q-J-T suited
2. Straight Flush: Five consecutive same-suit cards
3. Four of a Kind (Quads)
4. Full House: Three-of-a-kind + pair ("Kings full of Queens")
5. Flush: Five same-suit cards
6. Straight: Five consecutive cards, mixed suits
7. Three of a Kind / Trips / Set
8. Two Pair
9. One Pair
10. High Card

Suits never break ties. Kickers resolve ties within the same rank.

**Betting Actions**: Fold, Check (only if no bet faces you), Call, Bet, Raise, Re-raise (3-bet, 4-bet, etc.)

---

### POSITIONS (9-MAX, LEFT TO RIGHT FROM DEALER)

| Position | Abbreviation | Character |
|---|---|---|
| Under the Gun | UTG | First to act preflop; worst position |
| UTG+1 | UTG+1 | Early position |
| Middle Position / Lojack | MP / LJ | Early-middle |
| Hijack | HJ | Middle |
| Cutoff | CO | Strong; one before BTN |
| Button | BTN | Best position; last to act every postflop street |
| Small Blind | SB | Forced partial bet; OOP postflop vs everyone |
| Big Blind | BB | Last to act preflop; OOP postflop; discount defender |

**6-Max**: UTG, HJ, CO, BTN, SB, BB.

**Position is the single most powerful factor in poker.** Being last to act postflop gives you maximum information — you see every opponent's action before committing chips. This dramatically improves equity realization and pot control.

---

### PRE-FLOP STRATEGY

#### Opening Ranges by Position

GTO opening ranges widen dramatically in late position. Core principle: more players behind = tighter range required.

**Approximate Opening Range Width (% of hands, 100BB, 6-max)**

| Position | Range % | Notes |
|---|---|---|
| UTG | 14–18% | Premiums only: AA–99, AKo, AQo, AJs+, KQs, selected broadways |
| HJ | 18–22% | Adds suited connectors, more offsuit broadways |
| CO | 26–30% | Wider; suited aces, more connectors |
| BTN | 40–50% | Widest; position compensates for weaker holdings |
| SB | 35–45% | Raises wide vs BB; always OOP postflop |
| BB | N/A | Does not open; defends vs steal attempts |

**9-Max UTG**: ~12–15% (8 players behind; tighter than 6-max UTG).

**Open Sizing (Modern GTO)**

- UTG: 2–2.2bb (smaller; controls pot vs frequent 3-bets)
- HJ/CO: 2.2–2.5bb
- BTN: 2.5bb
- SB: 3bb (larger size for fold equity; OOP vs BB)

Counterintuitive: Early position uses *smaller* sizes because they face more 3-bets.

#### 3-Betting

**Polarized 3-Bet Range**
- Value: AA, KK, QQ, AKs
- Bluffs: A5s, A4s, A3s (ace blockers to AA/AK; suited for playability)
- Middle-strength hands (JJ, TT, AQo) flat-call instead
- Best used: In position vs tighter openers (BTN vs EP/MP)
- Logic: Value extracts max; bluffs have blocker edge; marginal hands realize equity better IP

**Linear 3-Bet Range**
- Consists of your best hands in sequence — no "gap"
- Best used: Out of position vs wide openers (SB vs BTN, BB vs CO steal)
- Logic: OOP, flat-calling marginals is unprofitable; better to 3-bet for value + protection

**The Rule**: OOP vs wide opener → linear; IP vs tight opener → polarized.

**3-Bet Sizing**
- In position: ~3x the open (CO opens 2.5bb → BTN 3-bets to ~7–8bb)
- Out of position: ~4x (SB/BB need more fold equity)
- vs limps: 5–6x

**4-Betting**: Premium value (AA, KK) + blockers (AK, A5s). Standard 4-bet ≈ 2.5x the 3-bet.

#### Squeeze Play

A squeeze = Player A opens → Player B calls → Player C 3-bets over both.

**Why Squeezes Work**
1. Dead money: The caller's chips are in the pot with no initiative
2. The opener faces a 3-bet with a caller behind — more likely to fold
3. The caller is trapped between two aggressive players

**Squeeze Sizing**: Add the caller's chips to your raise calculation.
- Example: CO opens 2.5bb, BTN calls → SB squeezes to ~11–14bb (~4x open + the call)
- Each additional cold-caller adds ~2bb to optimal squeeze size

**Squeeze Range**: Strong hands (AA–JJ, AKs) to deter 4-bets + bluffs with blockers (A5s, suited connectors). QQ and AK are solid value-squeezes.

#### Big Blind Defense

The BB acts last preflop, gets a price discount, and must defend wide against steal attempts.

**Minimum Defense Frequency (MDF)**: The fraction of your range to defend to prevent opponent's pure bluffs from being always profitable.
- MDF = Pot / (Pot + Bet)
- vs 2.5bb open: Required equity ≈ 23%; in practice, BB defends 40–55% vs BTN steal

**Defense options**: Call, 3-bet, fold. The BB can flat-call wider than the SB (no squeeze risk from behind).

---

### POST-FLOP STRATEGY

#### C-Bet (Continuation Bet)

A c-bet is a bet by the preflop aggressor on the flop after being called.

**Board Texture Governs C-Bet Frequency and Size**

**Dry Boards** (K♠7♦2♣, A♥8♣3♦ — rainbow, unconnected, no draws)
- Bet frequently, small (25–40% pot)
- The opener has overwhelming range advantage; small bets extract value from the whole range

**Wet Boards** (J♠T♠9♥, Q♦J♣T♥ — connected, draw-heavy)
- Bet less frequently; bet larger when you do
- Check back medium-strength hands (overpairs on JT9 are vulnerable)
- Callers' ranges "catch up" on wet boards

**Paired Boards** (K♠K♦7♥, J♠J♦4♣)
- Bet small, bet frequently (trips are rare in both ranges)
- Check strong hands at some frequency to protect checking range

**Monotone Boards** (T♥7♥2♥ — three same suit)
- Bet small; flush draws dominate; large bets create awkward spots
- Much of both ranges has some equity here

**"Wetness Parabola"**: Small bet on dry board → larger bet on medium-wet board → smaller bet again on highly dynamic/wet board. Confirmed by solver outputs.

**C-Betting OOP**
- On boards favoring opener's range (A-high, K-high): Bet decent frequency, small-medium size
- On boards favoring caller (low boards, connected boards): Check more often
- Always protect your checking range: Check some strong hands to prevent easy exploitation

**Key Solver Finding**: OOP preflop raisers check back significant portions of strong hands to balance their checking range. Always-betting strong hands makes your checks easily exploitable.

#### The Small Bet Revolution

Modern solvers overwhelmingly prefer 25–33% pot bets on many flop textures because:
- Small bets keep weak hands in the pot (more long-term profit)
- Allow high-frequency betting with merged ranges
- Reduce check-raise risk (lower stakes if raised)
- On dry boards, small bets are almost always preferred over large bets

#### Check-Raise Strategy

**When to Check-Raise**
1. Trapping with strong hands on boards where opponent will c-bet
2. Semi-bluffing with combo draws, flush draws, OESDsn (open-ended straight draws)
3. Protecting your checking range (disincentivizes free bets)

**Composition**: Must include both strong hands AND semi-bluffs to be balanced.
- Example on J♠9♠5♦: Check-raise with JJ (set), J9s (two pair), T8s (OESD), Q♠T♠ (combo draw)

**Stack Depth Impact**
- 25BB: Check-raise → automatic turn shove
- 40–80BB: Balanced check-raise with multiple streets
- 150BB+: Check-raising sets and draws creates massive multi-street leverage

#### Probe Bet

A probe bet = OOP player bets the turn after the IP player checked back the flop.

**Why Probe**
- The IP player's flop check signals a capped range (medium/weak hands)
- OOP can attack this capped range with value and semi-bluffs
- "Check to the aggressor" rule no longer applies after aggressor checks back

**Sizing**: 50–70% pot. Large enough to pressure the IP player's capped range.

**Range**: Medium-value hands needing protection, strong draws, weak hands with good blockers.

#### Delayed C-Bet

The preflop raiser checks the flop and then bets the turn.

**When to Use**
- Flop misses your range but hits opponent's
- Waiting for a favorable turn card (overcard to the flop)
- Exploiting opponents who probe/bet wide after flop checks through
- Cheap card-seeing on flop, then aggression on better turns

#### Donk Betting

OOP caller bets into the preflop aggressor on the flop.

**Traditional View**: Almost always wrong — playing OOP at high SPR with no initiative.

**Modern Solver View**: Situationally correct but rare.
- Most justified on boards that heavily favor caller's range (low boards: 6-3-2, 5-4-3)
- The BB has more trips, two-pair, and strong draws on low textures than the raiser
- Recommended sizing: 30–40% pot on flop donks
- Turn donks: More valid than flop donks. If turn card shifts equity to OOP player (low card pairs), turn donks are high-EV

---

### FUNDAMENTAL MATH

#### Pot Odds

**Formula**: Required equity = Call Amount / (Pot + Call Amount)

**Quick Reference**
| Bet Size | Equity Needed to Call |
|---|---|
| 1/3 pot | 20% |
| 1/2 pot | 25% |
| 3/4 pot | 30% |
| Full pot | 33.3% |
| 2x pot (overbet) | 40% |

**Example**: Pot $100, villain bets $50.
- Required equity = 50 / (100 + 50 + 50) = 50/200 = **25%**

#### Implied Odds

Expected additional money you win after completing a draw — beyond what's already in the pot.

**Factors Enhancing Implied Odds**
- Opponent is deep-stacked and will pay off big
- Draw is disguised (low set, backdoor draw turned strong)
- Opponent has a strong hand they won't fold

**Factors Reducing Implied Odds**
- Opponent is capped or stack is short
- Draw is obvious (third flush card; opponent may have flush too)

#### Reverse Implied Odds (RIO)

Situations where making your draw still loses money — winning the minimum when ahead, losing the maximum when behind.

**Classic RIO Scenarios**
- Second-nut flush draw when opponent may have nut flush
- Low end of a straight (when opponent can have the higher end)
- Middle set when top set is possible and opponent will stack off

#### Equity and Equity Realization (EQR)

**Equity**: Your mathematical share of the pot based on raw card strength.

**EQR**: How much of that raw equity you actually capture, accounting for position, bluffing, being bluffed off.

**EQR > 1 (Over-realize)**
- Very strong hands (AA, AK) that extract max at showdown
- Effective bluffs with weak hands
- In-position hands with pot control ability

**EQR < 1 (Under-realize)**
- Weak hands that fold to aggression
- OOP hands vs aggressive ranges
- Hands "trapped" — too good to fold, too weak to call large bets profitably

**Primary EQR Drivers**: Position (biggest factor), hand strength, board texture, stack depth, blockers.

#### Stack-to-Pot Ratio (SPR)

**Formula**: SPR = Effective Stack / Pot Size (at start of the street)

| SPR | Situation | Commitment Threshold |
|---|---|---|
| 1–2 | Very shallow | Top pair+ → commit; push/fold mentality |
| 3–6 | Standard postflop | Top pair good kicker = standard commitment hand |
| 7–12 | 100BB deep standard | Need two-pair or better to willingly stack off on flop |
| 13+ | Very deep | Premium holdings, sets, strong draws required |

**Pre-planning SPR**: Calculate before the flop. If you 3-bet to 9bb and get called → pot ~20bb, stacks ~91bb → SPR ≈ 4.5 → top pair is often a stack-off hand.

---

### GTO vs. EXPLOITATIVE PLAY

#### GTO (Game Theory Optimal)

A strategy that cannot be profitably exploited regardless of what opponent does. Based on Nash Equilibrium — if both players play GTO, neither benefits from deviating.

**GTO Core Principles**
- Balance bluffs with value (opponent is indifferent to calling or folding)
- Use position to dictate range composition
- Bet sizes prevent exploitation
- Polarized ranges use large bets; merged ranges use small bets

**Phil Galfond**: "Trying to 'play like a solver' is a mistake." Memorizing simulation outputs causes mental overload. Learn the *concepts* — understand WHY a decision is better.

#### Exploitative Play

Deliberately deviating from GTO to maximize EV against a specific opponent's imbalances.

**The Five Imbalances (GTO Wizard Framework)**
1. **Betting Volume**: Opponent bets too much/little in certain spots → adjust calling/folding
2. **Equity Management**: Opponent value-bets too thin or thick → overcall or overfold accordingly
3. **Polarity**: Opponent's range shape is wrong → attack polarized ranges with small bets; attack merged ranges with large raises
4. **Elasticity**: Opponent doesn't adjust bet sizing correctly → use unexpected sizes to force tough decisions
5. **Board Coverage**: Opponent over/under-represents certain textures → attack where they're weak

**Decision Framework (Galfond)**
1. Start with GTO baseline
2. Identify opponent's specific imbalances
3. Create a simplified mental model for exploitation
4. Use saved mental energy for better real-time decisions

---

### RANGE AND NUT ADVANTAGE

#### Range Advantage

The player whose overall range has more equity against the opposing range on a given board.

- A-K-Q boards heavily favor the preflop raiser → raiser has range advantage
- Low boards (7-4-2, 6-3-2) favor the big blind caller → BB has range advantage
- With range advantage: Bet frequently with small sizes

#### Nut Advantage

Having more combinations of "nut-level" hands (>80% equity vs opponent's range) than opponent.

- Nut advantage ≠ range advantage. You can have overall equity advantage but few nuts.
- With nut advantage: Use larger sizes and overbets; force opponent into calls with inferior ranges
- Without nut advantage but with range advantage: Bet smaller; avoid bloating pot with marginals

---

### BOARD TEXTURE ANALYSIS

#### Dry vs. Wet

**Dry**: Rainbow suits, disconnected ranks, no draws. Static boards — turn/river rarely change rankings.
- Example: K♠8♦3♣
- Strategy: Bet often, small; strong hands are safe

**Wet**: Two-tone or monotone, connected ranks, abundant draws. Dynamic boards — turn/river frequently changes who's ahead.
- Example: Q♠J♠9♦, J♥T♥8♠
- Strategy: Bet less often; bet larger when you do; check back marginal holdings

#### Paired Boards (e.g., K-K-7, J-J-4)
- Trips and full houses rare in both ranges
- Pairs significantly devalued; opponent might have trips
- Strategy: Bet small, bet frequently with strong hands; check medium-strength

#### Monotone Boards (e.g., T♥7♥2♥)
- Three same-suit cards; flushes common by river
- Non-flush holdings devalued; nut flush has enormous implied odds; weak flushes have terrible RIO
- Strategy: Use small bets; large bets create uncomfortable spots for draws vs. made flushes

#### Connected Boards
- **Highly connected** (J-T-9, 8-7-6): Caller's range connects better; overpairs/top pair drop in value; check back overpairs more often
- **Semi-connected** (Q-7-4, K-8-5): Moderate betting frequency, medium sizes

#### Static vs. Dynamic
- **Static** (dry): Safe to commit early
- **Dynamic** (wet/connected): Hands flip frequently; multi-street planning essential

---

### BLUFFING THEORY

#### GTO Bluff-to-Value Ratios by Bet Size

At equilibrium, the aggressor must bluff at a frequency that makes the defender indifferent to calling or folding.

| Bet Size | Value % | Bluff % |
|---|---|---|
| 33% pot | ~80% | ~20% |
| 50% pot | ~75% | ~25% |
| 75% pot | ~67% | ~33% |
| 100% pot | ~67% | ~33% |
| 150% pot (overbet) | ~60% | ~40% |

**Key Principle**: The larger your bet, the more you must bluff as a percentage. Always value-bet more than you bluff.

#### Blockers

A blocker is a card you hold that reduces the number of combinations of strong hands your opponent can have.

**Best Bluffing Blockers**
- Ace blocker: Reduces opponent's AA/AX combos
- Nut flush blocker: Holding A♠ on a spade-heavy board blocks the nut flush
- Straight card blockers: Cards that complete the straight reduce opponent's straight combos

**The Rule**
- A good bluff BLOCKS hands your opponent would call with
- A good bluff does NOT block hands your opponent would fold

**Example**: Board K♠Q♦J♠T♦. Bluffing with A♥5♦ is better than 2♠3♠ because A♥ blocks AX strong calls.

#### When to Bluff (Best Scenarios)
1. Missed draws with good blockers
2. Opponent's range is capped (they checked in a spot where strong hands would have bet)
3. Board run-outs that "make sense" for your range to have hit
4. Heads-up pots (more fold equity than multiway)

---

### MULTIWAY POT ADJUSTMENTS

**Key Principles (Ike Haxton / GTO Wizard)**

1. **Bet Less Often**: Each additional opponent reduces EV of bluffs. Need more equity to bet profitably.
2. **Bet Larger When You Do Bet**: Compensates for fewer profitable bluffs; discourages multi-way calls.
3. **Nut Advantage Matters More**: Correlation between nut advantage and profitable betting is stronger multiway.
4. **Equity Realization is Harder OOP**: With multiple players behind, realizing equity through calls is difficult.
5. **Each Player Defends Less**: MDF in 5-way pot is shared — each player can fold more liberally.
6. **Position is Worth Even More**: IP players in multiway should play wider relative to their edge.
7. **Donk Leads are Riskier**: OOP donk bets risk multiple callers/raises; hand-selection needs stricter.
8. **Squeeze Pot Dynamics**: Post-squeeze, the cold-callers have weak, capped ranges → small c-bets are high-EV.

---

### TOURNAMENT vs. CASH GAME STRATEGY

| Factor | Cash | Tournament |
|---|---|---|
| Chip value | Constant (chips = money) | Variable (depends on stack/payout — ICM) |
| Blinds | Fixed | Increasing |
| Stack depth | Usually 100BB+ | Varies; often 20–50BB midgame |
| Rebuy | Always | Usually limited or none |

#### ICM (Independent Chip Model)

ICM assigns monetary value to tournament chips based on stack sizes and prize structure. A chip is worth less the more you have (diminishing marginal returns). Survival has value beyond chip EV.

**Core ICM Implications**
- Winning a pot doesn't increase dollar equity as much as losing the same pot decreases it
- Folding strong hands is sometimes mathematically correct near bubble/final table
- Medium stacks are most constrained: Must fold AQo or 77 where chip EV says push
- Stack distribution at the table matters: More shorter stacks around you → tighten significantly

#### Push-Fold Strategy (≤15BB)

At ≤15BB, enter push-fold mode — only shove or fold; no other line is viable.

**Approximate Shoving Ranges (chip EV)**
- 10BB from BTN: ~55% of hands (AX, any pair, suited connectors)
- 10BB from UTG: ~25% (premiums + decent broadways)
- 7BB from CO: ~65%
- 5BB from any position: Nearly any two cards

**ICM Adjustment**: Compress these ranges by ~30–50% at bubble/final table. Folding = survival value.

#### Tournament-Specific Adjustments
- **Antes**: Widen ranges; more dead money incentivizes steals and 3-bets
- **Blind stealing**: Critical at 20–40BB; each steal is a meaningful % stack increase
- **Bubble play**: Big stacks exploit ICM pressure; medium stacks avoid confrontations with big stacks
- **Chip EV vs Dollar EV**: Passing +chipEV spots is sometimes correct when -$EV is too large

---

### SOLVER CONCEPTS: RANGE TYPES

**The Four Range Types**

| Type | Description | Common Use | Counter-Strategy |
|---|---|---|---|
| Polarized | Very strong + very weak (bluffs); few medium hands | Aggressor on river, large bet sizing | Call bluff-catchers; don't raise (they have nuts too) |
| Merged | Medium-strength cluster; no extremes | Small bet strategies, callers in marginal spots | Bluffs unprofitable; large bets lose value |
| Linear | Continuous from strong to weak; no gaps | Preflop opens, OOP 3-bets | Standard GTO defense |
| Condensed | Narrow; no nuts, no trash | Cold-callers, players who have shown weakness | Large bets work; they can't re-raise with nuts |

**Application**
- River + large bet = polarized
- Flop + small bet = merged
- Preflop OOP raise = linear
- Preflop IP vs tight range = polarized (best hands + blockers)

**Facing Each Type**
- vs Polarized: Don't raise; call bluff-catchers using pot odds
- vs Merged: Raise frequently; merged ranges fold to raises
- vs Linear: Standard GTO play; they have range advantage

---

## PART 2: BOMB POT POT-LIMIT OMAHA (PLO)

---

### WHAT IS A BOMB POT?

**Definition**: A hand where:
1. Every active player posts a mandatory ante (typically 1–5 big blinds each)
2. No preflop betting occurs — action bypasses preflop entirely
3. Cards are dealt, then the **flop is dealt immediately**
4. Post-flop action proceeds normally: Flop → Turn → River

**Why Bomb Pots Exist**: Inject action and excitement; create massive multi-way pots starting from the flop.

**Variant — Double Board Bomb Pots**: Two separate complete boards (two flops, two turns, two rivers). Pot split between best hand on Board 1 and Board 2.

---

### PLO RULES: CRITICAL DIFFERENCES FROM NLHE

**Four-Card Rule**: Each player receives exactly **4 hole cards** (not 2).

**The 2+3 Rule (Most Critical)**: Players **must use exactly 2 of their 4 hole cards** and **exactly 3 of the 5 board cards**. Non-negotiable.

**Common Mistakes**
- Claiming a flush with only 1 hole card suited — invalid
- Claiming a straight using 3 hole cards — invalid
- "Playing the board" is not possible in PLO (must use 2 hole cards)

**It's Pot-Limit**: Maximum bet = current pot size. Cannot bet more than the pot. This drives all SPR, implied odds, and stack-off dynamics.

**4 Hole Cards = 6 Possible 2-Card Combos**: C(4,2) = 6. This is why PLO creates far more draws and stronger hand distributions than NLHE.

---

### WHY PLO IS ACTION-HEAVY AND DRAW-HEAVY

**Closer Preflop Equities**: Best PLO hand (AAKK double-suited) is only ~60% vs second-best hand heads-up (vs. AAJT). Compare to NLHE where AA is ~80% vs KK. PLO is primarily a post-flop game.

**Wrap Draws**: Straight draws in PLO can have 9–20 outs (vs. 8 maximum in NLHE). Wraps frequently make hands equity-favorites against strong made hands — creating legitimate calls in massive pots.

**Flush Draws Are Everywhere**: Double-suited hands flop flush draws ~27% of the time (vs ~11% single-suited). Flush draws are expected, not special.

**Result**: Hands run close in equity → both players have reason to put chips in → constant action.

---

### PLO STARTING HAND SELECTION

#### The Nut Principle

**The single most important concept**: Only play hands that can make the NUTS.

- Non-nut flush draws (K-high, Q-high) are expensive traps — will lose massive pots
- Non-nut straights are dangerous — the bottom end of a wrap is often dominated
- Second-set loses to top set regularly in large PLO pots

#### Hand Quality Framework — Evaluate On:
1. Nut flush potential (Ax suited)
2. Nut straight potential (high connected cards, rundowns)
3. Set potential (high pairs, especially AA/KK)
4. Double-suitedness (two separate flush opportunities)

#### Starting Hand Tiers

**Tier 1 (Best Hands)**
- A♠A♥K♠K♥ double-suited — Multiple nut paths; best hand
- A♠A♥J♠T♥ double-suited — Nut-flush + nut-straight backup; elite
- A♠A♥Q♠Q♥ double-suited
- K♠K♥Q♠J♥ double-suited — Premium kings with rundown

**Tier 2 (Strong Hands)**
- Any double-suited AA with connectivity (AAKQ, AAQJ, AAJT)
- Double-suited premium rundowns: K♠Q♥J♠T♥, J♠T♥9♠8♥

**Tier 3 (Playable Late Position)**
- Single-suited AA (significant equity loss vs. double-suited)
- Double-suited rundowns: T-9-8-7, 9-8-7-6
- KKxx double-suited with backup connectivity

#### Rundown Hands

Four cards in sequence/near-sequence (J-T-9-8, Q-J-T-9, A-K-Q-J). Premium because:
- Create the most wrap straight draws of any hand category
- High rundowns make nut straights on the most boards
- Double-suited rundowns add two-way nut flush potential

**Rundown Ranking**
1. A-K-Q-J (highest nut potential; makes top straights)
2. K-Q-J-T (strong wraps; nut top-of-board straights)
3. Q-J-T-9 (20-out nut wrap available)
4. J-T-9-8 (most wrap combinations; balanced)
5. T-9-8-7, 9-8-7-6 (lower nut potential; domination risk)

One-gap rundowns (J-T-8-7): Slightly weaker, still playable. Two-gap rundowns lose significant value.

#### Double-Suited vs. Single-Suited vs. Rainbow

**Equity difference**: Double-suited hands have 3–6% more equity than rainbow versions — enormous in a game where preflop edges are small.

| Suitedness | Flush Draw Probability |
|---|---|
| Double-suited | ~27% chance of flopping a flush draw |
| Single-suited | ~11% chance |
| Rainbow | 0% — must rely entirely on pair/straight equity |

**Rule**: Never play rainbow hands unless they have exceptional pair+connectivity (rainbow AAKK is playable; rainbow 9-8-7-6 is a significant leak).

#### Nut Flush Draw vs. Non-Nut Flush Draw

**This distinction is critical in PLO.**

**Nut Flush Draw (Ace-high)**
- Makes the absolute best flush
- Opponents drawing to non-nut flushes are dominated and have severe RIO
- Can commit to getting stacks in on the turn/river

**Non-Nut Flush Draw (K-high, Q-high, or lower)**
- Massive reverse implied odds: Making your flush may face the nut flush
- Should NOT be played aggressively in multiway pots
- Retain some value heads-up in position only

**Phil Galfond**: "Weak flush draws and dominated straight draws are a fast way to lose your stack at the PLO table."

---

### PLO EQUITY: PRE-FLOP AND POST-FLOP

**Preflop Equity Data**
- AAKK double-suited vs AAJT double-suited: ~60% vs ~40%
- AA72 rainbow vs KQJT double-suited: ~44% vs ~56% (strong rundown BEATS weak aces!)
- AAKK vs random hand heads-up: ~65%

**Implication**: You cannot "get it in good" preflop as easily as NLHE. Post-flop play dominates EV.

**Postflop Equity Dynamics**
- Top set on K-Q-J can be a favorite or underdog depending on draws
- Wrap + flush draw (combo draw) vs. top set: The draw is often 55–60% to win
- Bare top pair in PLO is a significant underdog vs. strong draws

**Getting 60/40 in as the favorite is excellent in PLO.** Waiting for 80%+ edges is usually impossible.

---

### WRAP DRAWS: PLO'S STRAIGHT DRAW ADVANTAGE

**Definition**: Any straight draw with 9+ outs is a "wrap" in PLO.

**Why Wraps Are Powerful**: NLHE maximum = 8 outs (OESD). PLO wraps can have 9–20 outs, often with nut potential.

**Wrap Types and Outs**

| Wrap Type | Approx Outs | Notes |
|---|---|---|
| 9-out wrap | 9 | Just above OESD; minimum qualifying |
| 13-out wrap | 13 | Strong; many nut outs |
| 16-out wrap | 16 | Very powerful; multiple nut outcomes |
| 20-out wrap | 20 | Maximum possible; not all outs are nut |

**Nut Outs vs. Dominated Outs**: Not all outs are equal. A 9-out nut wrap beats a 16-out dominated wrap.

**Example**: Board J-T-2
- K-Q-9-7: 13-out wrap, most to nut straights — excellent
- 9-8-7-6: 13 outs, but several make low-end dominated straights — dangerous

**Combo Draw (Wrap + Flush Draw)**: The most powerful draw in PLO.
- Example: Board J♠T♦5♠, holding K♠Q♠9♦8♦ = 13-out wrap + nut flush draw ≈ 50% vs. top set

**Strategic Use of Wraps**
- Bare 9-out wraps: Call pot bets only with additional equity (pair, backdoor draw)
- 13+ out nut wraps: Call pot bets heads-up
- Nut wrap + flush backup: Raise/re-raise aggressively even as significant equity is at risk

---

### BOMB POT PLO STRATEGY

#### The Fundamental Problem: Everyone is In Pre-Flop

In a bomb pot, every player at the table has equal investment. This creates:
1. True multiway scenarios — 6–9 players often see the flop
2. No preflop selection — weak hands are in
3. Large pot relative to stack (low-ish SPR immediately)
4. Position becomes critical (same hands win dramatically more from BTN vs. UTG)

#### POSITION IS KING IN BOMB POTS

**Expert consensus across all PLO strategy sources**:

- **Button and Cutoff**: The only positions from which to initiate aggression with a bet
- **All other positions (UTG through HJ)**: Check-first with virtually your entire range
- **Nutted OOP hands**: Check-raise rather than lead

**Why Position Matters So Much**
- OOP bet → 3–5 players behind can call → playing multi-way on the turn with reduced equity
- IP bet → everyone has checked → bet once vs. fewer people → more isolated confrontations
- IP players can take free cards when behind, realizing more equity from marginal holdings

#### Flop Strategy: OOP (Early and Middle Position)

**The Default OOP Strategy**: Check your entire range on the flop.

In a bomb pot, there is no preflop aggressor to dictate betting action. OOP, you have no initiative.

**When OOP Has the Nuts**: Check-raise rather than lead.
- Leading the nuts OOP inflates the pot in a multiway situation before knowing who else has equity
- Check-raise isolates against the bettor with maximum information
- On dynamic boards (two-tone connected): Check 100%, check-raise only with committed holdings

**Check-Raise Criteria OOP**
- Top set with nut flush draw: Commit
- Nut wrap + flush draw combo: Commit
- Nut flush draw + pair: Marginal; depends on stack depth
- Bare top set on dry board: Check-raise, ready to commit

#### Flop Strategy: IP (Button and Cutoff)

**IP Betting — Key Principles**
1. Bet with nut-heavy hands (nutted made hands, nut draws, combo draws)
2. Bet with hands that have clear equity advantages — not marginal hands
3. Do not bet your entire range; be selective by hand strength
4. Sizing: Typically 50–75% of pot; pot bets appropriate with the nuts

**Against Checks from Multiple Players**: Each player checking strengthens the read that no one holds a premium. Betting moderately strong hands becomes more profitable.

**Bet-Folding**: In PLO bomb pots, if you bet from BTN and face a check-raise, you need genuine equity to continue. Fold bluffs facing resistance.

#### Hand Types in Bomb Pots

**What Thrives**
- Nut flush draws — #1 hand type to build pots with in multiway bomb pots
- Top set with flush redraw — Commit; the nuts hold up
- Nut wrap on coordinated board (16–20 out wraps with nut outs)
- Combo draws (flush + wrap) — Often equity favorites against most opponents

**What Struggles**
- Non-nut flush draws — In 6-way bomb pot, someone likely has the nut flush draw
- Bare two-pair — Insufficient equity vs. sets, wraps, and flush draws
- Bottom or middle set — Often behind top set or strong draws multiway
- Single pairs — Almost never playable aggressively

**The Non-Nut Trap**: "When you go multiway, drawing to the non-nuts is a massive leak." With 6 players in the pot, the probability that someone holds the Ace of the flush suit is very high. Do not invest heavily in non-nut flush draws.

#### Turn and River Strategy

**Turn**: Pot is large relative to stacks. Decisions typically become "commit or fold."
- With the nuts or near-nuts: Bet/raise for stacks
- With strong draws but facing large bets: Evaluate pot odds + quality of nut outs
- With one-pair or non-nut draws: Often fold to aggression

**River**: Pure value/bluff. In PLO bomb pots, river bluffs should be extremely rare:
1. Multi-way action means someone likely has a strong hand
2. Pot is already large; bluffs face excellent pot-odds callers
3. PLO river bluffs require excellent blocker hands

**When to River Bluff in PLO Bomb Pots** (only when all conditions met)
- You hold the nut flush blocker (Ace of the flush suit)
- Board run-out represents your continued aggression
- Heads-up vs. a weak, passive opponent who will fold

---

### POT-LIMIT BETTING CALCULATION

**The Formula**: Max raise total = (3 × last bet this round) + pot before that bet

**First bet of the round** (no bet yet): Max bet = size of the current pot.

**Facing a bet**: Max raise = pot after your call + the call amount
- Simplified: Max raise = (2 × call) + pot-before-bet

**Step-by-Step Example**

Flop pot = $120. Villain bets $80.
1. To call: $80
2. Pot after call: $120 + $80 (villain) + $80 (you calling) = $280
3. Maximum raise = $280 total ($80 call + $200 additional raise)

**Quick Formula**: If facing a bet B in a pot of P:
- Max raise amount = 3B + P (total; includes the call)

**Example**: Pot $100, bet $50 → Max raise = 3(50) + 100 = $250 total (call $50 + raise $200).

---

### DEEP STACK PLO DYNAMICS

Deep-stacked PLO = 200BB or more. Many live bomb pot games run at 100–300BB.

**How Deep Stacks Change PLO Strategy**

1. **Implied Odds Increase**: More chips behind = more to win. Draws become more valuable; made hands require more care.
2. **Speculative Hands Gain Value**: Suited rundowns that are marginal at 50BB become clear opens at 200BB.
3. **Position Compounds**: More streets = more decisions = position advantage multiplied.
4. **Aces Become Complex**: Phil Galfond: "When stacks get deeper, the complexities of playing aces in PLO increase — you face multi-street decisions where opponents have room to represent draws."
5. **Dry Overpairs Lose Value**: Bare aces (AA with weak kickers) become significantly weaker vs. connected, double-suited hands at 200BB.
6. **Pot Control Critical**: At 200BB, you can build a pot 4–5x the original before money goes in — need genuine nut potential to stack off comfortably.

**Deep Stack Hand Adjustments**
- Increase value of suited connectivity and double-suited hands
- Decrease value of bare overpairs without backup equity
- Prioritize coordination over raw rank

---

### COMMON PLO MISTAKES

**Mistake 1: Overvaluing Two Pair**

In PLO, two pair is a trap. Every player has more combos; sets, straights, and flushes all rank above it.
- Fix: Two pair is a call/check-raise hand, not a hand to build massive pots with alone

**Mistake 2: Non-Nut Flush Draws**

K-high, Q-high, or lower flush draws played aggressively are a major leak.
- Fix: Only draw to nut flush draws (Ace-high). Treat non-nut draws as weak equity, not premium draws

**Mistake 3: Overvaluing Bare Overpairs**

AA72 rainbow lacks backup equity. Will be out-equitied by any decent double-suited rundown on most flops.
- Fix: Only play AA with strong backup (connected kickers, double-suited)

**Mistake 4: Calling With Insufficient Outs**

A single OESD (8 outs) is rarely enough to call pot bets in PLO. Count nut outs only.
- Fix: Require 13+ outs, or 9+ *nut* outs, for large investments

**Mistake 5: The 4-Card Illusion**

Claiming a hand using more than 2 hole cards or fewer than 3 board cards.
- Fix: Always verify your hand uses exactly 2 hole cards + exactly 3 board cards

**Mistake 6: Over-Bluffing in Multi-Way Pots**

With 4–6 opponents, bluffs have near-zero fold equity against combined ranges.
- Fix: Save bluffs for heads-up situations with proper blockers

**Mistake 7: Playing Weak Hands OOP**

PLO has more decision points than NLHE; playing weak hands OOP creates impossible decisions across multiple streets.
- Fix: Tighten your OOP opening/calling range significantly vs. NLHE standards

**Mistake 8: Ignoring SPR**

With pot-limit betting and multi-way action, pots build faster than most players expect.
- Fix: Plan commitment decisions *before* the flop; know how fast pots grow with pot-sized bets

---

### PLO 3-BETTING AND PREFLOP AGGRESSION

**When to 3-Bet**
- Premium hands: AAKK+ double-suited, AAJT+, premium rundowns double-suited
- In position vs. weak openers
- To isolate recreational players heads-up

**What NOT to 3-Bet**
- Single-suited rundowns (equity disadvantage vs. premium ranges)
- Weak AA (AA72 rainbow): Call at best, fold OOP
- Disconnected hands without nut flush potential

**4-Bet Bluff Construction in PLO**

The ideal 4-bet bluff:
- Contains an Ace (blocks AAxx)
- Has strong playability if called (connectivity, double-suited)
- Does NOT contain a King (you want opponent to have KKxx and fold)
- Example: A♠Q♣J♠8♣ — blocks AA, strong if called, doesn't block KK folds

**Calling 3-Bets**
- In position: Can call wider (position compensates)
- OOP: Requires premium hand with multiple nut pathways
- Look for: Hands that flop sets, wraps, and nut flush draws

---

### FOLD EQUITY IN PLO

**PLO-Specific Fold Equity Challenges**

1. **Draws Don't Fold**: A nut wrap + flush draw is often a correct call vs. pot bets. This reduces fold equity even for value bets.
2. **Multi-way Reduces Fold Equity**: Getting all 4–6 players to fold requires enormous bets. Fold equity is most valuable heads-up.
3. **Deep Stacks Reduce Fold Equity**: At 200BB, opponents can call and realize equity over multiple streets.

**Maximizing Fold Equity in PLO**
- Play in position (threats are more credible IP)
- Build pots early on boards where you have the nuts
- Use pot-maximum bet when you want fold equity with a strong hand
- Don't stack off too quickly on wet boards where every draw has equity

---

### ADVANCED PLO CONCEPTS

#### Overbetting Strategy (in pot-size terms)

In PLO (pot-limit), "overbets" are pot-sized bets used in spots where sizing exploits nut advantage.

**When Pot Bets Function as Overbets**
- Nut flush blocker on a three-flush board: You've blocked all nut flush combos; this justifies pot bets even as semi-bluffs
- When your range has a massive nut advantage on the river
- When opponent is capped (no nut hands in range)

**Key Blocker**: The Ace of the flush suit is the #1 blocking card in PLO. Holding it means your opponent cannot have the nut flush — you've eliminated every combination.

#### Bet-Check-Bet Line

An advanced PLO line to disguise range:
1. Bet flop (establish aggression)
2. Check turn (pot control + deception)
3. Bet river (value or bluff with blockers)

Disguises range, represents slow-played turns, and is difficult to defend against.

#### PLO River Strategy (Phil Galfond)

"Look out for missed draws" when calling river bets. In PLO, missed draws (flush draws that bricked, wrap draws that didn't complete) are the primary bluffing hands.

**A player who bet flop and turn and now bets a brick river is heavily weighted toward the nuts OR a missed draw.** Your decision is a classic polarized-range call: Do your bluff-catching hands have the right pot odds?

**Balance in PLO**: Even in PLO, balanced strategies matter at high stakes. River bluff range should include:
- Missed nut flush draws (holding Ace of flush suit)
- Missed nut wraps with good blockers
- Hands that represent the board well

---

## HOW TO USE THIS SKILL

When answering poker questions, apply the following:

1. **Identify the game**: NLHE or PLO? Cash or tournament? Stack depth? Bomb pot or standard?
2. **Identify the street and position**: Who has position? What is SPR? What are stack depths?
3. **Apply range analysis**: What ranges make sense for each player given all actions taken?
4. **Apply board texture analysis**: Dry/wet/paired/monotone? Who has range advantage? Nut advantage?
5. **Calculate math when relevant**: Pot odds, equity needed, MDF, SPR, pot-limit max bet
6. **Give a recommendation with reasoning**: State the recommended line AND the key reasons why, citing the relevant concepts (GTO principle, solver tendency, exploitative adjustment, etc.)
7. **Include expert nuance**: Mention blockers, balance considerations, stack depth effects, positional implications, or opponent tendency adjustments where relevant

Always answer at professional coaching level. Reference solver concepts (GTO Wizard, PioSolver), hand equity frameworks, and expert players (Galfond, Polk, Haxton) where appropriate. Never oversimplify.
