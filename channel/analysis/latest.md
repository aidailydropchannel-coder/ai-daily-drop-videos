# Latest growth analysis - 2026-12-23 (Wed, automated)

## Numbers (YouTube Analytics via vidIQ, to ~21 Dec)
**3,383 views** lifetime (585 engaged), **6 subscribers** (no change since 16 Dec). +188 views in ~4 days of data.
Traffic 16-22 Dec: search 178 (74%), Shorts feed 53, related video 4. Best new: 026 Meta Muse "Free AI Edits Your Photos" 140 views
in ~4 days. Worst ever: 025 Canva Dream Lab "Turned Pigeons Into a Dragon" **5 views** (same brand as 022 Canva Cora, 158).
**Biggest problem: the Sunday tutorials chase big keywords we cannot rank for (L002 36, L003 4, L004 8 views).** Full table: 2026-12-23.md.

## Rules for the next videos
1. **Frame-0 claim = what changes FOR THE VIEWER (NEW).** A gain or a loss on something millions use, in <= 4 words:
   "OLD VOICE IS GONE" (024, 81%) not a feature spec like "NOW IN KOREAN" (023, 38%). Test: would a person who never heard of
   the launch care? If not, rewrite the headline before rendering.
2. **Open on the real product IN MOTION when the company has a video** (022 pattern): official mp4/gif from the newsroom/blog in
   scene 0 clip 1 or 2. Still image only when no official video exists. Stock is never scene 0 clip 1.
3. **Something changes at 1 s**: 2 clips in scene 0, `hook_cut` 0.8-1.2 s, change 20+. A bright human face on a phone works as clip 2 (024).
4. **Keep 2-8 s bright and pleasant**: no dark/grim shot; before/after in one bright frame. Fix every dark-run RULE WARNING.
5. **Gemini/Google: max 1 Short every 2 weeks (CHANGED from 1 a week)**, and only for a big consumer launch. The last one was
   023 (15 Dec), so none before 29 Dec. Prefer ChatGPT, Canva, Instagram/WhatsApp, CapCut/TikTok, YouTube, Claude, phones.
6. **Link Shorts to the tutorials (NEW).** When a Short's brand/topic matches a Sunday tutorial (ChatGPT -> L002; Canva -> L004; study tools
   -> L003; next Sundays' tutorials), add to the description, right after the first line: "Full step-by-step tutorial: <tutorial title>
   on our channel." and record `related_long` (tutorial id) in state.json so the owner can link it in Studio.
7. **Title = a TASK the viewer can do, in the words they type (CHANGED 23 Dec, pattern):** "<Brand> + verb + everyday object + Free",
   e.g. "Meta Muse: Free AI Edits Your Photos From One Sentence" (140 views), "Canva Cora: Free AI That Designs Slides" (158).
   NEVER the result story ("Turned Pigeons Into a Dragon" 5 views, "Ruined Room to Cozy Home" 29). Test: would someone type
   these words into YouTube search? Honest no-catch note when TRUE ("No Watermark", "On Your Phone"). First description line repeats it.
8. **Reason to follow**: last line (<= 12 words) echoes the hook + "Follow for a free AI tool every week".
9. **Break the template**: next accent, alternate headline_y (~300-380 / ~560), vary scene order, no stock shot reused in 7 days.
10. DEMO on Tue + Thu (Cloudinary image quota still 0 until it resets: use official example media or a free in-app result).
11. Length 22-25 s, 62-70 words; voices am_michael / bf_emma; brand in the kicker and first 4 spoken words; post 16:00 PKT; check the
    previous Metricool post for ERROR; description line "New AI tutorial every Sunday on our channel."
12. **Post budget:** December has 16 of 20 posts used (to 028, 23 Dec); Shorts 24 + 25 Dec + L005 (27 Dec) + 29 Dec Short = 20. The Shorts for 30 and 31 Dec are
    made and committed but NOT scheduled (long video wins); tell the owner they are ready to upload by hand.
13. **Check the frame at 1.0-1.5 s (NEW):** the scene-0 cut must not look hazy/washed out (025 at 1 s and 3 s). If it does, set
    `hook_cut` so the cut lands on a sharp frame, or use a clip that is already bright and sharp at its start.

## Rules for the Sunday long tutorial (L004+)
A. Intro <= 10 s, then step 1 (no "in the next N minutes", no sting or chapter card before step 1).
B. Real product screen in the first 5 s and every chapter (official help-centre/newsroom media, `prompt` graphic, our result); stock only as cutaways.
C. Frame 0 = the finished result, with the title words on screen.
D. Title and thumbnail match the search phrase exactly; the first 30 s deliver the promise.
E. NEW: open with official product VIDEO where it exists (022 effect); keep the first 30 s bright (the dark-run rule applies too).
F. **CHANGED 23 Dec: a NEW feature, not a head keyword.** L002/L003/L004 aimed at big queries ("how to use ChatGPT for free",
   "best free AI tools for students", "how to use Canva AI", competition 47) and got 36 / 4 / 8 views: a 6-sub channel cannot
   win those. Pick a feature launched in the last ~6 weeks, in a brand our Shorts cover (ChatGPT, Canva, Claude, Meta AI, phones),
   where few tutorials exist yet: e.g. "how to use Canva Cora", "how to change ChatGPT voice" (028), "how to use Claude Quick
   Write" (027), "how to use Meta Muse photo editing" (026). The one vidIQ check: prefer competition under ~35 even at low volume.
   Title = the exact phrase: "How to Use <Feature> (<Brand> 2026 Tutorial)"; say the phrase in the first 30 s; chapter names are
   searchable terms. In the report, list the Shorts the owner should link to it.
G. Pay off the Short's promise in the first 5-10 s (YouTube blog, 14 Jul 2026): viewers arriving from a Short's link want that exact thing.
