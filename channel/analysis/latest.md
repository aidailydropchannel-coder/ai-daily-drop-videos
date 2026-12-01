# Latest growth analysis - 2026-12-02 (Wed, automated)

## Numbers (YouTube Analytics via vidIQ, to 1 Dec)
~2,724 views (15 Shorts + long video #1), about 29 subscribers (Metricool daily counts; 28-30 Nov not reported yet).
Views slowed to ~36 a day (28 Nov - 1 Dec) from ~100 a day on 24-25 Nov. New Shorts get 14-160 views; only 10-29% of
views are engaged (most viewers swipe in the first seconds). Newest: 014 3 AI Tools #1 = 29 views (10% engaged, worst);
015 Black Friday = 53 views (13%). Best recent: 012 Free AI Tool #1 = 158 views, 25% engaged, 63% viewed.
~30% of Shorts views come from YouTube search (product names: "ai mode", "gemini black friday", "ai news").
Full table: channel/analysis/2026-12-02.md.

## Rules for the next videos
1. **Length 22-25 s.** Run `python3 engine/make_short.py lint <id>` after writing the script (render runs it too) and fix
   every RULE WARNING before rendering.
2. **Voices for Shorts: am_michael and bf_emma only** (state.json voice_rotation). bm_george had the lowest engaged % in
   every week; he narrates only the Sunday long video (state.json long_voice).
3. **Brand variety:** never more than 2 Google/Gemini Shorts in a row (012-017 were 5 of 6). Next Shorts should lead with
   ChatGPT/OpenAI, Instagram/WhatsApp/Meta, YouTube, TikTok, Claude, Apple/Samsung phones, or a free tool everyone can try,
   when a verified story exists. Gemini again only if it is clearly the biggest free story.
4. Frame 0 = full bold headline + caption + a bright, moving shot. Headline in ALL CAPS, 2-3 short lines (017 style).
   **Fresh scene-0 shot every time:** never reuse the same stock person/look as any Short of the last 7 days
   (014, 015, 017 all opened on a near-identical young woman with a phone). Prefer the product on a phone screen,
   hands using a phone/laptop, or an official company image (max 2 stills); faces only if clearly different.
5. **Brand in the first second:** scene-0 `kicker` = brand + benefit ("CHATGPT · FREE"); the first spoken sentence names
   the brand in its first 4 words AND states the concrete result. Never open with a brand-less question.
6. **Last line = short loop back, max 12 words:** the comment question that echoes the hook's key word + "Follow AI Daily
   Drop." (e.g. hook "ChatGPT now ...", end "Would you let ChatGPT do that? Follow AI Daily Drop."). Put "next episode on
   Tuesday" only in the description, not in the voice. Test for 4 Shorts (018-021), then compare engaged %.
7. Topic must be something most phone users already use or want free. One product, one concrete result; name who it is for
   when it fits ("for students").
8. 3 AI Tools You Missed: the broadest item first and ~half the time; the other two get one line each. If the week has no
   broad item, make a single-tool Short instead (014 with three equal items got 29 views).
9. **Titles for search:** product name as the first word(s), plain words people type ("ChatGPT", "Gemini free",
   "Instagram AI"), <= 60 chars, then the benefit. The first description line repeats the product name.
10. Hooks: `number`, `question` (brand first), `you-can-now`, `shock-claim`. Avoid `warning` for now.
11. Post every Short at 16:00 PKT. Before scheduling, check the previous day's Metricool post for status ERROR.
12. Use the numbered series names in titles and thumbnails (Free AI Tool #N, 3 AI Tools You Missed #N).
13. Description first line after the summary: "Full AI news every Sunday: AI News This Week on our channel."
