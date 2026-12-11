# Latest growth analysis - 2026-12-12 (Sat, automated)

## Numbers (YouTube Analytics via vidIQ, to 9 Dec)
**2,909 views** lifetime (453 engaged), **5 subscribers** (Metricool YTEV01; was 4 on 5 Dec). 22 views/day on 5-9 Dec vs 15/day the week before.
**90% of views come from YouTube search; the Shorts feed gave 9 views (0 engaged) in 1-9 Dec.**
Best new: 018 ChatGPT Christmas card 68 views; 019 Instagram AI label 44 views at 97% average viewed.
Worst: Gemini Shorts 016 (12), 017 (14), 020 (10, 2 days). Long tutorial L002: 22 views, average 26 s = 9.5% (L001: 36.6%).
Full table + frame review: channel/analysis/2026-12-12.md.

## Rules for the next videos
1. **Something changes at 1 s (engine-supported now).** Scene 0 gets 2 clips: clip 1 = the hook picture (AI result / official product
   image, sharp and bright), clip 2 = the payoff in motion (the product in use, the before/after other half, a screen). The engine cuts to
   clip 2 at `hook_cut` (default 1.0 s; you may set 0.8-1.2 in scene 0). `lint` warns on 1 clip; the render prints
   "frame 0 -> 1.3 s change" - fix it if under 20 (RULE WARNING).
2. **Frame 0 = the real thing, sharp and bright** (unchanged): DEMO = the AI result; NEWS = official product image/video from the company.
   Fix frame-0 brightness (100+) and detail (2+) warnings.
3. **Search first.** ~All our views come from search. Title = the words people type: product + task ("ChatGPT Christmas Card From
   1 Sentence", "Instagram AI Label"), <= 60 chars; first description line repeats it; tags = exact product + feature + task phrases.
   Prefer evergreen how-to/result topics (cards, room makeover, photo edits, study/work tricks) over one-day news; NEWS only for big,
   searched consumer stories (Instagram, WhatsApp, YouTube, ChatGPT, phones).
4. **Max 1 Google/Gemini Short per week** (pattern: 016/017/020 = 10-14 views vs 44-68 for ChatGPT/Instagram). Rotate ChatGPT, Instagram/
   WhatsApp/Meta, Canva, CapCut/TikTok, YouTube, Claude, phones.
5. **Break the template** (unchanged): next accent from accent_rotation, alternate headline_y (top ~300-380 / middle ~560), vary scene
   order, no stock shot reused within 7 days.
6. DEMO on Tue + Thu while the image quota allows; Cloudinary quota is 0 until it resets - then use a before/after built from official
   product media or a free in-app result, or a NEWS story with a visible result. Never buy credits.
7. Length 22-25 s, 62-70 words; voices am_michael / bf_emma only; last line <= 12 words echoing the hook + "Follow AI Daily Drop."
8. Brand in the first second: kicker = brand + benefit; first spoken sentence names the brand in its first 4 words.
9. Post at 16:00 PKT; check the previous day's Metricool post for ERROR first.
10. Keep series names (Free AI Tool #N, 3 AI Tools You Missed #N); description line "New AI tutorial every Sunday on our channel."

## Rules for the Sunday long tutorial (L003+)
A. **Intro <= 10 s, then step 1.** No "in the next five minutes I'll show you" line, no logo sting before step 1 (drop the `sting`
   segment or put it after chapter 1), no chapter title card before the first step - start step 1 by ~12 s.
B. **Show the real product screen in the first 5 s and in every chapter**: official help-centre / newsroom screenshots of the tool (max ~6),
   the `prompt` graphic for every prompt typed, and our own generated result. Generic stock (keyboards, students) only as short cutaways.
C. Frame 0 = the finished result the viewer will be able to make (payoff first), with the title words on screen.
D. Title and thumbnail must match the search phrase exactly (keyword-first), and the first 30 s must deliver what they promise.
