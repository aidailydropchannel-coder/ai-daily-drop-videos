# AI Daily Drop: strategy and timetable

## Goal
Grow a faceless AI tools & tech news channel to the YouTube Partner Program as fast as possible, for free,
until the numbers show growth. Do not spend money on tools until the owner decides the channel is working.
YPP entry until 31 Jan 2027: 1,000 subscribers + 4,000 watch hours (12 months) or 10M Shorts views (90 days).
From 1 Feb 2027 new applicants need 8,000 watch hours (365 days) or 20M Shorts views (90 days).

## Target audience
- English-speaking viewers, 18-34, students and young professionals who use ChatGPT/Gemini/Claude and want free tools
  that save time or make money. Core regions: US, UK, Canada, Australia (highest ad rates) plus India/Pakistan/Philippines
  (huge AI-curious Shorts audiences).
- What they care about: "can I use this today, is it free, what does it do for me". Not deep technical detail.
- Write for a 16-year-old's vocabulary, a busy adult's patience.

## How the Shorts algorithm decides reach (research, Nov 2026)
- Every new Short is shown to a small test audience in the Shorts feed; reach widens only if those viewers watch
  instead of swiping, then it is shown to bigger groups. Subscriber count matters little.
- Signal 1: **viewed vs swiped away** (decided in the first 1-2 seconds). Benchmarks: 70%+ viewed = viral territory,
  ~50% average, under ~30% the Short dies.
- Signal 2: **average percentage viewed** (completion, re-watches count). 70%+ excellent, 50-70% gets pushed, under 30% stops.
- Then: shares, comments, likes, subscribing after watching.
- So: the first frame + first sentence are the whole game; shorter Shorts finish more often; endings that loop back
  into the start get re-watched.
- "Viewed vs swiped away" is only in YouTube Studio (not Metricool). Metricool gives views + average view duration ->
  use retention_pct = avg_view_s / length_s as our main quality score.

## Video rules that follow from this
- Length **25-35 s** (shorter than our first video's 36.6 s). 5-7 scenes.
- Frame 1: moving footage + the big claim on screen. Sentence 1: the payoff ("ChatGPT can now make GIFs"), never an intro.
- Pattern interrupts: a new shot every 2-3 s, flash + whoosh on cuts, captions word by word.
- Last line flows back into the first (loop) or asks a question that invites a comment.
- One topic, no filler. If a sentence can be cut without losing the point, cut it.

## Posting plan (free: Metricool free plan = 20 posts/month) - updated 22 Nov 2026
**4 Shorts (Tue-Fri) + 1 long video (Sunday) per week.** Shorts views do not count toward the 4,000 watch hours,
so the weekly long video is what moves us toward monetization.

| Day (PKT) | What | Made by | Goes live |
|---|---|---|---|
| Mon 23:34 | Short: Free AI Tool #N | nightly run | Tue 16:00 |
| Tue 23:34 | Short: ChatGPT/Gemini trick | nightly run | Wed 16:00 |
| Wed 23:34 | Short: 3 AI Tools You Missed #N | nightly run | Thu 16:00 |
| Thu 23:34 | Short: biggest AI news people use + **weekly report** | nightly run | Fri 16:00 |
| Sun 10:40 | **Long video: "AI News This Week" #N** (4-6 min, 3 thumbnail options) | weekly long-video task | Sun 21:00 |
| Wed + Sat night | growth analysis (vidIQ credits, fixes) | growth analysis task | - |

- 16:00 PKT for Shorts (the slot test is over: ~5x the views of 04:00).
- Sunday 21:00 PKT for the long video (= 16:00 UK / 11:00 New York / 21:30 India: Sunday is a high-viewing day for
  long-form; to be tested against performance once we have 4+ episodes).
- Monthly budget: ~17 Shorts + 4-5 long videos = 21-22 in long months. If the 20 are used, the long video gets the slot
  and the month's last Short is made + committed but uploaded by hand in YouTube Studio.
- Every thumbnail (long + Shorts) follows channel/thumbnail_playbook.md.

## Free tools only (current stack)
Claude (scripts, research, editing, analysis) - Kokoro voice (free, local) - Pixabay stock (free) - GitHub (free, robot +
storage) - Cloudinary free (archive) - Metricool free (20 scheduled posts/month + analytics).
If growth is proven later: Metricool Starter for daily posting, or a free YouTube Data API project once Google's free
compliance audit is approved (unaudited API uploads are locked to private, so it cannot be used before that).

## Growth levers to test (record results in learnings.md)
- Hook styles: shock-claim, question, you-can-now, number, vs, warning.
- Topics: ChatGPT/Gemini/Claude features vs new startup tools vs phones/hardware vs money stories.
- Voices: 3 rotating; if one clearly wins over 10+ videos, use it more.
- Length: 25 s vs 35 s.
- Later: one 6-10 min long video per week (watch hours for YPP); cross-post the same Shorts to TikTok/Instagram
  through Metricool (counts against the same 20 posts, so only once there is room).

## Update 2026-11-21 (after weeks 1-2: ~1,900 views, 1 subscriber, only 6-10% engaged views)
- Diagnosis: viewers swipe in the first second (empty/blurry first frame, headline faded in, generic stock footage that
  did not show the product, niche topics). Fixed: instant headline at frame 0, official product images allowed,
  voice 1.15x, 25-28 s, every Short at 16:00 PKT, broad topics.
- Series for a reason to subscribe: number recurring formats in titles/thumbnails, e.g. "Free AI Tool #7",
  "3 AI Tools You Missed #4". Keep the series names consistent.
- Weekly plan (4 Shorts + 1 long video, inside Metricool's 20 free posts):
  Tue: Free AI Tool #N | Wed: ChatGPT/Gemini trick | Thu: 3 AI Tools You Missed #N | Fri: biggest AI news people use |
  Sun: long video "AI News This Week".
- The growth analysis task (Wed + Sat nights) reviews this plan every few days and may change it based on data.

## Update 2026-11-25 (growth analysis: ~2,350 views; subs misread, real total ~3)
- Biggest problem now: reach. Engaged views rose to ~27% but new Shorts stall at 13-150 views (avg viewed 38-52%).
- First second: brand name in a big scene-0 pill + in the first spoken words; bright scene-0 footage (engine now lifts
  brightness/saturation). End CTA names the next numbered episode.
- Funnel: Shorts -> weekly long video (watch hours + 2 subs from 37 views on L001). Owner can link each Short to the latest
  long video with YouTube's "Related video" field (Studio only; Metricool cannot).

## Update 2026-11-28 (growth analysis: ~2,580 views; subs misread, real total ~3)
- Pattern over 13 Shorts: <= 27 s Shorts average 56% viewed, 28-29 s 48%, 31-37 s 43%. New length target **22-25 s**
  (~62-70 words). Best so far: 012 "Free AI Tool #1" at 25.1 s = 65% viewed.
- Engine: headline lines now have a dark outline + soft dark band so they stay readable on the brighter footage.
- 3 AI Tools You Missed: lead with the broadest item and give it ~half the video; the other two get one line each.
- Topic angle to test (from niche outliers, signal only): one free product + a concrete result for a named group
  ("for students", "for your job interview", "for office work").

## Update 2026-12-02 (growth analysis: ~2,724 views; subs were misread as ~29, real total ~4)
- Reach is the problem: ~36 views a day, Shorts stall at 14-160 views, 10-29% engaged. ~30% of Shorts views come from
  YouTube search by product name -> keyword-first titles matter.
- Voices: Shorts use am_michael + bf_emma; bm_george (lowest engaged % in every week) narrates only the Sunday long video.
- Brand variety: max 2 Google/Gemini Shorts in a row; aim to cover ChatGPT, Meta apps, YouTube/TikTok, Claude, phones.
- End line: <= 12 words, loops back to the hook word + "Follow AI Daily Drop." (next-episode info in the description).
- Scene-0 shot must look different from every Short of the last 7 days (no repeated stock "woman with phone").

## Update 2026-12-05 (growth analysis: ~2,770 views, 4 subscribers)
- The Shorts feed stopped testing our Shorts (2 feed views in 7 days). Search on product names is the only steady source.
- Biggest lever: stop looking like a template. Each Short opens on the REAL thing (AI result or official product image),
  sharp and bright, and changes on screen within 1 s; accent colour, headline position and scene order rotate per video.
- DEMO ("show the result") is the lead format: 018 was the only new Short with feed-like early views (1 video, a signal).
- YouTube's inauthentic-content policy (template-looking, interchangeable videos are not monetizable) is now a design
  constraint: every video needs a visible point of view (a real result we made, a real test, a clear verdict).
- Measure with engaged views, viewed-vs-swiped (Studio) and new subs (YTEV05 / vidIQ), never YTEV01 sums.

## Update 2026-12-12 (growth analysis: 2,909 views, 5 subscribers)
- We are a search channel for now: 90% of views from YouTube search, Shorts feed ~1 view a day. Titles = the exact words people type;
  evergreen "do X with <app> free" results beat one-day news. NEWS only for big consumer apps.
- First second: frames at 0 s and 1 s were identical in 7 of 7 recent Shorts. The engine now cuts scene 0 to a 2nd clip at 1.0 s
  (`hook_cut`); every Short must use it.
- Brand mix: max 1 Google/Gemini Short a week (Gemini Shorts: 10-14 views; ChatGPT/Instagram: 44-777).
- Long tutorials: intro <= 10 s, no sting/promise before step 1, show the real app screen from the first seconds (L002 lost the
  average viewer at 26 s of 283 s = 9.5%, vs 36.6% for L001).

## Update 2026-12-16 (growth analysis: 3,115 views, 5 subscribers)
- The Shorts feed started testing us again (92 feed views in 6-15 Dec, 95% viewed) after 022 Canva Cora: official moving product
  video at frame 0 + a change inside 1 s + a broad brand + "free". That is now the model Short.
- The 2-8 s stretch matters as much as frame 0: 021 lost viewers at 6 s after cutting to a dark grim "before" shot. Keep the first
  8 s bright and pleasant; the render warns on a dark run.
- Subscribers stuck at 5: every end line gives a reason to follow ("a free AI tool every week").
- Title style from outliers (signal): concrete task + Free + an honest no-catch note ("No Watermark", "On Your Phone").

## Update 2026-12-19 (growth analysis: 3,195 views, 6 subscribers)
- Biggest problem: the Sunday tutorials get almost no views (L003: 3 in 5 days, L002: 36 in 12 days) while Shorts reach ~3,000.
  Funnel fix: the Sunday tutorial topic now comes from what our best Shorts already cover (Canva AI, ChatGPT free, free AI on your
  phone), Shorts on that topic name the tutorial in the description, and the owner links them with Studio's "Related video".
- Gemini/Google is a pattern now (12 Shorts, median 45 views vs ChatGPT 83, other brands 156): max 1 every 2 weeks.
- The frame-0 claim must be a gain or loss for the viewer, not a feature spec (024 "old voice is gone" 81% vs 023 "now in Korean" 38%).

## Update 2026-12-23 (growth analysis: 3,383 views, 6 subscribers)
- Tutorials: 3 of 3 aimed at big head keywords (ChatGPT free, AI tools for students, Canva AI) and got 36 / 4 / 8 views. From L005 the
  Sunday tutorial targets a NEW feature (last ~6 weeks) of a brand our Shorts cover, where few tutorials exist yet, title
  "How to Use <Feature> (<Brand> 2026 Tutorial)". Retention is fine now (L004 21.7%); reach is the problem.
- Shorts titles (pattern, non-Google): a task the viewer can do ("Free AI Edits Your Photos", median ~145 views) beats a result story
  ("Turned Pigeons Into a Dragon", median ~29). Same brand: Canva Cora 158 vs Dream Lab 5. Search = 74% of views.
- Trending formats among small channels this month (vidIQ outliers): ChatGPT "secret codes" lists, OpenAI Skydive, free phone tools
  with "No PC, No Watermark". Never copy; use as topic signals.


## Update 2026-12-26 (growth analysis: 3,656 views, 8 subscribers)
- Pattern: news Shorts stop getting views after ~1 week (022, 024, 012, 011, 010 flat since 23 Dec); only lasting how-to's keep growing
  (026 "edits your photos" +53 in week 2, 018 Christmas card +15 in week 3, tutorial L004 +23). Search = 62% of views.
- New pillar **"Evergreen how-to"** on Thursdays (the Wed-night run, DEMO style): an everyday task + a free phone AI + the result,
  title = the exact search phrase ("How to Fix a Blurry Photo With Free AI"). 3-week test from 31 Dec; compare week-2/3 views with news.
  Weekly plan from now: Tue DEMO (new feature shown), Wed NEWS, Thu EVERGREEN HOW-TO, Fri NEWS.
- Best start ever: 028 "ChatGPT Now Has 15 New Voices, Even on Free" (111 in ~3 days): number + gain + Free + everyday brand.
  ChatGPT voice is our strongest cluster (024, 028, 030) -> suggested topic for the next tutorial.
- Shorts feed views doubled (53 -> 101 a week). Desktop-only features underperform (027 61 views): prefer phone features.
- YouTube "Shorts series" (seasons/episodes, Sep 2026) is for YPP channels only: not available to us yet. Public playlists are the
  free substitute (owner, in Studio, optional).
- January: 17 Shorts + 5 Sundays = 22 posts; the Thu 28 + Fri 29 Jan Shorts are hand uploads.

## Update 2026-12-30 (growth analysis: 3,867 views, 8 subscribers)
- Biggest problem: subscribers flat (0 new in 5 days, 0.21% of views); views come in bursts after one good Short, then decay.
- Thursday evergreen how-to becomes a numbered series **"Free AI Fix #N"** (title: search phrase first, then "| Free AI Fix #N"; CTA
  promises the next number next Thursday) = a reason to follow. 3-week test with the how-to format; judge on subscribers per video.
- Concept features (AI agents talking to each other, 029: 19% engaged) need one task the viewer can do today, or skip them.
- The "hazy 1 s frame" was our 0.12 s cut flash; check clips at 1.3 s. No engine change.
- Official (YouTube, Jun 2026): posting frequency has virtually no relationship with views; breaks are not punished.

## Update 2027-01-02 (growth analysis: 4,536 views, 9 subscribers)
- 031 Google Photos Recap 2026 (how to find it) = 636 views in 3 days, 439 from YouTube search: the best Short ever came from a
  search moment, not from a new look. New latest.md rule 18: one Short a week targets a phrase people search this week
  (calendar Jan-Feb inside). Rule 5 (Google limit) does not block a search-moment how-to.
- Tutorials lose viewers in the first 20 s (L005 7.9%): new rule I, the answer in the first 20 s.
- Pillars unchanged; DEMO Tue, Free AI Fix Thu, NEWS Wed/Fri, with one of them a search moment each week.
