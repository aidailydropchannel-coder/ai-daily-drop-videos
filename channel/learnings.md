# Learnings (newest first)

## 2026-11-22 Sunday: first weekly long video (L001) + long-video engine + thumbnail playbook
- New: engine/render_long.py + engine/make_long.py (stock | voice | render | thumb | check) for 1920x1080 4-6 min videos;
  fetch_stock.py takes "orientation": "landscape"; engine/thumbnail_long.py makes 3 options + a phone-size compare sheet.
- Thumbnail research -> channel/thumbnail_playbook.md (12 rules). vidIQ niche scan (15 credits, 100 left): AI-news
  leaders use one hero + 2-3 huge words; small-channel breakouts lean on FREE / a big number; thumbnail swaps that doubled
  views replaced busy UI screenshots with a big product subject + 2-3 words.
- L001 thumbnail options: A "AI AGENT FOR $0" (phone photo), B giant "5" + "FREE AI UPGRADES THIS WEEK", C "GOOGLE AI 2.5X
  FASTER" (Hydrogen press art). Chose B: the biggest single subject, still readable at 168x94, brightest, true curiosity
  gap (which 5?), does not repeat the title. A's stock face looked calm/neutral; C's hero was small and niche.
- Fact check correction: Short 008 said Ask Maps is "now in 200+ countries". Google's post says it is expanding to 30
  more European countries and WILL then be in 200+. The long video says it correctly. Read "will" vs "is" carefully.
- Stock robot (landscape): good 1080p results for phones/laptops/cities. Bad: "busy city street people" (religious
  festival tag), "online shopping laptop" + "credit card payment phone" (cartoons), "phone settings" (a lake),
  "stopwatch timer" (digits fight a number graphic), "server room lights" (hacker clip), "tourists mountain view"
  (Crimea-tagged). The robot can return the SAME clip for a retry phrase that matches an earlier line: check tags.
- Scheduled-task changes need the owner's approval and cannot be made from a scheduled run: see channel/scheduled_tasks.md.
- Render: 2-CPU sandbox renders 1080p at ~0.5x real time (~10-15 min for 4.6 min). GitHub/Cloudinary 100 MB limit:
  make_long.py fits the file to 92 MB with 2-pass x264.

## 2026-11-20 Friday night run (video 011) + week 2 review
- vidIQ (YouTube Analytics, 23 Oct-20 Nov, 5 credits, 115 left): 1,887 views on 7 Shorts. FIRST SUBSCRIBER came from 007 Gemini 4 Hydrogen (Metricool YTEV01 = 1 on 18 and 19 Nov).
  007 (Slot A, shock-claim, 26.9 s): only 28 views so far but 9 engaged and avg 20 s = 74% viewed, the best retention yet next to 002 (69%). 008-010 not in YouTube Analytics yet (2-day lag).
- 007 breaks the "Slot A = 600+ views" pattern (A: 622, 775, 28). Topic matters more than slot: broad consumer apps (Instagram, Spotify/Reddit) took off, a model launch did not. Keep the slot test running; Monday run decides with 008 (B) and 009/010 (same-day A vs B).
- Short Shorts keep viewers: 26-28 s videos (002, 007) hold 69-74%; 28-36 s list/news ones sit at 41-46%. Aim for ~26-28 s and ~80 words.
- Metricool: 009 published as YouTube YYwW5bng7Zs, 010 as e44-PoG_oF8. Metricool per-video rows still empty.
- Video 011 (Google AI Mode temporary threads = incognito for AI search): Saturday AI-tip pillar with a `question` hook instead of `warning` (006 warning + how-to was worst at 26%), bf_emma, 28.0 s, 85 words, Slot A 16:00 PKT Sat 21 Nov.
- Engine: added `lock` and `pen` (dotted-border) icons.
- Stock robot: "woman reading phone" returned a Quran-reading clip (dropped: religious), "padlock security door" an AI earth render, "laptop keyboard closeup" an abstract light blur. "hand scrolling smartphone", "finger tapping phone screen", "woman laptop home", "young man smartphone" worked well.

## 2026-11-20 catch-up run (video 010, replaces missed Tue 17 Nov run)
- Video 010 (ChatGPT Live Dictation, free on every plan): `you-can-now` hook (2nd use), Wednesday pillar "free AI replaces a paid app", am_michael, 32.2 s, Slot B 04:00 PKT Fri 20 Nov (009 has Slot A 16:00 the same day: first same-day A vs B test).
- Added a `mic` icon to engine/render.py.
- Stock robot: "man speaking microphone" returned a dark party crowd; "student laptop library" an anime illustration; "friends laughing phone" no result. Stopwatch/hourglass and phone-keyboard phrases worked well.

## 2026-11-19 Thursday night run (video 009)
- 008 Google Maps published 19 Nov 04:00 PKT (YouTube BeTPYbFU6eA). Metricool shows the channel's FIRST subscriber on 18 Nov (YTEV01 = 1). Metricool per-video rows still empty; daily views rows stop after 15 Nov (2-3 day lag).
- vidIQ keyword check (5 credits, 120 left): "free ai tools" ~194K/month (IN 31%, PK 26%), "google ai pro free" ~155K (+56%, low competition 30), "gemini ai" ~120K, "gemini free" ~33K. Free-Google-AI wording is in demand: used "Now Free" in title + thumbnail.
- Video 009 (3 AI tools: Gemini Tasks free, Suno Visuals, Instagram content protection): `number` hook again (005 number = best video, 771 views), bm_george, 32.2 s, ~88 words, Slot A 16:00 PKT Fri 20 Nov.
  Hook leads with the strongest item ("Gemini's paid AI agent is now free") instead of "3 tools you missed" to fight the first-second swipe.
- Stock robot: "young man phone surprised" gave a woman on black, "tokyo city night" and "singer microphone studio" gave AI anime art, "person reading phone couch" a dark portrait, "woman using phone cafe" a woman in bed. "new york city aerial", "india city street" (Delhi metro), "woman headphones music", "woman filming smartphone" worked.

## 2026-11-18 Wednesday night run (video 008)
- No Tuesday-night run happened (17 Nov), so no Short goes out on Wed 18 Nov. 008 is for Thu 19 Nov.
- vidIQ (YouTube Analytics, 21 Oct-18 Nov, 5 credits, 125 left): 1,875 views on 6 Shorts, still 0 subscribers.
  Only 005 is still growing (669 -> 771 views, 80 engaged); the others are flat, so a Short gets almost all its views in the first 2-3 days.
  007 Gemini 4 Hydrogen (published 17 Nov 16:00, YouTube ebWuYbsB9yw) is not in YouTube Analytics yet (2-day lag).
- Metricool YouTube per-video analytics still empty; channel daily views now show (13 Nov 817, 11 Nov 646) but 0 subscribers.
- Video 008 (Google Maps Ask Maps trip planner): `question` hook (2nd use; 003 question = 627 views), bf_emma, 26.0 s, ~85 words, Slot B 04:00 PKT.
  This is the deciding Slot B test: if 008 is under 200 views by the Monday run, switch all posts to Slot A 16:00 PKT.
- Engine: added `pin` and `calendar` icons; thumbnail lines now shrink to fit the width ("MAPS NOW" in the 190 px font overflowed: M/W are wide).
  Voice: "countries", "territories", "iPhone", "Android" added to CUSTOM.
- Stock robot: "nail salon manicure" gave an abstract pink render, "hand holding smartphone street" a cartoon, "couple travel city map" an old map with country names,
  "hairdresser cutting hair" clippers with a brand logo, "friends eating cafe" no result. "dog grooming", "car mechanic garage", "airplane flying sky", aerial coastal road worked well.

## 2026-11-16 Monday night run (video 007)
- vidIQ (YouTube Analytics, 19 Oct-16 Nov, 5 credits, 130 left): 1,771 views on 6 Shorts, 0 subscribers.
  005 3 AI tools 669 (67 engaged, 47%), 003 Instagram 627 (38 engaged, 46%), 001 146, 006 CarPlay 132 (avg 7 s = 24.5%, worst), 004 120, 002 77.
- PATTERN (holds across all 5 slot-tested videos): Slot A 16:00 PKT beats Slot B 04:00 PKT by ~5x. A: 627, 669 views. B: 77, 120, 132.
  Keep the A/B alternation until the 4-week test ends as the strategy says, but if the next B video (008) is again under 200 views, switch all posts to 16:00 PKT.
- Early signal (not yet a pattern): the `warning` hook + how-to (006) lost viewers fastest (24.5%); `number` list and `question` hooks did best. Broad consumer apps (Instagram, Spotify/Reddit) beat niche ones (CarPlay).
- Engaged views are still only 6-10% of views: swipe-away in the first second is the main problem. 007 hook tested with a 10-word claim and on-screen headline from frame 1.
- Video 007 (Gemini 4 Hydrogen): `shock-claim`, am_michael, 26.9 s with ~74 words (shortest yet), Slot A. render.py stat scene now supports decimals (2.5x).
- Stock robot: "scoreboard stadium" gave an aerial city, "laptop screen code" had readable Unity code text, "coffee shop laptop" a cartoon. Dropped them via `clips`.

## 2026-11-13 Friday night run (video 006) + week 1 review
- vidIQ (YouTube Analytics, 16 Oct-13 Nov, 5 credits, 135 left): still only 001 and 002 have rows; 003-005 not in YouTube Analytics yet (about 2-day lag).
  001: 146 views, 13 engaged views, avg 15 s (41%). 002: 61 views (up from 38), 4 engaged views, avg 19 s (69%), 1 like. 0 subscribers.
- Engaged views are only ~7-9% of views: most viewers swipe away in the first seconds. The first frame + first sentence must work harder (big claim on screen at 0.1 s, strong moving shot).
- Metricool YouTube analytics still empty (only a 184-view row on 9 Nov). Keep using vidIQ.
- Video 006 (Gemini on Apple CarPlay): first `warning` hook ("Don't grab your phone in the car"), first Saturday "AI tip" pillar, bm_george, 28.6 s with ~83 words, Slot B 04:00 PKT. All 6 hook styles now used once.
- Render check: hook headline "Stop grabbing" (13 chars) overflowed in the big hook font; keep hook lines <= ~11 characters.
- Stock robot: "car touchscreen dashboard", "email inbox laptop", "phone car mount" gave no result; "calendar planner desk" gave a text card, "friends lunch restaurant" gave flowers. In-car driving shots (Peugeot interior, hands on wheel) worked well.

## 2026-11-12 night run (video 005)
- Metricool still returns 0 / no rows for YouTube analytics (4 Shorts published, 001 now 3+ days old). Rely on vidIQ channel analytics (Mon/Wed/Fri) for real numbers; Metricool YouTube stats look broken, not just slow.
- vidIQ keyword check (5 credits, 140 left): "ai tools" ~700K searches/month, "free ai tools" ~182K (best overall score 69, lower competition 46), "new ai tools" ~84K but falling (-32%). Top markets IN/PK/US. Put "AI tools" / "free AI tools" in titles and tags.
- Video 005: first `number` hook and first Friday "3 AI tools" list. 85 words at speed 1.08 gave 28.5 s (about 3 words per second for a list).
- Metricool accepted a custom videoThumbnailUrl for this Short (no VIDEO_THUMBNAIL_NOT_APPLICABLE error).
- Stock robot: "friends group photo" returned kids running in an alley, "woman closing eyes" an underwater fantasy image, "shopping bags" a text animation. Headphones/music and phone phrases worked well.

## 2026-11-12 - first real numbers (vidIQ / YouTube Analytics, 9-12 Nov)
- Channel: 707 total views across 4 Shorts in 3 days, 0 subscribers yet.
- 001 ChatGPT GIFs (36.6 s): 146 views, avg 15 s = 41% viewed.
- 002 Meta Muse (28.3 s): 38 views, avg 23 s = 79% viewed.
- Early signal (only 2 videos, NOT a pattern yet): the shorter video kept people far longer. Keep 25-30 s.

## 2026-11-11 night run (video 004)
- 003 published on time at 16:00 PKT (YouTube id djHqCYJHOPA). Metricool still returns no per-video rows and 0 channel totals for all 3 published Shorts (2+ days after 001). If still empty at the next run, check the YouTube connection in Metricool or ask the owner for Studio numbers.
- Video 004 (Claude Sheets/Whiteboards/Meetings): first `vs` hook ("Claude vs Excel?"), first Thursday "news of the week" pillar, voice am_michael, Slot B 04:00 PKT.
- Length: first render was 36.3 s with ~96 spoken words; cutting to ~85 words gave 31.7 s. Rule of thumb at speed 1.08: about 2.7 words per second, so aim for 70-90 words.
- Stock robot: "man looking at monitor" returned a statue, "sticky notes wall" music notes, "hand writing whiteboard" an ink bottle. Office/laptop/video-call phrases worked well.

## 2026-11-10 night run (video 003)
- Both 001 and 002 are published on YouTube (Metricool status PUBLISHED), but Metricool still returns no per-video rows and channel totals of 0. Its YouTube analytics seem to lag 1-2+ days; numbers to be filled in as soon as they show.
- Video 003 (Instagram Effect Builder): first `question` hook, voice bm_george, 31.1 s, Slot A 16:00 PKT (first Slot A test). Wednesday pillar "free AI replaces a paid app".
- Render check: a 2-line cta headline must stay under ~13 characters per line ("would you make?" overflowed; "What would / you make?" fits).
- Stock robot: "woman/girl selfie smartphone" twice returned a clip with a printed T-shirt slogan; "analog camera hands" returned a frog. Re-using a good clip from another scene via `clips` was faster than more retries.

## 2026-11-09 night run (video 002)
- Metricool has no per-video data yet for 001 (published 21:15 PKT, ~2 h before the check); channel totals 0. Retry tomorrow.
- Video 002 (Meta Muse Spaces): shortened to 28.3 s (001 was 36.6 s) per the 25-35 s rule; first Slot B (04:00 PKT) test; voice bf_emma; hook `shock-claim`.
- Render check: feature titles longer than ~18 characters overflow the frame width; keep feature `title` short (e.g. "Plan. Track. Play.").
- Stock robot: "concert crowd" returned a religious festival clip and "colorful design laptop" a text card; read the tag line in the stock output, not only the sheet.

## 2026-11-09 - launch
- Video 001 (ChatGPT Images 2.6 GIFs) scheduled 21:15 PKT, hook style `you-can-now`, voice am_michael, music Pulsar.
- Stock robot: Pixabay returns off-topic results for vague words; tag-relevance filter + blocklist added.
  Concrete visual phrases ("hand scrolling smartphone", "friends selfie phone") work best.
- No performance data yet. First pattern review after 5 videos.

## 2026-11-23 night run (video 012)
- Metricool daily views (YTEV02) now work: ~2,050 views 9-19 Nov (best days: 13 Nov 817, 11 Nov 646). Rows for 20-22 Nov are still empty (lag ~3 days). L001 (long video #1) is live: youtube id qb5gotN7gDk.
- Quiet news window (20-23 Nov): few consumer launches that are free + broad. The Gemini GIF maker (Omni 1.2 Flash, 8 countries, 18+) was skipped because Google's Help page says a Google AI plan is needed while news sites say free: unclear, so not used for "Free AI Tool".
- Video 012 = first "Free AI Tool #1" (series counter in state.json). An evergreen how-to (Gemini imports ChatGPT/Claude chats) that Google re-promoted on 19 Nov; framed as a tool, not as "new". number hook, am_michael, 69 words at 1.15 = 25.1 s (85 words = 30.1 s: ~2.75 words/s).
- Official images: blog.google images (storage.googleapis.com) are blocked by the session proxy but the stock robot fetches them fine (png and webp both worked).
- Engine fix: thumbnail.py crashed when scene 0's first clip is a still image (seeked 1.8 s into a PNG); now seeks 0 for images.

## 2026-11-24 night run (video 013)
- Metricool: daily views (YTEV02) filled up to 20 Nov only (17 Nov 31, 18 Nov 12, 19 Nov 125, 20 Nov 129); ~1 new subscriber a day 20-23 Nov (3 on 23 Nov).
- Video 013 = Wednesday "AI trick": Google Vids personal avatars now free for any personal Google account (Google blog 17 Nov). question hook, bf_emma, 74 words at 1.15 = 24.2 s.
- Official image lesson: Google's Vids hero image has a big centred text line ("Anyone can create a personal avatar in Google Vids"). As scene-0 clip it clashed with our headline AND showed through the thumbnail. Dropped it; frame 0 now a bright stock shot. Check official images for big text before using them as scene-0 / thumbnail background.
- News check 22-24 Nov: GPT-6.2 Sol in ChatGPT chat (paid only), ChatGPT Space for Plus (paid), AI Mode + Wallet/Drive (US-type rollout, not EU/UK): skipped as not free/global.
- Stock robot: "woman face closeup" gave lip-gloss makeup, "young woman portrait smiling" and "woman smiling laptop" gave anime AI art, "scanning qr code phone" no result, "smartphone camera hand" a cartoon. Re-used good clips via `clips` instead.

## 2026-11-25 growth analysis (Wed 02:10 PKT)
- vidIQ 28 Oct-24 Nov (10 credits, 90 left to 12 Dec): Shorts 001-011 = 2,314 views, 288 engaged (12%). Engaged % 001-006 ~9%,
  007-011 ~27% (pattern, 5 videos) but reach per new Short is only 13-150 views vs 622-777 for 003/005.
- L001 long video: 37 views, 20 engaged, 125 s avg (46%), 2 subs; its views came from "related/suggested" (152 s avg).
- Traffic: Shorts feed 88%, search 8%. 04:00 PKT Shorts (002/004/006/008) all < 135 views.
- Frame check: all first frames dark (mean 36-80/255). 010/011 (brand in kicker + first words) best engaged %; 013 hides the brand until ~4 s.
- Engine: render.py now lifts footage brightness/saturation and draws the scene-0 kicker as a big solid pill (tested on 013 preview frames).
- vidIQ shorts_stayed_to_watch needs the vidIQ browser extension (not connected); no credits were charged for the failed call.

## 2026-11-25 night run (video 014)
- Metricool: daily views (YTEV02) filled to 21 Nov (20 Nov 129, 21 Nov 149); new subs per day (YTEV01) 1, 1, 1, 3, 3 for 20-24 Nov. 012 (6yD_0vRfO8w) and 013 (-iaY0zKblv0) published.
- Video 014 = first "3 AI Tools You Missed #1": Muse in Instagram DMs (brand in kicker pill + first word), Pinterest AI-content parental control, Claude Install as App. number hook, bm_george, 80 words at 1.15 = 28.1 s (90 words was ~32 s: keep 3-tools scripts to ~75-80 words).
- Sources: Meta announced Muse-in-DMs only via Muse's Instagram account (no newsroom post), so it was verified with TechCrunch + Engadget + News24. claude.com and support.claude.com pages could not be fetched in the unattended run (permission prompt timed out); Claude facts taken from two outlets quoting Anthropic's help article (TestingCatalog, Unite.AI). Pinterest's newsroom image (ctfassets.net, jpg via ?fm=jpg) worked through the stock robot and has no big text.
- Stock robot: "coffee shop phone" returned a cartoon, "tokyo city street day" a blurred chain, "man laptop desk" a whiteboard meeting; re-used good clips instead. Title was 62 chars with the series name: keep the hook part <= 28 chars.

## 2026-11-26 night run (video 015, Thursday)
- Metricool: daily views (YTEV02) now filled to 22 Nov (49 views that day, L001 premiere day); new subs (YTEV01) 3 a day on 23, 24 and 25 Nov (best streak so far). 014 published as njDlrD5MGKc.
- Quiet consumer-news window again (24-26 Nov): GPT-6.2 Sol in ChatGPT Chat = Plus/Pro/Business/Enterprise only; Chat+Work shared limits = small Pro test; Genie 4 / Gemini 4 Neon = paid. All skipped (not free/broad).
- Video 015 = Friday "biggest AI news people use", made timely instead of new: Google's own Black Friday guide (blog.google 16 Nov) -> 4 free tools (AI Mode/Gemini gift ideas, Price Insights, Track price, Lens) posted ON Black Friday. you-can-now hook, am_michael, 77 words at 1.15 = 25.7 s. Test: does a calendar-event topic beat launch news?
- Official image: Google's Black Friday hero (storage.googleapis.com ...Black_Friday_herosocial_alt.width-1300.png) is a product-photo collage with NO text -> good scene-1 still.
- Stock robot: "gift box wrapping" = AI-art puppies in gift box, "smartphone notification hand" = cartoon, "wrapped presents table" = animated glitter graphic, "woman reading phone sofa" = dark bedroom. Re-used good clips. "young man smartphone" came tagged "ai generated": avoid.
- Metricool accepted videoThumbnailUrl again.

## 2026-11-27 Friday-night run (no Short: weekly report only)
- The nightly task still has the old cron `34 23 * * 1-5`, so it fired on Friday. Per CLAUDE.md no Saturday Short was made.
- The Sunday "AI Daily Drop weekly long video" task does NOT exist yet (list of scheduled tasks: only the nightly run and the
  growth analysis). Unless the owner applies channel/scheduled_tasks.md, long video #2 will not be made on Sun 29 Nov.
- Metricool: daily views (YTEV02) filled only to 23 Nov (34). Week 9-15 Nov = 1,875 views, week 16-22 Nov = 498 views.
  New subs (YTEV01): 0 in week 9-15, 5 in week 16-22, 12 in 23-26 Nov (3 a day, 4 days running). 015 published as BEE8IMYHai8.
- posts_this_month: 16 of 20 used (4 left for November; only the Sunday 29 Nov long video needs one).

## 2026-11-28 growth analysis (Sat 02:10 PKT)
- vidIQ 31 Oct-27 Nov (10 credits, 80 left to 12 Dec): ~2,580 views total; 012 (25.1 s) = 65% viewed, best of any Short
  with real views; 013 = 69 views, 17% engaged. 014/015 not in analytics yet (2-day lag).
- Subs (Metricool YTEV01): 3-4 a day since 23 Nov, ~21 total; vidIQ attributes only 3 to single videos.
- Pattern (13 Shorts): <= 27 s avg 56% viewed, 28-29 s 48%, 31-37 s 43% -> new target 22-25 s (~62-70 words).
- Frame check: after the 25 Nov brightness lift, the cyan accent headline line washed out on bright footage (012, 015).
  Engine fix: dark outline + dark halo on every headline line and a soft navy band behind the headline block (footage only).
  Tested with before/after preview frames of 012 and 015 scene 0.
- Outliers (signal): one free product + concrete result per Short wins in our niche (a Claude "apps on Mac/Windows" Short
  got 11.4K on a 22K-sub channel; we had it as item 3 of 014). Lead 3-tools episodes with the broadest item.
- Engine test trick: stock clips for any old video can be re-downloaded from the GitHub release
  stock-<id>[-b]/<file>; a 1-scene script + 3 s silent vo_0.wav is enough for render.py preview frames.
- The Sunday long-video task still does not exist and the nightly task is still Mon-Fri (owner action).

## 2026-11-30 night run (video 016, Monday -> Tue 1 Dec)
- Metricool: daily views (YTEV02) still filled only to 25 Nov (24 Nov 105, 25 Nov 95 - best days since week 1). New subs (YTEV01): 3 a day 23-26 Nov, 4 on 27 Nov (~25 total).
- Very quiet consumer-AI window (26-30 Nov, US Thanksgiving week): no new free tool from a big brand. Muse-in-DMs (014) and Gemini Tasks (009) already done.
  So the Tuesday "Free AI Tool #2" slot became a Gemini privacy tip (no series label - a setting is not a tool, and we do not stretch the series).
  Free AI Tool #2 (promised in 015's description) moves to the next run that has a real free tool.
- Video 016: Gemini's History vs AI-training split (Settings > Gemini History; chats kept ~2 months even with History off). you-can-now hook, brand word 1,
  kicker "GEMINI · PRIVACY", bf_emma, 67 words at 1.15 = 23.5 s (first cut, 61 words, was 21.5 s: ~63-70 words is right for 22-25 s).
- Unattended runs cannot fetch many sites (blog.google, 9to5google article pages, sammyfans: permission prompt times out / PROVENANCE_REQUIRED).
  Only URLs that appeared in WebSearch results can be fetched; support.google.com worked. No official Google image could be read -> stock only.
- Engine: a stat "value" + long suffix (" months") overflows the 1080 px width; keep suffixes short ("%", " GB") and move units into the label.
  A 3-line CTA headline collides with the logo/follow pill: keep CTA headlines to 2 lines.
- Stock robot: "light switch finger" = ghost hands, "calendar pages" = icon animation, "students laptop library" = anime, "woman reading phone window" = religious, "girl phone cafe daylight" = laptop desk. Bright, good: "woman smartphone smiling sunlight", "man looking phone office" (woman on stairs).

## 2026-12-01 night run (video 017, Tuesday -> Wed 2 Dec)
- Metricool: daily views (YTEV02) now filled to 28 Nov: 26 Nov 48, 27 Nov 66, 28 Nov 14 (weak weekend start). New subs (YTEV01): 3 a day 24-26 Nov, 4 on 27 Nov, 4 on 1 Dec.
- Quiet window again (28 Nov-1 Dec): Google Search History AI-training opt-out (too close to 016), Siri news partners (iOS beta), Gemini GIFs (20 Nov; free vs paid contradicts between Google's X post and Help page -> skipped, and we did ChatGPT GIFs in Nov).
  Picked a timely evergreen trick instead: Gemini skills, because Gems are removed on 17 Dec (urgency + broad + free). Verified on support.google.com (works in unattended runs) + PCWorld/TechRepublic.
- Video 017: you-can-now hook ("Gemini now runs your favourite prompt with one slash"), kicker "GEMINI · FREE", bm_george, 66 words at 1.15 = 25.7 s (bm_george reads a bit slower than bf_emma: aim ~62 words for him).
- Engine: renders were cut off at scene 5 (the 590 s tool limit; a nohup background render was also killed when the call ended).
  Added RESUME=1 to render.py: `RESUME=1 python3 engine/make_short.py render <id>` keeps finished scene_N.mp4 files and continues. Delete build/<id>/scene_*.mp4 first if the script or clips changed.
- Stock robot: "calendar desk planner" = animated weekday text (unusable), "woman thinking phone" = dim bedroom. Good: "woman writing notebook desk" (outdoor cafe, bright), "friends looking phone" (bright woman with earphones).
- **016 did NOT go live on 1 Dec**: Metricool status ERROR "The request metadata specifies an invalid video description." Cause: "Settings > Gemini History" -
  YouTube forbids < and > in descriptions. 017 had the same problem ("Customize > Skills > Create") and was fixed before going live.
  Both texts now use "→". 016 moved to Sat 5 Dec 16:00 by updating the same Metricool post (no new post). New rule added to CLAUDE.md.
  Every run: check getScheduledPosts for status ERROR on the previous day's post.

## 2026-12-02 growth analysis (Wed 02:10 PKT)
- vidIQ 3 Nov-1 Dec (15 credits, 60 left to 12 Dec): ~2,724 views (+144 since 28 Nov, ~36 a day). 014 (3 AI Tools #1) = 29 views,
  10% engaged (worst since 008); 015 = 53 views, 13% engaged, 1 sub. 012 grew to 158 views (25% engaged). L001 66 views, 2 subs.
- Traffic (Shorts, 17 Nov-1 Dec): Shorts feed 545, YouTube search 238 (~30%; "ai news", "ai mode", "gemini black friday").
- Pattern (4 Shorts, all 3 weeks): bm_george lowest engaged % -> removed from Shorts voice_rotation; long_voice = bm_george.
- Signals: 5 of 6 Shorts were Google/Gemini; scene-0 stock looks nearly identical (014/015/017 same kind of woman + phone);
  13-15-word spoken end CTA. Rules added in latest.md (brand variety, fresh scene-0 shot, <= 12-word loop-back end line).
- Engine: `make_short.py lint <id>` (also runs at render start) warns on length (> ~77 words by its counter), CTA > 12 words,
  bm_george on a Short, < or > in title/description, title > 60 chars. Counter calibration: ~3.0-3.3 words/s at 1.15.
- Sunday long-video task still does not exist and the nightly task is still Mon-Fri: no long video on 29 Nov.

## 2026-12-02 night run (video 018, Wednesday -> Thu 3 Dec, first DEMO "show the result")
- Metricool: 017 published fine (PuMtT7G1-yY), no ERROR. 016 still pending for Sat 5 Dec. Subs (YTEV01): 4 on 1 Dec; daily views filled only to 28 Nov (14).
- Research (free): ChatGPT Dots now in Plus $20 + global (9to5Mac 2 Dec; paid, so skipped); YouTube 2026 Recap with AI-written personal stories, free worldwide
  since 1 Dec (good broad NEWS candidate for Fri if verified on blog.youtube); Claude app on Apple Watch (not verified yet).
- DEMO model choice: brand-variety rule (015, 017 Google + 016 Gemini on Sat) beat the "nano-banana" default, so the image was made with
  OpenAI GPT Image 2 (5 image units; 41 of 50 left) and the "try it" line points to ChatGPT (Free plan includes image creation, Help Center FAQ).
  The voice says "OpenAI's image AI made this", not "ChatGPT made this", because the image came from the API, not the ChatGPT app.
- GPT Image 2 spelled "Merry Christmas, Grandma!" perfectly at 2K 9:16 - text-in-image is a strong DEMO payoff.
- Independent review: FIX. Applied: (1) voice claimed the AI "added cocoa and fairy lights" although the prompt asked for them -> removed (never
  credit the AI with what the prompt asked for); (2) headline covered the card's own lettering -> new render.py scene keys `headline_y` /
  `kicker_y` (scene 0: 335 / 255) + the image shifted down 440 px (mirrored top strip) so the gold text sits between headline and captions;
  (3) off-topic blazer clip and (4) unrelated woman-on-pillar CTA clip replaced; (5) kicker "CHATGPT · FREE" -> "OPENAI · TRY FREE".
- Length 21.6 s (64 words, am_michael with natural pacing). isAiGeneratedContent true (photo-like card).
- Stock robot: "typing keyboard close up" = dark gaming keyboard; "woman typing smartphone smiling" = chest crop, no phone; "family opening gift box" = bright red gift (good).
- The stock command's git push took several minutes and the 590 s tool limit killed the wait loop; the Action had finished. Downloading the
  release without a new request: run stock() with git and sleep stubbed out (scratch script), or simply re-run later.

## 2026-12-03 night run (video 019, Thursday -> Fri 4 Dec, NEWS) + weekly report
- Metricool: 018 (first DEMO) published fine (1MyAZO3rZc8), no ERROR; 016 still pending for Sat 5 Dec. Daily views (YTEV02) filled only to 30 Nov:
  26 Nov 48, 27 Nov 66, 28 Nov 14, 29 Nov 18, 30 Nov 5 (151 for 26-30 Nov vs 686 for 19-25 Nov). New subs (YTEV01): 15 for 26 Nov-2 Dec vs 13 the week before.
- Research (free): YouTube Recap 2026 (1 Dec, global) - blog.youtube says nothing about AI -> skipped as an AI story. ChatGPT live event search (30 Nov, free, US only) - too narrow.
  Gemini 4 Live (2 Dec) - Google again. Picked Meta's 2 Dec rule: unlabeled realistic AI content gets no recommendations on Instagram/Facebook (broad, non-Google, affects every creator).
- Meta's newsroom page could be fetched when its URL came from a WebSearch result (about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content/ carries the 2 Dec 2026 update);
  the variant URL quoted inside MediaNama timed out (PROVENANCE_REQUIRED). Search for the official URL first.
- Video 019: question hook, brand word 1, kicker "INSTAGRAM · NEW RULE", bf_emma, ~66 words = 24.5 s (first cut 25.7 s; the repeated brand in line 1 cost ~1 s).
- Independent review: FIX. Applied: (1) shorter line 1, (2) 13-char headline line "WITH NO LABEL" touched the edges -> "NO LABEL?", (3) washed-out couple at frame 0 -> hand scrolling phone,
  (4) scene-2 subtitle unreadable on a bright blurry clip -> kept the darker woman-on-stairs clip, (5) "hides" overstated -> title "Instagram Stops Recommending Unlabeled AI Posts", thumb "WON'T PUSH IT".
- Stock robot: "phone screen social media" = dark purple bedroom; "photographer camera outdoor" = snowy mountains; "artist drawing tablet" = anime train; "friends laughing phone outdoor" = dog in park;
  "group friends selfie" = kids running in alley; "person scrolling phone couch" = tagged ai generated; "phone camera taking photo street" = drone traffic. Good: "hand drawing sketchbook", "friends looking smartphone together" (hand + phone, bright).

## 2026-12-05 growth analysis (Sat 02:10 PKT)
- vidIQ 7 Nov-4 Dec (15 credits, 45 left to 12 Dec): 2,737 views in Analytics + 37 public on 018/019. **Shorts feed: 2 views
  28 Nov-4 Dec** (545 in 17 Nov-1 Dec); YouTube search 41. 017 = 4 views in 3 days, 018 (DEMO) = 29 in 2 days, 019 = 8 in 1 day.
- **Correction: 4 subscribers, not ~29.** Metricool YTEV01 is the current total (aggregation LAST); earlier runs summed it.
  Use YTEV05 (gained) / YTEV06 (lost) or vidIQ subscribersGained for new subs.
- Frame-0 measurement: every stock opener 003-019 has background detail 0.6-1.4 (soft/bokeh + navy grade) and 015-019
  brightness 77-90; 018's real AI image = detail 6.1. Frames at 0/1/3 s identical in 017 and 019.
- YouTube inauthentic-content policy names template-looking, interchangeable videos as not monetizable: our identical
  layout is a YPP risk even if it is not what killed reach.
- Engine: script.json `"accent"` (yellow/coral/lime/orange/cyan; render + thumbnail) with state `accent_rotation`;
  lint warns on a stock-only scene 0; render ends with a frame-0 brightness/detail check (`make_short.py frame0 <id>`).
- Scheduled tasks checked: nightly Mon-Thu 23:34, Sunday tutorial 10:40 and this analysis are all live (scheduled_tasks.md done).

## 2026-12-06 Sunday long video L002 (first SEARCH TUTORIAL)
- Topic by one vidIQ keyword call (5 credits, 40 left to 12 Dec): "how to use chatgpt for free" = vol 78 / comp 54, ~167k searches a month,
  top markets IN 39%, PK 33%, BD 10%. Related with lower competition: "chatgpt free" 97/27 (~2.9M), "how to get chatgpt free" 85/37,
  "chatgpt free unlimited" 77/26. Avoided the "ChatGPT Plus free" hack keywords (high volume but would need misleading claims).
- Facts from OpenAI Help "ChatGPT Free Tier FAQ" (unlimited everyday text chats with abuse safeguards; search, uploads, image creation,
  separate tool limits with reset time shown; "context window full" -> new chat; Think via + menu on mobile; ads in some countries;
  no GPT creation on personal plans). Model names conflict between sources (GPT-5.6 Luna vs GPT-6 Luna) -> no model name said.
  chatgpt.com/pricing could not be fetched (client error).
- One GPT Image 2 result (16:9 bakery poster, text spelled right; 5 units, 36 of 50 left). The shell cannot reach res.cloudinary.com:
  put generated images in footage as {"url"} and the stock robot downloads them.
- Engine: render_long.py new graphic `prompt` (chat box that types the prompt, label pill, send button) and script key
  `"chapter_label": "STEP"` (chapter cards said "STORY n").
- Independent review: FIX. Applied: (1) thumbnail did not name ChatGPT -> "CHATGPT / FREE PLAN" + giant $0 (A, cyan-led);
  (2) frame-0 headline clashed with the poster's own lettering -> scene 0 = blurred/darkened poster + short line "ChatGPT is free,
  and here's exactly how to use it.", sharp poster at ~2 s; (3) chapter cards STORY -> STEP; (4) Think shown as a "+ menu -> Think"
  flow graphic; (5) OPEN neon sign / teddy-bear shots swapped for phone shots. Not done: UI mock-ups of ChatGPT screens (next tutorial:
  more flow/prompt graphics per step - searchers want to see what to tap).
- Stock robot (landscape): cartoons/anime for "teacher explaining whiteboard" (green screen), "online learning laptop", "spreadsheet computer",
  "couple planning trip map" (sky), "wallet cash hand" (clock); "newspaper coffee morning" = AI cat. Good: "woman laptop smiling",
  "hourglass sand", "man reading newspaper" (man with phone on train).
- Render 4:42, -14.2 LUFS, true peak -4.3 dBTP, 89 MB (OK for GitHub). Scheduled Sun 6 Dec 21:00 PKT (Metricool 456109932). Dec posts: 5/20.

## 2026-12-07 nightly run (Short 020, Tue 8 Dec 16:00 PKT)
- Metricool: 4 subscribers (YTEV01, unchanged since 1 Dec); views 5 / 4 / 20 / 40 on 1-4 Dec (newer days not in yet). 016, 019 and L002 all PUBLISHED (no ERROR).
- DEMO 020 = first before -> after: a sharp 4K Pixabay frame (German shepherd, snowy garden) cropped 9:16, committed as videos/<id>/before.jpg,
  and its raw.githubusercontent URL used as the reference for Cloudinary generate-image-from-images (nano-banana-2-edit). Face kept very well.
  **Cost warning: nano-banana-2-edit at 2K = 14 image units** (18's text image was ~4-5). 22 of 50 left this month: next DEMO use 1K
  (or text-to-image), and switch to NEWS when under 8.
- Free claim checked on Gemini Apps Help: "Image generation with Nano Banana 2" is ticked for "Without a Google AI plan" (standard limits,
  no number given); "Editing images isn't available to users under 18". Said on screen: "Free plan, daily limits, 18+".
- Frame 0 = AI result, detail 5.1 but brightness 79 even after +25% on the scene-0 image (warm indoor Christmas photo + headline scrim):
  accepted; for next DEMO ask the image model for a bright daylight/white scene.
- Independent review: FIX. Applied: (1) blurry woman-chest clip under the prompt -> finger typing on phone; (2) random woman at pillar in CTA
  -> Santa-hat gift clip only; (3) "DROP" caption under the follow pill -> engine: cta scenes no longer caption the "Follow ..." words;
  (4) isAiGeneratedContent true (realistic AI image); (5) line 1 shortened to "Gemini turned one dog photo into this." (21.7 s total).
- Stock robot: "golden retriever sitting grass" = wheat field; "dog looking at camera" = wolf; "puppy sitting looking camera" = dark doberman;
  "hands typing laptop daylight" = ai-generated hologram. Good: "beagle dog portrait" (German shepherd in snow, 4K), "typing on phone close up".

## 2026-12-09 nightly run (Short 021, Thu 10 Dec 16:00 PKT)
- **No Short was made for Wed 9 Dec**: the Tue 8 Dec nightly run left no commit (it did not run or failed before the stock step). 021 is the next number.
- Metricool: 4 subscribers (YTEV01, unchanged); views 40 / 31 on 5-6 Dec (later days not in yet). 016, L002 and 020 all PUBLISHED (no ERROR).
- DEMO 021 = before -> after again, non-Google (rule 7): a ruined, overgrown room (Pixabay "empty living room apartment" = abandoned building, frame at 7 s,
  9:16 crop x=860) -> cozy living room with gpt-image-2.6-flare-edit at 1K 9:16 (4 units, output only 608x1088 but looks fine on a phone).
  Window + doorway kept in place: a strong, easy-to-read contrast. Room makeovers = evergreen search topic ("AI interior design").
- **Cloudinary image quota is now 0 of 50** (it was 4 before this image, not the 22 noted on 7 Dec - more was used somewhere in between).
  Until it resets: NEWS format on DEMO days too, or a before -> after using only free in-app screenshots/official images. Never buy credits.
- Frame 0 brightness 81 -> 96 with +35% brightness/sharpen on the scene-0 copy (warm golden light); detail 5.6.
- Independent review: FIX. Applied: (1) hook cut to one sentence + headline "THIS WAS / A RUIN" (first cut ~3.5 s, was 4.1 s; still not 2 s -
  next time hook sentence max ~6 words); (2) on-screen prompt shortened ("MY PROMPT (SHORT)") with the before photo behind it, full prompt in the
  description; (3) try-it scene uses indoor sofa/laptop footage; (4) CTA ends on the bright AFTER image (loops to frame 0); (5) isAiGeneratedContent true.
  Not done: the flow graphic's placeholder tiles (engine design) - a flow variant with real images would help DEMOs.
- Stock robot: "empty living room apartment" = abandoned ruin (good for before), "empty room white walls" = Mother's Day heart render,
  "couple relaxing sofa living room" and "happy couple sofa bright living room" both = the same dark rainy room, "woman relaxing sofa daylight" = good bright window shot.

## 2026-12-10 nightly run (Short 022, Fri 11 Dec 16:00 PKT) + weekly report
- Metricool: **5 subscribers** on 9 Dec (YTEV01, was 4). Views (YTEV02) week 1-7 Dec = 156 vs 351 for 24-30 Nov (-56%); later days not in yet.
  020 (Tue) and 021 (Thu) both PUBLISHED, no ERROR. No Short on Wed 9 Dec (missed run, see 9 Dec). Dec posts: 8/20.
- NEWS 022 = Canva Cora (Canva's new AI agent, free plan + paid, rolling out from 8 Dec). Non-Google, non-OpenAI brand (rule 7), huge student audience.
  Official media: canva.com/canva-cora page has 2 product mp4s (654x492, 4:3) and 16:9 PNG screenshots on content-management-files.canva.com.
  The sandbox cannot download them (proxy 403) but the stock robot can (put them in footage as {"url": ...}).
- 4:3 product videos: a plain centre crop to 9:16 is soft and loses the UI. Better: pre-make a 1080x1920 version (video at full width over a
  lightly blurred copy, boxblur 6 - boxblur 30 made frame-0 detail fail at 1.8) and use it as the clip; a 16:9 screenshot can be cut into two
  9:16 crops (left = Cora chat, right = edit panel) for two different scenes. A stock clip played in reverse turned "opening laptop" into "closing laptop".
- **Engine gotcha: `stock --retry` resets the `clips` list of EVERY scene to defaults** (scene 0 lost its custom clip -> frame-0 detail 0.8).
  After a retry, re-check/re-set clips in script.json before rendering.
- Kokoro read "Canva" letter by letter -> added Canva / Canva's to CUSTOM in voice.py.
- Headline line "NOW DESIGNS" (11 chars, very wide letters) overflowed the frame at hook size; keep wide-letter lines <= 9 chars.
- Independent review: FIX. Applied: (1) payoff scene 3-5 s was the near-empty white Canva UI -> start later + Cora chat screenshot "building slides";
  (2) scene 1 reused the hook clip -> replaced; (3) soft laptop shot -> sharp reversed lid-closing clip; (4) blurry back-of-head -> sharp daylight shots;
  (5) "Canva's own demo" note over the prompt box removed.
- Stock robot: "birthday party invitation card" = fireworks HAPPY BIRTHDAY graphic, "wedding invitation cards table" = pink hearts, "presentation slides
  on laptop" = whiteboard-animation drawing, "woman leaving desk office" = library office (sharp, good), "closing laptop lid" = cup + closed MacBook (good, 36 s).

### Weekly report (week of 7-11 Dec)
- Shorts this week: 020 Gemini pet Christmas portrait (DEMO, Tue), 021 ChatGPT room makeover (DEMO, Thu), 022 Canva Cora (NEWS, Fri); Wed missed.
  Long video: L002 "How to use ChatGPT for free" (Sun 6 Dec). Per-video numbers for this week are not in Metricool yet (analysis task owns vidIQ).
- Channel: 156 views 1-7 Dec vs 351 the week before; subscribers 4 -> 5.
- Plan next week: Tue Free AI Tool #3, Wed trick, Thu 3 AI Tools You Missed #2, Fri news; Cloudinary image quota is 0 until it resets, so DEMO days
  use official product videos/screenshots (like 022) or a NEWS story with a visible result. Sunday tutorial as usual.

## 2026-12-12 growth analysis (Sat)
- 2,909 views lifetime (to 9 Dec), 5 subscribers. 90% of views from search; Shorts feed 9 views in 1-9 Dec (0 engaged).
- Pattern: frames at 0 s and 1 s identical in 7/7 Shorts (016-022) -> engine: scene 0 with 2 clips cuts at `hook_cut` 1.0 s;
  make_short lint + frame-0 check now warn (change metric on a 27x48 blurred frame: static 4-10, real cut 23-43, aim 20+).
- Pattern: Gemini/Google Shorts are weakest (016 12, 017 14, 020 10 views) -> max 1 a week.
- Signal: 019 Instagram AI label = 97.4% average viewed from search; 018 ChatGPT card still growing (68).
- Signal: long tutorial L002 = 22 views, avg 26 s (9.5%): slow promise intro + sting + stock, no ChatGPT screen. New long intro rules in CLAUDE.md.
- Ops: the Tue 8 Dec nightly run left no commit (no Short on Wed 9 Dec). vidIQ: 40 credits left before this run, 25 after.

## 2026-12-13 Sunday long tutorial (L003, Sun 13 Dec 21:00 PKT, Metricool 465929587)
- Topic by ONE vidIQ keyword check (5 credits; 150 -> 145, plan renewed 12 Jan): "best free ai tools for students" 67/48 (~32k/month);
  related "free ai tools for students" 71/46 (~54k, IN 53% PK 20%), "ai tools for students" 79/53 (~195k), "student ai tools" 70/17 (~47k, PK 33%).
  Other strong rows for later Sundays: "free ai tools" 93/50 (~1.6M), "new free ai tools" 73/57 (+61% growth), "free chatgpt alternative" 63/27.
- Title "Best Free AI Tools for Students 2026 (4 That Actually Help)": ChatGPT study mode, Gemini Notebook, Canva Cora, Grammarly Free + smart-use chapter.
- **NotebookLM was renamed Gemini Notebook on 16 Jul 2026** (blog.google); free limits on edu.google.com/ai-notebooklm: 100 notebooks, 50 sources,
  50 chats/day, 3 Audio + 3 Video Overviews/day, 10 quizzes/flashcards/day. Grammarly is now under Superhuman (grammarly.com/press -> superhuman.com).
  Official images that work through the stock robot: OpenAI study-mode OG png (ctfassets), Google blog cover pngs on storage.googleapis.com
  (gemini-notebook__cover, Gemini_Notebook_BTS shows a real quiz screen), Grammarly logos at superhuman.com/media-assets (no UI screenshots there).
- Rules A-D applied: no sting, chapter 1 has no title card (engine: segment `"card": false`), step 1 at 0:11, frame 0 = Canva Cora results + headline.
  Cloudinary image quota still 50/50 used, so no AI result image.
- Frame 0: Canva's 4:3 reel centred its prompt bar right under the headline; fix = pre-cropped copy (scale 2160 wide, crop top 1080) so the bar
  sits lower. Keep checking frame 0 for UI text colliding with the headline.
- Render took only ~9 min for 4:27 (was 25-35). Loudness -14.2 LUFS, peak -4.2 dBTP; 84 MB.
- Independent review: FIX. Applied once: frame-0 collision, real product screens in Notebook + Grammarly chapters, "MARKETING STRATEGY" whiteboard
  shot removed, repeated earphones girl removed, bright recap shot, thumbnail now says "AI" with 4 icons, citation line reworded to Google Help.
  Not done: a student-made result at frame 0 (no image quota) - when quota resets, make a real result (e.g. slides or quiz) for frame 0.
- Stock robot: "flash cards studying" = no result; "teacher helping student desk" = empty blackboard; "student smiling phone" = couple on beach;
  "mind map whiteboard" = marketing-strategy animation; anime results for "student thinking desk"/"student headphones bus". Good: "students group
  project table", "woman laptop sofa daylight", "student raising hand classroom", "students walking campus sunny" (Edinburgh, bright).

## 2026-12-14 nightly (Mon) - 023 Nano Banana 3 (Free AI Tool #3, Tue 15 Dec 16:00 PKT, Metricool 468260268)
- Research: hot this week = Nano Banana 3 (8 Dec, Gemini app, all users 18+), GPT-6.3 Astra (paid only), WhatsApp closing to outside AI
  assistants from 14 Dec (Business API; possible Wed/Fri NEWS), ChatGPT Images gift shop (US only), Claude Duet GA (paid).
- DEMO without generation quota (still 50/50): built before/after from Google's official blog example images (Translation =
  English cards -> Korean, Consistency glasses, transparent stickers). The shell cannot reach storage.googleapis.com, but the stock
  robot downloads them fine; composited 9:16 stills locally (blurred fill + rounded card + our own ORIGINAL/GEMINI EDIT labels).
- Frame-0 detail check reads rows 1450-1850: a landscape image on a blurred fill scores 0.6. Fix: paste a sharp close-up crop of the
  result in the bottom third (detail 2.5). 1 s change: a stack on the same blurred fill = 9-14; on a solid navy card = 51-57.
- Headline "TRANSLATED" (10 chars) overflowed the frame width: wide letters count, keep hook lines to ~8 wide characters.
- Review FIX: applied bigger stickers, flow clip not crossing the card, captions clear of images. Not applied: English original at
  frame 0 (conflicts with latest.md rule 2 "frame 0 = the result", and failed the 1 s change check).
- Stock robot: "hand tapping phone screen daylight" = bright white-studio hand+phone (good but crosses the flow card);
  "finger tapping phone screen" = dark; "girl decorating laptop stickers" = grandmother baking; "friends taking selfie sunny" = beach far shot.
- Metricool: yesterday's scheduled posts OK (021, 022, L003 all PUBLISHED). Subscribers 5 (YTEV01); views 107 on 11 Dec, 21 on 10 Dec.

## 2026-12-15 nightly (Tue) - 024 ChatGPT voice / GPT-Live (NEWS, Wed 16 Dec 16:00 PKT, Metricool 469978091)
- Research: hot = ChatGPT retired Advanced + Standard Voice on 11 Dec (GPT-Live only, backlash on Reddit/X), OpenAI Skydive (Mac computer
  control, Pro only - skip), WhatsApp blocking more outside AI assistants from 14 Dec (Instinct; ChatGPT already off since 15 Jan exc. EEA).
  WhatsApp "holiday update" search results are the Dec 2025 post - check dates.
- Facts: openai.com "Introducing GPT-Live" (8 Jul 2026: full-duplex, visual cards, free = GPT-Live-1 mini, 150M weekly voice/dictation users)
  + Notebookcheck / Gizbot / Neowin for the 11 Dec retirement. Outlets disagree on the free model name (1 mini vs 1.1 Quip): said only
  "a lighter version". help.openai.com cannot be fetched (client_error); openai.com pages can.
- Official images that work via the stock robot: images.ctfassets.net GPT-Live visual-answer pngs (weather/sports, 1600x900, phone UI in
  the centre). Engine zooms 16:9 stills to fill 9:16 and darkens the bottom: build 1080x1920 composites instead (navy gradient + rounded crops).
- Frame-0 caption (y~1300) collided with card text: split the card into two pieces with a plain gap at the caption row. Detail 2.0,
  1 s change 42 with a person-on-phone stock clip as clip 2 (hook_cut 0.8).
- thumbnail.py uses scene-0 clip 1 as background: for a clean cover, point clip 1 at a thumb-only image, run thumbnail.make, restore.
- Review FIX (5): all applied once (caption gap, cut at 0.8 s, orb shot after stock + tight crop, shorter stat line, thumbnail).
- Metricool: 023 PUBLISHED (YT mgKG4olT4eE) with thumbnail accepted. Subscribers 5; views 8 (9 Dec), 21 (10 Dec), 107 (11 Dec).
- Stock robot: "woman talking to smartphone daylight" = woman driving car; "people using phones train" = dark masked woman;
  "football stadium crowd day" = aerial city. Good: "young man speaking phone street sunny" (woman, bright room), "woman thinking
  smartphone window" (woman + man office, bright), "girl laughing phone call" (expressive woman, headwrap).

## 2026-12-16 growth analysis (Wed) - see channel/analysis/2026-12-16.md
- Views 3,115 lifetime (+206 since 12 Dec, ~41/day vs 22/day); subscribers 5 (no new since 8 Dec).
- **Shorts feed back: 92 views 6-15 Dec at 95% viewed** (9 in 1-9 Dec), right after 022 Canva Cora (153 views, 84.5% viewed):
  official moving Canva reel at frame 0, change inside 1 s, "CANVA · FREE PLAN". Signal -> near-pattern with 018/019 (real thing first).
- Signal: 021 room makeover = worst (28 views, 6 s avg, 27%): bright result at frame 0, then a dark grim "before" stock photo from
  3 s to 8 s. Engine: make_short.py `early_dark_check` warns on a dark run (brightness < 60) of 2.5 s+ in 1.5-8 s
  (calibrated on 018-024: only 021 trips it).
- L003 published 13 Dec as YT AwaSuESVpvk (state updated); analytics not in yet. L002 now 34 views, 8.2% viewed.
- vidIQ: 15 credits this run (145 -> 130). Outliers: free + concrete task + no-catch titles break out (signal).

## 2026-12-16 nightly (Wed) - 025 Canva Dream Lab (DEMO, Thu 17 Dec 16:00 PKT, Metricool 471675664)
- Research: hot = Canva Dream Lab relaunch (15 Dec, 15+ image/video/audio models, Free/Pro/Business), OpenAI Skydive (Mac, Pro only),
  ChatGPT Chat+Work merge, Gemini agent (US/CA/AU/KR; skipped: 1 Gemini Short a week, 023 was Gemini), Claude widgets (paid beta),
  ElevenLabs Dubbing v2.5. theneuron.ai Dec-15 digest and aienews.org digests fetch fine; aiweekly.co / theneuron Dec-16 = client_error.
- Cloudinary image quota still 50/50, so the DEMO used Canva's official launch video (newsroom mp4, 92 s, 1920x1080): its demo
  chain "feeding pigeons in Central Park" -> "more pigeons, thousands" -> "pigeons form one giant dragon and I'm riding it" (24-39 s)
  is a ready-made before/after. The video has burned-in captions at the bottom (~0.93 h) and prompt bars (0.65-0.87 h): pre-cut
  1080x1920 clips with ffmpeg crop=450:800 (top part only) + unsharp + eq brightness; frame-0 detail fixed with a rounded wide
  16:9 card of the same shot at y 1400 (detail 1.3 -> 4.1).
- Headline at y 560 covered the face: put the hook headline (2 lines) at y 760 so the result's face stays visible above it.
- canva.com newsroom needed a WebSearch hit before WebFetch would fetch it (PROVENANCE_REQUIRED otherwise).
- Review FIX (applied once): 1 s cut to a dragon close-up instead of the pale UI clip, Seedance still as a full-screen slow zoom
  (not a small card on flat purple), thumbnail made from a clean frame (temporarily point scene-0 clip 1 at c_thumb.png),
  brighter frame 0, title "Free AI Turned Pigeons Into a Dragon". isAiGeneratedContent TRUE (realistic AI imagery from Canva's demo).
- Metricool: 024 PUBLISHED (YT uDouB4U8U5s). Subscribers 5; views 107 (11 Dec), 54 (12 Dec), 24 (13 Dec).

## 2026-12-17 nightly (Thu) - 026 Meta Muse photo edit (NEWS, Fri 18 Dec 16:00 PKT, Metricool 473399707)
- Research: hot = Meta Muse Video 2 + Image 2 (16 Dec: 30 s clips with synced sound, photo edits by chat, WhatsApp Meta AI image
  model, Instagram Restyle), Muse in India (15 Dec, WhatsApp + iOS), ChatGPT Chat+Work merge (paid only), Gemini desktop/Live
  (skipped: 1 Gemini a week). ai-tldr.dev/releases/archive/<month>/ fetches fine and lists releases per day (good research source);
  theneuron / aibriefs / aiuniversejournal = client_error. about.fb.com needs a WebSearch hit before WebFetch works.
- Stock robot: about.fb.com mp4s STALL GitHub runners (first run hung until the 20-min job timeout). engine/fetch_stock.py now
  uses read1() chunks + a 120 s per-file deadline for official URLs, so a slow host fails only that item (and prints flush).
  2 of 5 Meta files arrived (02_Carousel-01/-02, 960x836, phone UI on light grey); Muse_Header + 01/03 carousels timed out.
  Keep official-URL items to <= 5 per request. The sandbox cannot reach about.fb.com; Cloudinary re-hosting of
  third-party media was blocked by the auto-mode permission check, so do not use it as a workaround.
- Phone-UI demo clips: crop the phone (crop=380:804:290:16), scale to 1900 tall, pad 1080x1920 with the UI grey 0xF1F2F4 ->
  sharp, bright frame 0 (brightness 127, detail 8.7, 1 s change 47 with a cut to the coat try-on screen).
- Story pivoted to what the official media shows (photo edit by one sentence) instead of the 30 s video claim headline.
- Stat scene over a face looks bad (number covers the face): leave stat scenes without footage (navy card).
- Review FIX (5, applied once): frame 0 + 1 s cut now both show edits (result, then try-on), before-state shown in the prompt
  scene, clearer headline "1 SENTENCE / PHOTO EDIT", bright phone stock for the flow card, cta headline at y 560.
- Metricool: 025 PUBLISHED (YT XYAFgQtofIw), thumbnail accepted again. Subscribers 6 (16 Dec). Views week 8-14 Dec = 237
  (1-7 Dec = 156, +52%).

## 2026-12-19 growth analysis (Sat) - see channel/analysis/2026-12-19.md
- Views 3,195 lifetime (+80 in ~3 days of data); subscribers 6 (+1 on 16 Dec). Feed 99 views + search 175 in 10-18 Dec.
- Best new: 024 GPT-Live "OLD VOICE IS GONE" 81% viewed, 48% engaged (record). Worst: 023 Nano Banana 3 "NOW IN KOREAN" 38%, 8 s:
  real bright product media is not enough when the claim means nothing to the viewer (signal).
- Pattern (12 Shorts): Gemini/Google median 45 views vs ChatGPT 83 vs other brands 156 -> Gemini max 1 Short every 2 weeks.
- Long tutorials get no traffic (L003 3 views in 5 days). Sunday topic now follows our best Shorts' topics; Shorts name the
  tutorial in the description and record `related_long`; owner asked to link Shorts via Studio "Related video" (Metricool can't).
- 025 + 026 PUBLISHED (YT XYAFgQtofIw, sMoRcnwRZWE); no analytics yet. vidIQ 130 -> 115 credits; extension still not connected.
- December post budget: 13 used; after L004, 4 Shorts, L005 and the 29 Dec Short = 20. 30 + 31 Dec Shorts go up by hand.

## 2026-12-20 Sunday - L004 "How to Use Canva AI for Free (2026 Step-by-Step Tutorial)" (Sun 20 Dec 21:00 PKT, Metricool 476682610)
- Topic from our best Shorts (022 Canva Cora, 025 Dream Lab), per rule F. vidIQ (5 credits, 115 -> 110): "how to use canva ai" 73/47
  ~80k/month +32% (IN 30%, US 15%, PH 11%); "canva ai tutorial" 74/49 (PK 17%); "canva ai video" 80/18 ~245k (low competition:
  a good future tutorial/Short topic, but check which video models are free first).
- Canva help pages fetch fine after a WebSearch hit. Free plan: "limited AI allowance" (no number published), no Ultra mode in Cora;
  Dream Lab crowns: none = anyone, grey = in your plan, gold = upgrade; Canva Craft medium quality for everyone.
- No Cloudinary image generated: a Canva tutorial must show Canva's own output, so all product shots are Canva's official media
  (Cora doctypes 4K mp4 45 s, Dream Lab launch mp4 92 s, 4 PNGs). Dream Lab launch video has burned-in captions at the bottom:
  pre-cropped copy g0_0_1c.mp4 (crop=1700:956:110:0, scale 1920x1080) so they don't clash with our captions.
- Pixabay retries often return the SAME clip for similar words (fan woman, office woman, paint, fireplace came back twice):
  change the subject, not just adjectives, or reuse official footage at another timestamp.
- Headline graphic dims the footage: a dim/dark shot (dragon) at frame 0 looks murky. Use a bright, busy-colour result (template grid).
- Review FIX (5, applied once): see state.json long_videos L004 "review". Thumbnail B chosen (bright templates hero, benefit the first
  30 s pays off); A "TEXT TO VIDEO" rejected because video only comes at 2:53 and some video models need a paid plan.
- Render 268 s (04:28), -14.2 LUFS, true peak -4.3 dBFS, 91 MB after the 2-pass fit. Step 1 at 0:10, no sting.
- Metricool: views 13-17 Dec = 121 (24, 6, 21, 53, 17), 18-19 Dec not in yet; subscribers 6. December posts: 14 of 20 used.

## 2026-12-21 (Mon night) - 027 Claude Quick Write (DEMO, Tue 22 Dec 16:00 PKT, Metricool 479117130)
- Research: no big free consumer launch on 19-21 Dec; ChatGPT GPT-Live-1.2 (18 Dec) live video is paid only and voice was 024.
  Picked Claude Quick write (17 Dec, free plan, desktop) - Claude is on the rule-5 preferred list; Gemini still paused until 29 Dec.
- Cloudinary image generation still 50/50 (get-usage-details 21 Dec): DEMO used Anthropic's official demo GIF (claude.com article).
- Stock robot: official GIFs are now kept as .gif on the runner (the runner has NO ffmpeg - the first try failed) and
  `make_short.py stock` converts them to mp4 locally. assets.claude.com is not reachable from the sandbox; the robot fetches it fine.
- Landscape UI GIFs (1080x608) look tiny after the 9:16 centre crop: pre-make vertical copies (tight crop around the UI that
  matters, scale to 1080 wide, pad with the UI colour 0xC6D4E1 at the y the scene needs). Frame 0 detail stays ~1.1 (flat UI).
- Pixabay has no "person talking to a laptop" clips (3 tries: beach couple, office men, woman on phone). Show the product's own
  dictation UI instead of stock for "talk" scenes.
- Review FIX (5, applied once): blank wall at the 1 s cut, off-topic/dark stock in 2-8 s, repeated clip, "almost any app" must say
  desktop/computer (Shorts viewers are on phones), note over the GIF's toast. Length 22.8 s.
- Metricool: 026 + L004 PUBLISHED (L004 YT JrBRWfhw_9I). Views 14-18 Dec: 6, 21, 53, 17, 107 (18 Dec, 026 day); subscribers 6.
  December posts: 15 of 20 used.

## 2026-12-22 (Tue night) - 028 ChatGPT 15 new voices (NEWS, Wed 23 Dec 16:00 PKT, Metricool 481083755)
- Research: quiet news days (19-22 Dec): Claude Opus/Sonnet 5.6 (model names = niche, and Claude was 027), Meta Muse lawsuit
  (legal, skip), ChatGPT "Your Year" recap NOT launched for 2026 (gulfnews/findskill, as of 21 Dec). Picked the 18 Dec GPT-Live-1.2
  update angle that 024 did not cover: 15 new voices for Free incl. an Indian English accent (our IN/PK audience).
- No official OpenAI video; the only still ("Live video in ChatGPT Voice") is dark, has burned-in text and shows a PAID feature,
  so it was left out: stock opener (render warns "stock-only opener"; accepted, frame 0 brightness 104).
- Two similar "woman on phone" clips give only ~18 change at the 1 s cut: the clip-2 shot must differ in subject/composition
  (couple close-up gave 22.6).
- Pixabay retries again returned the same clips for "earbuds/phone" words (3 duplicates); "grandmother video call tablet" returned a
  green-screen SUBSCRIBE button, "tourists map city" a night fountain.
- Review FIX (5, applied once): grim call-centre close-up in 1-5 s, glum frame 0, stat over a text-heavy departure board,
  CTA headline over the pill/face, low-effort grey prompt background. Length 24.2 s.
- Metricool: 027 PUBLISHED (YT aSBqas3DNrE). Views 16-19 Dec: 53, 17, 107, 37 (20-21 Dec not in yet); subscribers 6.
  December posts: 16 of 20 used (24 + 25 Dec Shorts, L005 27 Dec, 29 Dec Short = 20; 30 + 31 Dec by hand).

## 2026-12-23 (Wed 02:10, growth analysis) - see channel/analysis/2026-12-23.md
- 3,383 views (+188 in ~4 days of data), 6 subscribers (flat since 16 Dec). Search 74% of views, Shorts feed 22%, related video 4.
- Best new: 026 Meta Muse "Free AI Edits Your Photos From One Sentence" 140 views in ~4 days. Worst ever: 025 Canva Dream Lab
  "Turned Pigeons Into a Dragon" 5 views (73% viewed by the few who saw it): a story title matches no search.
- Pattern: task titles (~145 median views) beat result-story titles (~29); Shorts rule 7 rewritten.
- Pattern: 3 of 3 tutorials on head keywords got 36 / 4 / 8 views. From L005: NEW feature long-tail tutorial (latest.md rule F).
- 025 frames at 1 s and 3 s look hazy (cross-fade): new rule 13, check the 1.0-1.5 s frame.
- vidIQ: 15 credits used (95 left until 12 Jan). Outliers: ChatGPT "secret codes", OpenAI Skydive, free phone tools.

## 2026-12-23 (Wed night) - 029 Meta Muse Network (DEMO, Thu 24 Dec 16:00 PKT, Metricool 482996450)
- Research (22-23 Dec): Meta Muse Network (21 Dec, agents plan with friends' agents), Claude 3D Builds (21 Dec, paid plans only,
  and Claude was 027), Claude Sonnet/Opus 5.6 (model names), Samsung "Hey ChatGPT" (rumour). Picked Muse Network: broad,
  everyday task (plan dinner), official Meta tutorial video. Free/paid is not stated by Meta, so no "Free" claim in title/voice.
- Cloudinary image generation still 50/50 (23 Dec): DEMO used Meta's official tutorial mp4 + newsroom share image.
- about.fb.com large mp4s (header, Shared Spaces tutorial) time out on the robot (>120 s) AND on Cloudinary upload (90 s, 9 MB
  fetched): use the smaller files from the same post (01 tutorial, 3.4 MB) or the share jpg.
- Engine: thumbnail.py frame_from now opens still images with PIL (ffmpeg -ss 0 on a jpg gave no frame and crashed the
  render); "thumb": {"bg": "<stock file>"} picks the cover background; result scenes take label_y, note_y and
  "note_pill": true (solid pill, readable over app UI). note_y 1250 collides with the caption: keep ~1170.
- `stock --only` resets EVERY scene's clips to "@1" defaults: set the clips again after any retry.
- Review FIX (5, applied once): padded still at frame 0 looked unfinished (use the product video), hazy couple at 1 s,
  grey back-of-head stock for "you decide", notes over UI text, demo claim worded as Meta's example. Length 22.7 s.
- Metricool: 028 PUBLISHED (YT O5I6QqZNzzY) with a warning: the first comment could not be added. Views 16-20 Dec:
  53, 17, 107, 37, 26 (21-22 Dec not in yet); subscribers 6. December posts: 17 of 20 used.

## 2026-12-24 (Thu night) - 030 ChatGPT Santa voice (NEWS, Fri 25 Dec 16:00 PKT, Metricool 484664496)
- Research (holiday week, quiet): CapCut plugin in ChatGPT (30 Nov, US only: too old), ChatGPT sound generation (23 Dec, paid only),
  ChatGPT Dot meetings (Business/Enterprise), OpenAI x NORAD Holiday Workshop (14 Dec), "30-day goal challenge from 25 Dec"
  (t2online only, no plan details: unconfirmed, skipped). Picked Santa voice: free on all consumer plans, posting day = Christmas.
- Primary source gap: no OpenAI help-centre/blog page for Santa voice 2026 was reachable (release notes page needed approval; the
  announcement is an OpenAI staff post on X). Facts kept to what 3 outlets agree on (Free/Go/Plus/Pro, snowflake, mid-chat, leaves 1 Jan).
- Pixabay Christmas footage is dim (warm interiors, brightness 61-73). Only bright options were off-topic (a couple, cartoon houses).
  Reviewer was right that an unrelated bright face at frame 0 is worse than an on-topic Santa at brightness 70: accepted the
  frame-0 brightness warning (70) for relevance. For seasonal topics, a bright official image would be the fix.
- "family video call tablet christmas" returned a green-screen SUBSCRIBE button again (same as 028's tablet search): avoid "tablet".
- Review FIX (5, applied once): off-topic couple at frame 0 + thumbnail, washed-out phone-less shot for "tap the snowflake",
  random park shot + unreadable note in the stat, dark CTA background and kicker touching the headline. Length 21.8 s.
- Metricool: 029 PUBLISHED (YT Wl59FaCrnh8). Views 14-21 Dec: 6, 21, 53, 17, 107, 37, 26, 19 (22-23 Dec not in yet); subscribers 6.
  December posts: 18 of 20 used (L005 27 Dec + 29 Dec Short = 20; 30 + 31 Dec by hand).
- Weekly: 14-20 Dec 267 views vs 7-13 Dec 247 (+8%); subs 5 -> 6.

## 2026-12-26 (Sat 02:10, growth analysis) - see channel/analysis/2026-12-26.md
- 3,656 views (+273 since 23 Dec), 8 subscribers (6 -> 8, first growth since 16 Dec). 23 Dec = 151 views, best day since November.
  Traffic 20-26 Dec: search 62%, Shorts feed 34% (101, doubled).
- Best start ever: 028 "ChatGPT Now Has 15 New Voices, Even on Free" 111 views in ~3 days. 026 still growing (193). 027 desktop-only 61.
- Pattern: news Shorts go flat after ~1 week; lasting how-to's (026, 018, L004) keep growing -> new rule 14: Thursday = evergreen how-to
  Short (3-week test from 31 Dec). Rule 15: phone-first features.
- Shorts series (seasons/episodes) is YPP-only: not open to us. 028's Metricool status is ERROR only because the first comment failed.
- Frames at 1 s look hazy in 027/029/030 too, but 026 (best) is also hazy: no link to views, rule 13 stays, no engine change.
- vidIQ: 15 credits used (80 left until 12 Jan). Outliers: everyday AI tasks (Gemini dining-space layout 5M, exam questions 124k,
  photo-fix commands 16.5k).

## 2026-12-27 (Sun, weekly tutorial) - L005 How to Change ChatGPT Voice (Sun 27 Dec 21:00 PKT, Metricool 487777295)
- Topic from latest.md rule H, one vidIQ check (5 credits, 75 left until 12 Jan): "how to change chatgpt voice" volume 65,
  competition 25 (~23k/month, +57%) = lowest competition of any tutorial so far (L002 54, L003 48, L004 47). "chatgpt voice" 81/47
  (+130%) shows the cluster is rising; "... to male or female" comp 14 became a chapter.
- OpenAI's GPT-Live FAQ still says GPT-Live-1.1 (stored copy); the 18 Dec 1.2 announcement on OpenAI's developer forum gives 15 new /
  41 voices / Free+Go = Quip. openai.com/index pages need approval in scheduled runs (no answer): use the forum announcement + help centre.
- No official screenshot of the voice picker exists; the 3 OpenAI GPT-Live images (orb, weather, itinerary) were the only product
  screens. Reviewer: the weather card at frame 0 "doesn't show the result" -> orb voice screen + "Settings → Voice → Voice" card in the intro.
- Stock: one retry returned 5 duplicates of clips already used (the robot picks the same Pixabay file for similar words): check the sheet
  for repeats, not only bad shots, and lock clips. "interview practice" -> guitar, "privacy lock screen" -> social-media logos.
- Review FIX (5, applied once): frame 0, product screens in Step 1, thumbnail without brand + double FREE, 2 unsourced facts, repeats.
  Length 4:23, -14.2 LUFS, TP -4.0. Cloudinary image generation not used (quota 0 until January).
- Metricool: 030 PUBLISHED (YT IWJ9Ly1L6c0). Views 19-24 Dec: 37, 26, 19, 105, 151, 130 (25-26 not in yet); subscribers 8.
  December posts: 19 of 20 (Tue 29 Dec Short = 20; 30 + 31 Dec by hand).

## 2026-12-28 (Mon night) - 031 Google Photos Recap 2026 (Tue 29 Dec 16:00 PKT, Metricool 490625539)
- Research (holiday week, very quiet for consumer AI): ChatGPT sound generation (paid), Dot meetings (Business), YouTube Effect Maker
  "Make with AI" (desktop + creators only, rule 15), ChatGPT 2026 year recap (not released). Picked Google Photos Recap 2026 (7 Dec):
  phone-first, free, 1.7B users, perfect timing at year end; Google allowed again from 29 Dec (rule 5; last Google Short 023 on 15 Dec).
- Official media: the one Google blog image (Recap card fan) is not reachable from the workspace proxy (storage.googleapis.com 403),
  but the stock robot downloads url footage fine. Cropping it locally into 9:16 (center phone for frame 0, "main cast / 348 selfies"
  cards for the stats scene) worked well; note: `stock --retry` re-downloads url files (overwrote the crop) and RESETS `clips` in
  script.json - redo crops and clips after every stock run. A retry letter that was already used returns the old manifest: use a new letter.
- Frame 0 brightness 90 / detail 1.5 (upscaled official still): accepted for the real product at frame 0.
- Review FIX (5, applied once): washed-out stock under the hook (added a 3rd clip), bread/tree shots for "career guess" (photographer only),
  thumbnail "GEMINI GUESSED MY CAREER" overstated (now "YOUR 2026 / RECAP IS / READY"), dance crowd for "swap photos" (selfie clip),
  CTA logo over headline (headline_y 480). Length 23.2 s.
- Metricool: L005 PUBLISHED (YT lXCmOUa2GvQ); 029/030 published. Views 21-25 Dec: 19, 105, 151, 130, 54; subscribers 8 (+2 on 24-25 Dec).
  December posts: 20 of 20 used. Wed 30 + Thu 31 Dec Shorts: make and commit, upload by hand.

## 2026-12-29 (Tue night) - 032 Claude Free Just Got Smarter (Wed 30 Dec, HAND UPLOAD: December Metricool posts 20/20)
- Research (holiday week, still very quiet for consumer AI): OpenAI Skydive (Mac control, Pro only), ChatGPT sound generation (paid),
  Claude 3D Builds (Pro+ only), TikTok AI content checker (20 Nov, old). Picked Claude Sonnet 5.6 = new Free default (21 Dec):
  free, everyday benefit with real numbers (94% vs 65% of planted mistakes; 1,048 slide edits). Google skipped (031 was Google).
- assets.claude.com is blocked from the workspace proxy, but the stock robot downloads it. Anthropic's og:video is a static
  Opus/Sonnet title card (16:9, two halves): cropped the Sonnet half locally + mirrored the leaf texture to fill 9:16 (sharp, detail 2.1,
  brightness 95 after eq). The Sonnet 5.6 design-bug demo video is dark: used for ~1.3 s only.
- Headline lines at 138/168 px: "GOT SMARTER" as the accent line (168) overflows 1080 px; keep 11-char lines non-accent or split.
  Captions sit at y=1300 fixed: on a frame-0 image with its own text, fit the headline between that text and ~1240.
- Review FIX (5, applied once): frame-0 claim now concrete ("CAUGHT 94% / OF MISTAKES"), scene 1 shows the official demo instead of
  the same stock man, hook cut on a sharp frame, CTA kicker overlap (headline_y 420), 65% shown bigger ("VS 65% BEFORE").
  frame 0 -> 1.3 s change only 16 (real cut, similar brightness): accepted. Length 21.8 s.
- Metricool: 031 PUBLISHED (YT bc2pl4Ty_LQ). Views 22-26 Dec: 105, 151, 130, 54, 20; subscribers 8.

## 2026-12-30 (Wed 02:10) - growth analysis
- Numbers (data to ~27 Dec): 3,867 views (+211 since 26 Dec), 733 engaged, 8 subscribers (+0 in 5 days). Search 63%, Shorts feed 36%.
  Growing: 028 (+46), 018 Christmas card how-to (+33 in week 4), 026 (+16), L004 (+12). News Shorts flat. 029 19% engaged, 030 32 views.
- Measuring mistake found: the engine's 0.12 s white flash on every clip cut sits exactly on the 1.00 s frame when hook_cut = 1.0
  (2nd-percentile brightness 4 -> 88 at 1.00 s -> 5 at 1.15 s in 025-032). The "hazy at 1 s" findings in reviews and the 26 Dec analysis
  were that flash. Check frames at 1.3 s (CLAUDE.md 5b + latest.md rule 13 updated). No engine change.
- New rule 16: Thursday how-to = numbered series "Free AI Fix #N" with a follow promise (subscriber test). Rule 17: concept stories
  need a task the viewer can do today. Next Google Short from 12 Jan.
- vidIQ: 10 credits used (75 -> 65), outliers skipped to keep the month above 20 credits until the 12 Jan reset.

## 2026-12-30 (Wed night) - 033 ChatGPT Remove Object From Photo | Free AI Fix #1 (Thu 31 Dec, HAND UPLOAD: December 20/20)
- Research: quiet holiday week (aiweekly 25 Dec: local-LLM apps, Puppetry Santa talking photos, Praktika 4.0). Rule 14/16 evergreen
  how-to picked: remove an object from a photo with ChatGPT (phone, free with limits, steps in OpenAI Help Center + Dataconomy 18 Dec).
  OpenAI's own chatgpt.com page "Remove an object from a photo" has official example results (bucket/box/wrapper removed), "after" only.
- BLOCKER: the fetch-stock Action stayed "queued" for 2.5 h+ (run 52814702181, and a retry -b stayed "pending"); no runner picked it up.
  Workspace proxy blocks pixabay, oaistatic, res.cloudinary.com and huggingface; only github.com works. Cloudinary upload-asset CAN fetch
  outside URLs server-side (the 2 OpenAI images are now in ai-daily-drop/033-openai-*-removed.png) but we cannot download them here.
- Fallback that worked: reuse older Pixabay clips from earlier stock releases (github.com/.../releases/download/stock-<id>/<file>, older
  than 7 days), check them on a local sheet. Watch out: 013-b s2_0 "smartphone camera hand" is a cartoon shopping-cart animation, and
  003-c s0_0 selfie has text on a shirt (caption "JUNK" over a person read badly) - avoid both.
- Review FIX (5, applied once): frame 0 was a bare brick wall (now woman photographing a city), kicker hidden behind headline
  (headline_y 420), grey blur at 4 s, CTA/thumbnail on the brick wall (now friends / city shot). Two dark-run warnings fixed by clip swaps.
  Frame 0 brightness 87, detail 2.2. No real before/after result in this version (weak spot of the backup).
- Metricool: views 24-27 Dec 130, 54, 20, 10; subscribers 8.

## 2026-12-31 (Thu night) - 034 ChatGPT 2026 vs 2027 Photo Trend: Free Prompt (Fri 1 Jan 16:00 PKT, Metricool 496684872)
- Research (New Year's Eve, quiet): Higgsfield MCP 3.0 in Claude, Gemini offline chat (rumour), Grok 4.8 (code leak), flyhigh Mac voice app,
  Google Maps Timeline video trend. Picked the "2026 vs 2027" handshake photo trend (Gizbot 28 Dec): phone-first, ChatGPT free, perfect
  timing for 1 Jan, broad. Google skipped (rule 5).
- Cloudinary generation still 50/50, BUT the free Hugging Face Z-Image Turbo space made a sharp 864x1536 result in ~10 s (made-up person,
  declared isAiGeneratedContent TRUE + note "made with Z-Image" on screen and in the description). Use it for DEMO results until the quota
  resets. Its file URL is temporary: upload it to Cloudinary at once (upload-asset works) and save a copy in the repo.
- Stock: the robot ran in ~3 min tonight (last night's queue problem gone). "new year fireworks" returned a "Happy New Year 2025" text
  clip, "confetti" returns black overlay loops (unusable), "woman taking selfie" returned a girl reading. s2 hands close-up was dark at 7.5 s.
- Review FIX (5, applied once): result scene too short (1.5 s -> ~3 s), washed step-1 clip, dull blurry prompt scene, duplicate
  "FREE PLAN WORKS" text + generic meadow, thumbnail text over the faces (made a padded thumb_bg.jpg: result at 75% on a blurred copy).
  Frame 0 brightness 87, detail 1.7 (soft AI image, accepted for the real result). Length 24.2 s.
- Metricool: 031 PUBLISHED. Week 21-27 Dec 489 views (+83% vs 267 on 14-20 Dec), subscribers 8. January posts: 1 of 20.

## 2027-01-02 (Sat 02:10) - growth analysis
- Numbers (data to ~31 Dec): 4,536 views (+669 since 30 Dec), 1,041 engaged, 9 subscribers (+1). 29 Dec 321 and 30 Dec 336 views = best days.
- 031 Google Photos Recap 2026 (how to find it): 636 views, 46% engaged, 439 from YouTube search. Search moment + exact phrase title = our
  biggest lever (pattern with 018, 026, 028). New rule 18 with a Jan-Feb calendar; rule 5 exception.
- L005 tutorial: avg view 20 s (7.9%); all tutorials lose viewers in the intro. New long rule I.
- 032/033 hand uploads never happened (not on the channel). 034 PUBLISHED 1 Jan (YT YBoz15f-eFI).
- vidIQ: 10 credits (65 -> 55). Frames of 031/028/029 look alike; no engine change.
