# Latest growth analysis - 2026-12-30 (Wed, automated)

## Numbers (YouTube Analytics via vidIQ, data to ~27 Dec; 031 not in yet, L005 only 1 day)
**3,867 views** lifetime (733 engaged), **8 subscribers** (+0 since 25 Dec). +211 views since 26 Dec (holiday week: 20 and 10 views on 26/27 Dec).
Traffic 24-30 Dec: search 134 (63%), Shorts feed 78 (36%). Growing: 028 ChatGPT 15 voices 157 (+46), 018 Christmas card how-to 139 (+33, week 4),
026 Meta Muse photo edits 209 (+16), L004 43 (+12). News Shorts flat. New: 029 Meta Muse Network 64 (19% engaged), 030 Santa 32.
**Biggest problem: subscribers do not grow (0.21% of views); views come in bursts from one good Short and decay, nothing brings viewers back.**
Also found: the "hazy frame at 1 s" (old rule 13) was our own 0.12 s white cut-flash, not bad footage. Full table: 2026-12-30.md.

## Rules for the next videos
1. **Frame-0 claim = what changes FOR THE VIEWER.** A gain or a loss on something millions use, in <= 4 words, a number helps:
   "15 NEW VOICES FOR FREE" (028, best start), "OLD VOICE IS GONE" (024) - not a feature spec like "NOW IN KOREAN" (023).
2. **Open on the real product IN MOTION when the company has a video** (022 pattern): official mp4/gif from the newsroom/blog in
   scene 0 clip 1 or 2. Still image only when no official video exists. Stock is never scene 0 clip 1.
3. **Something changes at 1 s**: 2 clips in scene 0, `hook_cut` 0.8-1.2 s, change 20+. A bright human face on a phone works as clip 2 (024, 028).
4. **Keep 2-8 s bright and pleasant**: no dark/grim shot; before/after in one bright frame. Fix every dark-run RULE WARNING.
5. **Gemini/Google: max 1 Short every 2 weeks**, only for a big consumer launch (last: 031 Google Photos Recap, 29 Dec, so next from 12 Jan).
   An evergreen how-to with the free Gemini app (rule 14) counts toward this limit. Prefer ChatGPT, Canva, Instagram/WhatsApp,
   CapCut/TikTok, YouTube, Meta AI, Claude, phones.
6. **Link Shorts to the tutorials.** When a Short's brand/topic matches a Sunday tutorial (ChatGPT -> L002 or L005 if it is about ChatGPT;
   Canva -> L004; study tools -> L003), add to the description, right after the first line: "Full step-by-step tutorial: <tutorial title>
   on our channel." and record `related_long` (tutorial id) in state.json so the owner can link it in Studio.
7. **Title = a TASK the viewer can do, in the words they type (pattern):** "<Brand> + verb + everyday object + Free",
   e.g. "Meta Muse: Free AI Edits Your Photos From One Sentence" (193 views), "ChatGPT Now Has 15 New Voices, Even on Free" (111 in 3 days).
   "How to <task> ..." is good when it is the honest search phrase. NEVER the result story ("Turned Pigeons Into a Dragon" 6 views).
   Honest no-catch note when TRUE ("No Watermark", "On Your Phone"). First description line repeats it.
8. **Reason to follow**: last line (<= 12 words) echoes the hook + "Follow for a free AI tool every week".
9. **Break the template**: next accent, alternate headline_y (~300-380 / ~560), vary scene order, no stock shot reused in 7 days.
10. DEMO on Tue + Thu. Cloudinary image quota is 0 until it resets (check `limits.addons_quota` / get-usage-details in January);
    until then use official example media or a free in-app result you can show honestly.
11. Length 22-25 s, 62-70 words; voices am_michael / bf_emma; brand in the kicker and first 4 spoken words; post 16:00 PKT; check the
    previous Metricool post for ERROR; description line "New AI tutorial every Sunday on our channel."
12. **Post budget:** December: 18 of 20 used to 030 (25 Dec); L005 (27 Dec) + Tue 29 Dec Short = 20. The Shorts for Wed 30 and Thu 31 Dec are
    made and committed but NOT scheduled; tell the owner they are ready to upload by hand. **January: 17 Shorts (Fri 1 Jan included) +
    5 Sundays = 22**: schedule everything up to 20; the Shorts for Thu 28 and Fri 29 Jan are made but uploaded by hand.
13. **Check the frame at 1.3 s, not 1.0 s** (fixed 30 Dec). The engine puts a 0.12 s white flash on every clip cut, so a frame taken
    exactly at the cut (1.00 s with hook_cut 1.0) always looks milky: that is normal. Judge the clip at 1.3 s and 3 s: it must be sharp,
    bright and on-topic. Rule 3 still applies (2 clips, cut at 0.8-1.2 s).
14. **NEW (26 Dec): Thursday's Short (the Wed-night run) = an EVERGREEN HOW-TO, not news.** A lasting everyday task that millions search
    for, solved with a free AI anyone has on the phone, with the result shown: e.g. "How to Fix a Blurry Photo With Free AI",
    "How to Plan a Small Room Layout With ChatGPT", "How to Make Flashcards From Your Notes With ChatGPT", "How to Remove an Object From a
    Photo Free", "How to Write a Leave Application With ChatGPT". Rules: the title is the exact phrase a person types (check it starts
    the way YouTube search autocompletes; no vidIQ needed); frame 0 = the finished result (before -> after in one bright frame if possible);
    show the real steps (official help-centre media, the `prompt` scene, our own honest result); no "new"/"just launched" claim; no news
    date needed, cite the tool's help page as the source. Pick a task whose tool matches a tutorial (rule 6) when possible.
    Why: news Shorts go flat after ~1 week, while 026 "edits your photos", 018 "Christmas card from 1 sentence" and L004 kept
    growing; 4 of 20 breakout Shorts this month were everyday AI tasks. Test for 3 weeks (Thu 31 Dec, 7 Jan, 14 Jan; 31 Dec is a
    hand upload), then compare views in week 2-3 with the news Shorts.
15. **Phone-first features.** Prefer features people use on a phone; a desktop-only feature (027 Claude Quick Write, 61 views vs
    028's 111) needs a very big brand to be worth a Short.

16. **NEW (30 Dec): give viewers a reason to follow - the Thursday how-to is a numbered series "Free AI Fix".** Title = the exact search
    phrase first, then " | Free AI Fix #N" (keep <= 60 chars incl. emoji; drop the suffix if it does not fit, keep the number in the
    thumbnail badge "FIX #N"). Last spoken line: echo the hook + "Follow for Free AI Fix number <N+1> next Thursday" (<= 12 words;
    say only "next week" if unsure the next one goes out on Thursday). First description line after the phrase: "Free AI Fix #N - a new
    everyday fix with free AI every Thursday." Keep `series_counters["Free AI Fix"]` in state.json (start at 1 on 31 Dec). Why: 0 new
    subscribers in 5 days; a recurring, numbered promise is the only free "series" we have (Shorts series is YPP-only). Test 3 weeks
    with rule 14; judge on subscribers gained per video (vidIQ subscribersGained) vs the news Shorts.
17. **NEW: concept stories need a task the viewer can do today.** 029 (an AI agent that talks to friends' AI) got the lowest engaged %
    (19%) of the week. If the feature is a concept, show one concrete thing a person does with it on the phone, or pick another story.

## Rules for the Sunday long tutorial (L004+)
A. Intro <= 10 s, then step 1 (no "in the next N minutes", no sting or chapter card before step 1).
B. Real product screen in the first 5 s and every chapter (official help-centre/newsroom media, `prompt` graphic, our result); stock only as cutaways.
C. Frame 0 = the finished result, with the title words on screen.
D. Title and thumbnail match the search phrase exactly; the first 30 s deliver the promise.
E. Open with official product VIDEO where it exists (022 effect); keep the first 30 s bright (the dark-run rule applies too).
F. **A NEW feature, not a head keyword.** L002/L003 aimed at big queries and are stuck (37 / 5 views). Pick a feature launched in the last
   ~6 weeks, in a brand our Shorts cover (ChatGPT, Canva, Claude, Meta AI, phones), where few tutorials exist yet. The one vidIQ check:
   prefer competition under ~35 even at low volume. Title = the exact phrase: "How to Use <Feature> (<Brand> 2026 Tutorial)"; say the
   phrase in the first 30 s; chapter names are searchable terms. In the report, list the Shorts the owner should link to it.
   L004 is growing slowly (8 -> 31 in 6 days): judge a tutorial after 3-4 weeks, not days.
G. Pay off the Short's promise in the first 5-10 s (YouTube blog, 14 Jul 2026): viewers arriving from a Short's link want that exact thing.
H. **Suggestion for L005 (27 Dec):** ChatGPT voice is our strongest recent cluster (024 GPT-Live, 028 15 new voices = best start ever,
   030 Santa voice): e.g. "How to Change ChatGPT Voice" (new voices, accents, settings, free vs paid) so 024/028/030 can link to it.
   Let the one vidIQ check pick the exact phrase; if competition is high, pick another new feature from rule F. Santa leaves on
   1 Jan, so do not build the tutorial around Santa.
