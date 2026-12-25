# Latest growth analysis - 2026-12-26 (Sat, automated)

## Numbers (YouTube Analytics via vidIQ, to ~24 Dec; 029/030 not in yet)
**3,656 views** lifetime (669 engaged), **8 subscribers** (6 on 23 Dec: +2). +273 views since 23 Dec. Best day since November: 23 Dec, 151 views.
Traffic 20-26 Dec: search 187 (62%), Shorts feed 101 (34%, doubled from 53), related video 4. Best new: 028 ChatGPT "15 New Voices,
Even on Free" 111 views in ~3 days (fastest start ever). Still growing: 026 Meta Muse photo edits (193, +53), tutorial L004 (31, +23).
**Biggest problem: news Shorts stop getting views after ~1 week (022/024/012/011/010 flat); only lasting how-to's keep growing.**
Full table: 2026-12-26.md.

## Rules for the next videos
1. **Frame-0 claim = what changes FOR THE VIEWER.** A gain or a loss on something millions use, in <= 4 words, a number helps:
   "15 NEW VOICES FOR FREE" (028, best start), "OLD VOICE IS GONE" (024) - not a feature spec like "NOW IN KOREAN" (023).
2. **Open on the real product IN MOTION when the company has a video** (022 pattern): official mp4/gif from the newsroom/blog in
   scene 0 clip 1 or 2. Still image only when no official video exists. Stock is never scene 0 clip 1.
3. **Something changes at 1 s**: 2 clips in scene 0, `hook_cut` 0.8-1.2 s, change 20+. A bright human face on a phone works as clip 2 (024, 028).
4. **Keep 2-8 s bright and pleasant**: no dark/grim shot; before/after in one bright frame. Fix every dark-run RULE WARNING.
5. **Gemini/Google: max 1 Short every 2 weeks**, only for a big consumer launch (last: 023, 15 Dec, so allowed again from 29 Dec).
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
13. **Check the frame at 1.0-1.5 s:** the scene-0 cut must not look hazy/washed out (025, 027, 029, 030 at 1 s). If it does, set
    `hook_cut` so the cut lands on a sharp frame, or use a clip that is already bright and sharp at its start.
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
15. **NEW: phone-first features.** Prefer features people use on a phone; a desktop-only feature (027 Claude Quick Write, 61 views vs
    028's 111) needs a very big brand to be worth a Short.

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
