---
name: "customer-voice-mining"
description: "Extract customer voice (VoC) from reviews, Reddit, interviews, surveys, support tickets or ad comments, for the client's app or competitors', as Step 1 of RoastMyApp's CRO Program. Writes the Customer Research Worksheet (Deliverable 3): 23 numbered tabs on the four forces (push, pull, anxiety, habit): job to be done, personas, pains, trigger moment, desires, fears, alternatives, buy triggers, buy barriers, objections, trust breakers, product signals, monetization signals, experiments by the 11 focus areas, language bank, headlines, ad angles, positioning, evidence. Use for paywall, onboarding, ads, App Store copy, product iteration or experiment hypotheses. Trigger on: customer voice, VoC, analyze reviews, competitor reviews, mine Reddit, support ticket themes, ad comments, personas, jobs to be done, emotional trigger brief, push and pull forces, why users buy, why users don't pay, language bank, ad angles, research worksheet, or a new CRO client kickoff. Output a Google Sheet or XLSX."
---

# Customer Voice Mining — RoastMyApp CRO Skill

## Purpose

Extract raw customer voice from any feedback source and transform it into
conversion copy intelligence for mobile app CRO engagements. This skill IS
**Step 1 — Groundwork: Customer Research** of the Paywall & Onboarding CRO
Program, and its output IS **Deliverable 3 — Customer Research Worksheet**.

The output feeds directly into:
- Paywall headlines and onboarding microcopy (Focus Area 6: Content & Messaging)
- Roadmap-ready hypotheses for the CRO & Experimentation Roadmap (RICE-scorable)
- Hypothesis & Impact Briefs (the "Problem" and "Hypothesis" sections cite
  verbatim quotes mined here)
- App Store metadata and ASO copy

Core operating principle (from the CRO framework): **never design solutions
or form hypotheses cold.** Research before hypotheses, always. Voice of
customer beats polished copy — real language from real customers converts
better than marketing speak.

---

## Related RoastMyApp Skills

| Task | Skill to use |
|------|-------------|
| Running the full CRO engagement, roadmap, briefs | `paywall-onboarding-cro-framework` |
| Full funnel audit / teardown | `app-funnel-audit` |
| Web-to-app funnel / checkout analysis | `web2app-funnel-audit` |
| Building the output workbook | `xlsx` |
| Turning personas into an onboarding question and persona copy | `personalize-onboarding` |
| Turning the worksheet into numbered signals and a deck or canvas | `visualize-signals` |
| Survey questions to size what reviews can't (SRV-IDs) | `survey-inventory` |

**Always read `references/segments-and-buying.md` before Step 2.** It defines the
coding every entry gets (persona, job, journey stage, buying role) and Step 4
the parts of tabs 01, 02, 08, 09 and 13: personas and segment shares, jobs and outcomes per persona,
why people buy, what stops them, and what they ask for unprompted.

When this skill runs inside a CRO engagement, read
`.claude/skills/mobile-app-monetization-cro-framework-by-roastmyapp/references/focus-areas.md` before writing
hypotheses so every hypothesis maps to one of the 11 focus areas.

---

## When to Use

- New CRO client kickoff — groundwork before any hypotheses are written
- User shares a Reddit URL, subreddit, or pasted thread
- User shares App Store, Google Play, Trustpilot, G2, Capterra review URLs
  or pasted review text — for the client's app OR a competitor's app
- User shares a customer interview transcript, survey results, or feature
  requests (text, doc, or pasted content)
- User shares customer support tickets (pasted, CSV, or doc upload)
- User wants "customer voice" or "VoC" for a specific app category
- User is building paywall/onboarding copy and needs real emotional language
- User wants to find unspoken objections before writing test copy
- Competitor research needs the voice layer: what do a Tier 1 competitor's
  users complain about, love, and churn over?

---

## Mining Modes

| Mode | Source | Primary CRO use |
|------|--------|----------------|
| **Client VoC** | Client's own reviews, interviews, surveys, tickets, feature requests | Copy, objection handling, churn/win-back, hypothesis evidence |
| **Competitor VoC** | Competitors' public feedback (App Store, Reddit, Trustpilot, G2) | Differentiation angles, unmet desires the client can claim, pattern-finding across winners |
| **Category VoC** | Subreddits and communities for the app category | Headline vocabulary, genre bridging, emotional trigger brief |

Tag every quote with its mode. In mixed sessions, all quotes go into one
Raw Quotes tab — the Mode + Source Type columns distinguish them.

---

## Inputs

### Supported Input Types

| Input Type | Examples |
|-----------|---------|
| **Reddit — URL** | `https://reddit.com/r/habittracking/comments/abc123/...` |
| **Reddit — Subreddit URL** | `https://reddit.com/r/intermittentfasting/` |
| **Reddit — Pasted thread** | Raw copy-paste of comments |
| **App Store / Google Play reviews** | URL to app listing, or pasted review text |
| **Trustpilot / G2 / Capterra** | URL to company/product page, or pasted reviews |
| **Customer interview transcript** | Pasted text, uploaded .docx/.txt, or Google Doc link |
| **Surveys / feature requests** | Pasted text, CSV export, or doc upload |
| **Support tickets** | Pasted text, uploaded CSV, or described ticket themes |
| **App name + category only** | "Calm app, meditation category" — will search Reddit + review sites |
| **Competitor list** | "Mine VoC for these 3 Tier 1 competitors" — run Competitor VoC mode per app |
| **Ad comments** | Meta / TikTok / YouTube ad comment exports or pasted comments |
| **A folder of files** | One file per source — each file is treated as one source |

### Input Detection Logic

When the user provides input, identify (a) the source type and (b) the
mining mode (client / competitor / category) first, then follow the
corresponding fetch strategy in Step 1.

---

## Core Workflow

### Step 0 — Context Intake & Ground Rules

**Collect context before mining.** Ask for (or pull from the CRO intake) the
four fields below. If any are missing, proceed with what you have and say
which are missing in the executive summary — but the positioning gut check
(tab 18) and jargon check (tab 15) need the current promise, so ask for
that one explicitly.

- App: name + one-line description
- Category / competitors: list
- Target customer: the client's current guess
- Current main promise: the live ad headline or hook (paste verbatim)
- Live paywall and prices: a screenshot or the plan list, so a price
  complaint can be told apart from a comprehension or expectation one
- Onboarding questions the app already asks, if any (their answers are the
  persona split to compare against)

**Read everything, sample nothing.** Read every file / thread / export
completely before analyzing. If a file can't be read, or the data is too
large to read fully, STOP and tell the user exactly which files and why.
Never guess or summarize from a sample. For large CSVs, process in code
(chunked) so every row is counted — don't eyeball a subset.

**Ground rules (apply to every section of the output):**
1. Verbatim only — keep spelling, slang, caps and emoji. Never smooth a quote.
2. Every claim carries evidence: a **count** of entries that mention it,
   and **2–5 verbatim quotes** with source (e.g. "Play review, 2 stars").
3. Keep client and competitor data separate. Mark every
   competitor-derived insight **[COMP]** in synthesis, not just in the Raw quotes tab.
4. Skip spam, bots, tag-a-friend comments and one-word replies — but
   **count them and report the number** per source (noise count).
5. Anything mentioned fewer than 3 times is labelled **"weak signal"** —
   never presented as a pattern.
6. Never invent customer language. If a section has no data, write
   **"No data"** and move on.

### Step 1 — Fetch / Ingest Content

**REDDIT URLs:**
- Primary: fetch `https://www.reddit.com/r/[sub]/comments/[id]/.json`
  (append `.json` to any Reddit post URL for machine-readable output)
- Secondary: fetch the regular URL and parse the HTML
- If both fail, try `https://old.reddit.com/...`
- Last resort: instruct user to paste thread content directly
- **Never use bash/curl for Reddit** — the sandbox network blocks it

**APP STORE / GOOGLE PLAY REVIEWS:**
- For App Store, first choice: the `app-store-review-scraper` skill (Roastmyapp's
  script, bundled in `.claude/skills/app-store-review-scraper/scripts/`): every public
  review in every country (up to the 500 newest per country, merged, de-duplicated)
  as `.csv` + `.xlsx`. Mine the CSV. The environment must allow `itunes.apple.com`.
  Without a terminal, export the file from
  https://www.roastmyapp.co/app-store-review-scraper-voice-of-customer and upload it.
- App Store fallback: Apple's public feed for one country,
  `https://itunes.apple.com/us/rss/customerreviews/page=1/id=[id]/sortby=mostrecent/json`
  (pages 1-10, 50 reviews each).
- For Google Play: fetch the play.google.com listing page and extract
  visible reviews. Try appending `&showAllReviews=true` to get more.
- For both: if direct fetch fails, instruct user to copy-paste reviews
  from the store page or export via a tool like AppFollow or Appbot.

**TRUSTPILOT / G2 / CAPTERRA / OTHER REVIEW SITES:**
- Fetch the provided URL directly via `web_fetch`
- Extract all visible review text, star ratings, and reviewer role/segment
  if available
- If pagination exists, note how many pages and ask user if they want
  deeper mining (fetch up to 3 pages by default)

**CUSTOMER INTERVIEW TRANSCRIPTS / SURVEYS / FEATURE REQUESTS:**
- If pasted: process directly
- If uploaded as .docx or .txt: use the `file-reading` skill to extract text
- If shared as a Google Doc URL: use `google_drive_fetch` to retrieve content
- Speaker labels (e.g. "Interviewer:", "User:") — extract only the
  customer/user side. Skip interviewer prompts unless they provide context.
- Survey open-text fields are the quote source; ignore aggregate scores
  except as context

**CUSTOMER SUPPORT TICKETS:**
- If pasted or described: process directly
- If uploaded as CSV: read column headers first, identify the "message" or
  "description" column, then process each row as a separate quote source
- Strip PII (names, emails, order numbers) before processing
- Tag each ticket with its resolution status if available (resolved /
  unresolved) — unresolved tickets often contain the sharpest pain signals

**APP NAME ONLY (no URL/content):**
- Run web searches: `site:reddit.com "[app name]" review` and
  `site:reddit.com "[app category]" best app`
- Also search: `[app name] reviews site:trustpilot.com` and
  `[app name] reviews site:g2.com`
- Fetch top 3–5 results per source

**COMPETITOR VoC MODE:**
- Same fetch strategies as above, applied to each competitor app
- Prioritize Tier 1 competitors (per the CRO framework's 5-tier ranking)
- Goal: find patterns repeating across multiple winning apps and the
  persuasion triggers underneath — never material to clone screen-for-screen

---

### Step 2 — Extract Raw Quotes

Pull verbatim quotes that contain any of the signal types below.
Tag each quote with **every** signal type that applies (multi-tag — one
review can be PAIN + FAILED_SOLUTION + IDENTITY at once). Score each
meaningful entry for **emotional intensity 1–5**:
1 = neutral mention · 2 = mild annoyance/interest · 3 = clear frustration
or want · 4 = strong emotion (anger, relief, "finally") · 5 = caps,
swearing, desperation, or life-impact language.

Do NOT paraphrase. Preserve exact wording — typos, slang, colloquialisms
included. This is the whole point: real language converts better than
polished language.

**Extraction threshold:** Include a quote if it reveals a real emotion,
objection, desire, job-to-be-done, or behavioral pattern — even if short.
Skip pure noise ("lol", "same", "thanks", "good app", bots, spam,
tag-a-friend) — but log the skipped count per source for the noise report.

**Code every entry, not only the quotes you keep.** Each meaningful entry
gets themes, persona (only where the writer says who they are), job,
journey stage and buying role, in the Coded entries tab (21)
(`references/segments-and-buying.md` section 1). Counts come from that tab.
Above ~1,500 entries, theme coding may use checked keyword rules (Theme
Rules tab, counts are floors); personas are always read by hand.

**Source attribution:** Always note Mode (Client / Competitor / Category)
and Source Type (Reddit / App Store / Trustpilot / Interview / Survey /
Support Ticket) alongside each quote so the output sheet makes the mix
visible.

---

### Step 3 — Classify by Signal Type

Use this taxonomy for every extracted quote. The rightmost column maps
each signal to the CRO focus areas it most often feeds (read
`focus-areas.md` in the framework skill for full detail):

| Tag | What It Captures | CRO Use | Feeds Focus Area(s) |
|-----|-----------------|---------|---------------------|
| `JTBD` | Core job-to-be-done — what they "hired" the app for | Onboarding narrative, value framing | 2, 6 |
| `PAIN` | Problems the user had before finding the app (life before; never a complaint about the app) | Pains tab, paywall headline, onboarding question | 2, 5, 6 |
| `COMPLAINT` | What breaks or annoys inside the app (bugs, setup, billing events, missing features) | Product signals, Trust breakers | 9, 10, 11 |
| `FEAR` | What they worry might happen if they try or pay | Fears tab, paywall reassurance, trial copy | 3, 5, 6 |
| `DESIRE` | What they actually want to achieve | Value prop, outcome framing | 5, 6 |
| `TRIGGER` | What made them finally try/buy | Urgency copy, trial CTA | 3, 5, 7 |
| `OBJECTION` | Hesitations before or after purchase | FAQ, pre-empt in paywall | 4, 5, 6 |
| `OUTCOME` | Results they got (real wins or disappointments) | Social proof, paywall subheadline | 5, 6, 8 |
| `LANGUAGE` | Specific words/phrases they use for the problem | Headline vocabulary, genre bridging | 1, 6 |
| `COMPARISON` | How they compare options (vs. competitors) | Differentiation angle | 4, 6 |
| `CHURN_REASON` | Why they cancelled or stopped using | Retention copy, win-back messaging | 8, 9, 11 |
| `TRUST_SIGNAL` | What made them feel safe to pay | Credibility copy, guarantee framing | 5, 6 |
| `PRICE_SIGNAL` | Reactions to price, plans, trials, promos | Pricing & packaging tests | 4, 7 |
| `FAILED_SOLUTION` | What they tried before (other apps, methods, willpower) and why it failed | "Unlike X" framing, onboarding empathy screen | 2, 6 |
| `AHA` | The moment the app clicked / delight | Activation moment, onboarding payoff, ad hook | 2, 3, 6 |
| `IDENTITY` | How they describe themselves ("busy mom", "gym rat", "terrible at tracking") | Segments, onboarding quiz answers, ad targeting | 2, 6 |
| `FEATURE_LOVE` | Specific features they name and praise | Paywall feature list, screenshots, activation | 5, 6, 10 |

`OUTCOME` covers RESULTS: always capture specific numbers and timeframes
("lost 8kg in 3 months") in the Notes column when present.

---

### Step 4 — Synthesize: the four forces, then action

The synthesis follows the **four forces of a switch**: the PUSH of the
problem, the PULL of the app, the ANXIETY about paying for it, and the
HABIT of the old way. Then what decides the purchase, then what to ship.
Each section below IS one worksheet tab (Step 5) and one card on the
Roastmyapp example pages. **One idea per section, per tab, per label:** a
name that needs "and" or "&" is two things and gets split (round 5,
24 Nov 2026).

Every section obeys the Step 0 ground rules: counts with their base
("33 of 4,844 reviews"), 2–5 verbatim quotes with source, [COMP] marking,
"weak signal" under 3 mentions, "No data" when empty. When few entries
speak to a section (common for Pains, Trigger moment and Secret hopes,
since reviews talk about the app more than about life before it), count
what is there and state the base. Never pad.

The brief sections (Job to be done, the Personas portrait, Trigger moment,
Fears, Trust breakers, Secret hopes, the money brief) are written to the
founder in the second person: "Your user is young. Your user feels left
out." Short sentences. Every sentence rests on a count or a quote listed
under it.

**00. Summary**
The 5 most important insights, ranked by **frequency × average
intensity**, one line each with count, score and the best quote. Under
them: the persona split (entries that name a persona, top 3 with counts),
the #1 buy trigger and the #1 buy barrier (count and stage), the scope
(entries mined, sources, noise count per source, unread files), and
**What the data can't tell**: the gaps and 5 survey questions to fill them
(SRV-IDs from `survey-inventory` where one fits).

**01. Job to be done**
The core job as one statement in near-verbatim customer language:
"When …, I want to …, so I can …, without …". Then one statement per
persona (from section 3 of `references/segments-and-buying.md`), the jobs
as user verbs with counts, and outcomes per persona (functional /
emotional / social; desired vs achieved). Each statement cites the
entries it is built from.

**02. Personas**
Opens with **Who your user is**: a short portrait (age or life stage where
entries say it, where they live online, the top countries with their
share of entries, who pays). Then the counted personas: only where the
writer says who they are, with share of placed entries, the persona × job
matrix, the 1 onboarding question that would measure the split, and the
readiness check (`references/segments-and-buying.md` section 2).

**03. Pains** (PUSH)
The problem the user hires the app for: life before the app, in their
words. NOT complaints about the app (those go to 12 Product signals).
Ranked table: Pain · Count (with base) · Intensity · 2–5 quotes.
Babbel, for example: learning before a trip, a move, a partner's family;
not "bugs" or "billing".

**04. Trigger moment** (PUSH)
What your user feels right before download: the moment that tipped them
(friends already have it, a trip booked, a doctor's word, a bad night).
A short brief, then the counted moments with quotes.

**05. Desires** (PULL)
Two parts in one tab. **Desires**: what they say they want, counted,
ranked. **Secret hopes**: the deeper wish under them (status, control,
belonging, relief), marked as our reading and tied to the quotes it is
read from. One label per desire.

**06. Fears** (ANXIETY)
What your user worries might happen if they try or pay, before it has
happened: being charged, a parent saying no, data being read, wasting
money on another app that does not work. Counted, quoted.

**07. Alternatives** (HABIT)
What they used before, compare to, or would go back to: named competitors
[COMP], free substitutes, the default option, a teacher, doing nothing.
For each: count, what it does better or worse in their words, and gaps the
app can credibly claim (flag the ones it can't).

**08. Buy triggers**
What made the ones who pay pay (section 4 of the reference): proof first,
one feature, an annoyance removed, value for money, trust, a moment,
others see it. Each with count, persona mix, journey stage, quotes and the
destination surface. Plus what fans defend for free.

**09. Buy barriers**
Counted reasons they did not pay, grouped by why (section 5 of the
reference), each with count, 1★ share, journey stage, quotes and the
destination surface; then the barrier × stage table. Check the live
paywall before calling anything a price barrier.

**10. Objections**
Their exact words against paying, each with: count, counter-evidence from
the data (flag **⚠ NO COUNTER-EVIDENCE** where none exists: a proof gap),
the say back (one-line response copy) and its placement (paywall, trial
screen, store page, FAQ).

**11. Trust breakers**
Moments inside the app that turn into a 1-star review: the store says
free and the app says pay, a reward that does not arrive, a charge after
cancelling. Each with count, 1★ share, the moment it fires and quotes.

The four lines between 06, 09, 10 and 11: **Fears** are worries before
anything happened. **Buy barriers** are counted reasons for not paying, by
stage. **Objections** are verbatim lines against paying, each answered.
**Trust breakers** are events in the app that broke the relationship.

**12. Product signals**
What to fix, protect or build, from complaints, loved features and
feature requests. Columns as Step 5. Row kinds: **Fix** (a complaint: bugs,
crashes, setup failures, missing languages), **Protect** (loved features
any redesign must keep), **Build** (features users ask for unprompted).
Every row ends in the iteration to make and one of the 11 focus areas.

**13. Monetization signals**
Opens with **What the money data says**: a short brief (who pays, what
makes them pay, the price they compare to, what they fear about paying).
Then the signal rows: price reactions, plan forms, trial and billing
events, ad or free-tier mechanics, and the prices, durations and plan
forms users propose unasked (section 6 of the reference). Every row ends
in a seeded experiment and one of the 11 focus areas.

**14. Experiments**
Roadmap-ready hypotheses for Deliverable 1, tagged by the **11 focus
areas** (`.claude/skills/mobile-app-monetization-cro-framework-by-roastmyapp/references/focus-areas.md`).
Each framed Problem → Solution → Impact, with a verbatim source quote,
primary and guardrail metrics and RICE inputs.

```
ID: RMA-### (leave ### as placeholder if roadmap numbering unknown)
Focus Area: [one of the 11]
Problem: [observed leak, evidenced by quote and/or metric]
Solution: [the specific change to test]
Impact: [expected metric movement, rough size]
Source quote: "[verbatim quote]" — [mode/source]
Primary metric(s) / Guardrail metric(s): [from focus-area map]
RICE inputs: Reach [1-3] · Impact [1-3] · Confidence [1-3] · Effort [1-3]
```

**Confidence rule:** multiple independent quotes, or a quote + metric gap
= 3; a single strong quote = 2; a hunch = 1 or cut. Missing intake
materials cap Confidence; say so.

**15. Language bank**
Exact phrases worth using in copy: hook-ready lines, words they repeat
most **with counts computed in code**, their metaphors, and the jargon
check (words in the current promise customers never use, each with its
customer-language replacement).

**16. Headlines**
10–15 paywall or onboarding headlines in the user's exact language, each
with the quote it comes from. Format: `[headline] <- from: "[quote]"`.

**17. Ad angles**
10 angles grounded in the data: name, insight, persona, hook in customer
language, proof quote, awareness level (unaware → most aware). Spread
across levels.

**18. Positioning**
Does the current main promise (Step 0) match what users value? Where it
is off (wrong pain, words, persona), and 1–3 alternative promises, each
backed by count + quote. Be direct.

---

### Step 5 — Output the Customer Research Worksheet (Google Sheet / XLSX)

This workbook IS Deliverable 3 of the CRO program: **23 numbered tabs**,
one idea each, in this order. Tab names carry the number ("03 Pains").

| # | Tab | Force / group | Columns (or layout) |
|---|-----|---------------|---------------------|
| 00 | Summary | Understand | Top 5 insights, persona split, #1 trigger and barrier, scope and noise, what the data can't tell + 5 survey questions |
| 01 | Job to be done | Understand | Core statement; per persona: statement, cited entries; jobs (verb, count, avg ★); outcomes (persona, kind, desired/achieved, count, quote) |
| 02 | Personas | Understand | "Who your user is" portrait on top; then Persona · How identified · Entries · Share of placed · Avg ★ · Recent · Price mentions · Lead quote · Label; persona × job matrix; onboarding question; readiness check |
| 03 | Pains | Push | Pain · Count · Base · Intensity · Quote 1-3 · Source detail |
| 04 | Trigger moment | Push | Brief on top; Moment · Count · Persona mix · Quote 1-3 |
| 05 | Desires | Pull | Desire · Count · Intensity · Quote 1-3; then Secret hope · Read from (quotes) · Count of those quotes |
| 06 | Fears | Anxiety | Brief on top; Fear · Count · Stage · Quote 1-3 |
| 07 | Alternatives | Habit | Alternative · Kind (competitor / free / default / non-app) · Count · Better in their words · Worse in their words · Claimable gap · Quote |
| 08 | Buy triggers | Buying | Group · Trigger · Count · Share · Persona mix · Stage · Quote 1-2 · Destination surface · Focus area |
| 09 | Buy barriers | Buying | Group · Barrier · Count · Share · 1★ share · Persona mix · Stage · Quote 1-2 · Counter-evidence · Destination surface · Focus area; then barrier × stage |
| 10 | Objections | Buying | Objection (verbatim) · Count · Counter-evidence · Flag · Say back · Placement · Source detail |
| 11 | Trust breakers | Buying | Brief on top; Moment · Count · 1★ share · Where it fires · Quote 1-2 · Source detail |
| 12 | Product signals | Action | ID (PS-##) · Kind (Fix / Protect / Build) · Signal · Theme · Count · Lead quote · Supporting entry #s · Meaning · Iteration to make · Focus area · Priority (1-3) · Linked hypothesis |
| 13 | Monetization signals | Action | Money brief on top; ID (MS-##) · Signal · Theme · Count · Evidence · Lead quote · Supporting entry #s · Implication · Seeded experiment · Focus area · Linked hypothesis |
| 14 | Experiments | Action | ID · Focus area · Problem · Solution · Impact · Primary metric(s) · Guardrail metric(s) · Reach · Impact (1-3) · Confidence · Effort · RICE score · Source quote · Status · Relation |
| 15 | Language bank | Copy | Phrase · Kind (hook / repeated / metaphor / jargon swap) · Count · Source |
| 16 | Headlines | Copy | Headline · Source quote · Signal tag · Priority (1-3) · Source detail |
| 17 | Ad angles | Copy | Angle · Insight · Persona · Hook · Proof quote · Awareness level |
| 18 | Positioning | Copy | Current promise (verbatim) · Where it is off · Alternative promise 1-3 · Count · Quote |
| 19 | Raw quotes | Evidence | Quote · Mode · Source type · Source detail · Signal tag(s) · Intensity · Persona · Rating/upvotes · Theme · Notes |
| 20 | Theme counts | Evidence | Theme · Entries · per star 1-5 · share of 1-2★ · per period (when the data covers it, with the base) — live COUNTIFS on tab 21 |
| 21 | Coded entries | Evidence | Every meaningful entry: ID, date, country, rating, version, text, one 0/1 column per theme, persona, job, stage, buying role, intensity |
| 22 | Theme rules | Evidence | Theme · Rule (regex) · Hits read to check it · Known misses (keyword-coded corpora only) |

**23 Evidence update** (second run only, when an earlier worksheet
exists): earlier ID · earlier hypothesis · theme(s) · new evidence ·
verdict (Strengthened / Holds / Weakened / Dropped).

RICE score = (Reach × Impact × Confidence) / Effort; flag 9+ as
Prioritized. IDs link across tabs: a Product or Monetization signal names
the RMA-### it seeds; an Objection's placement names its RMA-###.

**Companion files (always):**
- `voc-report.md` — the full synthesis, sections 00 to 18 in order,
  quotes verbatim
- `voc-language-bank.csv` — columns: phrase, kind, count, source

**Output method:**
- Generate a CSV for each tab, then use the `xlsx` skill to combine
  into a single .xlsx workbook
- OR if Google Sheets MCP is connected, write directly to a new sheet
  and return the link
- Name the file: `[AppName or Category]-Customer-Research-[YYYY-MM-DD].xlsx`

**Worked example:** the app and its rivals, in this repo's `research/voice-of-customer/`.
---

## Quality Checks

Before finalizing output, verify:

- [ ] Every quote in tab 19 Raw quotes is verbatim — not summarized
- [ ] Mode + Source Type columns are filled for every row (never blank)
- [ ] Signal tags are from the approved taxonomy (no new tags invented)
- [ ] A JTBD statement exists and is grounded in quotes, not invented
- [ ] Headline Bank contains zero marketing jargon that wasn't in the
      source material
- [ ] Every hypothesis in tab 14 Experiments names a focus area, primary metric, AND
      guardrail metric — a primary-metric win must never quietly create
      a loss elsewhere
- [ ] Every hypothesis cites a specific quote or metric gap — none are
      guesses (and if one is, Confidence = 1 or it's cut)
- [ ] Objection Map has at least one response copy per objection
- [ ] The brief sections (01, 02 portrait, 04, 06, 11, 05 secret hopes, 13 money brief) are written in second person ("Your user feels...")
- [ ] No tab name and no card label holds "and" or "&": one idea each
- [ ] Pains (03) hold the problem the app is hired for, never complaints; complaints are Fix rows in 12 Product signals
- [ ] Every Product signal and Monetization signal ends in an iteration or a seeded experiment and one of the 11 focus areas
- [ ] Fears, Buy barriers, Objections and Trust breakers do not repeat each other (Step 4, the four lines)
- [ ] For interview transcripts: only customer-side quotes are included
- [ ] For support tickets: PII has been stripped from all quotes
- [ ] Competitor quotes are used for patterns and differentiation — never
      framed as copy to clone
- [ ] Every file was read in full — or the unread ones are named and the
      run stopped
- [ ] Every claim has a count and 2–5 sourced quotes
- [ ] Anything under 3 mentions is labelled "weak signal"
- [ ] Empty sections say "No data" — nothing filled in to look complete
- [ ] Noise counts reported per source
- [ ] Every competitor-derived synthesis line is marked [COMP]
- [ ] Repeated-phrase counts were computed in code, not estimated
- [ ] Objections without counter-evidence are flagged
- [ ] Thin sections state their base ("33 of 4,844 reviews")
- [ ] 10 messaging angles span more than one awareness level
- [ ] Positioning gut check names the current promise verbatim and gives
      a data-backed alternative
- [ ] Every meaningful entry is in tab 21 Coded entries; every count in
      every tab comes from it
- [ ] Personas were assigned only where the writer says who they are; the
      number of entries with no persona is stated
- [ ] Any install-share estimate is labelled judgment, with the onboarding
      question that would replace it
- [ ] No sensitive group (disability, health, children, age) is proposed as
      an onboarding question or an offer rule
- [ ] Each persona has a job statement with a cited "without" clause where
      an entry names a constraint, and outcomes split desired vs achieved
- [ ] Every purchase driver and barrier has a count, a journey stage and a
      destination surface; price barriers were checked against the live paywall

---

## Source-Specific Mining Tips

**Reddit:**
- Prioritize comments with 10+ upvotes — they represent consensus voice
- Reply threads showing debate often contain the sharpest OBJECTION signals
- Negative threads (complaints, "is X worth it") are the richest sources

**App Store / Google Play:**
- 1-star and 2-star reviews = CHURN_REASON and OBJECTION gold
- 5-star reviews = OUTCOME and TRUST_SIGNAL language
- Reviews mentioning specific features reveal DESIRE at feature level —
  useful for onboarding activation copy
- Reviews mentioning price, trials, or "subscription" = PRICE_SIGNAL for
  Focus Area 4 (Pricing & Packaging) tests

**Trustpilot / G2 / Capterra:**
- G2 and Capterra include reviewer role/company size — segment by this if
  the client has a B2B or prosumer audience
- "Pros" sections = DESIRE + OUTCOME; "Cons" sections = OBJECTION + CHURN_REASON
- "What problems is the software solving?" fields = pure PAIN + JTBD language

**Customer Interview Transcripts:**
- Long pauses, backtracking, or self-correction often signal unresolved
  tension — flag as OBJECTION or fear signals
- Unprompted stories ("I used to...") are strong TRIGGER and PAIN signals
- Tag quotes with the interview date if provided — voice evolves over time

**Customer Support Tickets:**
- High-frequency complaint clusters = the objections your paywall/onboarding
  isn't answering — map these directly to copy gaps
- Tickets about billing/cancellation = CHURN_REASON + PRICE_SIGNAL (use for
  win-back copy and Focus Area 11 retention offer tests)
- Tickets requesting features = DESIRE (use for onboarding value prop framing)
- Unresolved tickets from churned users are the highest-signal source in
  this category

**Competitor Feedback:**
- Their 1-2 star reviews = unmet desires and objections your client's
  paywall can answer explicitly (COMPARISON + differentiation copy)
- Their 5-star reviews = the persuasion triggers and outcome language that
  the category responds to — study the pattern, don't clone the copy
- Mine multiple Tier 1 competitors to confirm a pattern before it earns
  Confidence 3 in a hypothesis

---

## Category-Specific Reddit Sources

Load the relevant reference file based on app category for pre-approved
subreddit lists and search strategies:

| App Category | Reference File |
|-------------|---------------|
| Health & Fitness | `references/reddit-health-fitness.md` |
| Productivity & Habits | `references/reddit-productivity.md` |
| Finance & Budgeting | `references/reddit-finance.md` |
| General / other categories | Search Reddit directly: start with `r/apps`, `r/androidapps`, the app-specific subreddit, and category keyword searches |

If no reference file exists for the category, search Reddit directly
and document which subreddits were mined in a "Sources" row at the
top of tab 19 Raw quotes.

---

## Client-Ready Framing

When delivering the worksheet to a client, lead with the Top 5 insights
(tab 00 Summary), then this one-paragraph summary:

> "We mined [N] customer quotes across [sources — e.g. Reddit, App Store,
> 3 interviews, 2 competitors] about [category/app]. Core job-to-be-done:
> [one clause]. Key finding: [one sentence on dominant PAIN]. Top experiment
> opportunity: [one sentence from the highest-RICE hypothesis]. This
> language should replace [current copy] on the paywall."

Keep it to 3-4 sentences max. Founder-to-founder tone. If intake materials
were missing (see the framework's Step 0 checklist), note it in one line —
gaps change how much confidence the hypotheses carry.

---

## Notes

- Never hallucinate quotes. If content can't be fetched, ask the user to
  paste it directly.
- Do not sanitize the language. "This app is garbage unless you pay"
  is more useful than "Users expressed dissatisfaction with the paywall."
- When multiple source types or modes are provided in one session, combine
  all quotes into a single Raw quotes tab — the Mode and Source Type columns
  distinguish them.
- For mixed-source workbooks, note total quote count per source type in
  the executive summary so the client can see where the data came from.
- This skill produces research and hypotheses; it does NOT build the full
  roadmap, write Hypothesis & Impact Briefs, or run experiments — hand
  those off to `paywall-onboarding-cro-framework`.