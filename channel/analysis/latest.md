# Latest growth analysis - 2026-12-05 (Sat, automated)

## Numbers (YouTube Analytics via vidIQ, to 4 Dec; public counts for the newest)
~2,770 views in total (2,737 in YouTube Analytics to 4 Dec + 37 public on 018/019), **4 subscribers** (Metricool YTEV01 is the running total; earlier "~29" was a counting mistake).
Daily views fell from ~100-150 (20-25 Nov) to 4-18 (28 Nov - 2 Dec). **The Shorts feed gave us 2 views in 7 days**
(28 Nov - 4 Dec) vs ~270 a week before; nearly all views now come from YouTube search on older Shorts.
Newest: 017 Gemini skills 4 views in 3 days, 018 ChatGPT card DEMO 29 in 2 days (best), 019 Instagram AI label 8 in 1 day.
Only 6-29% of views have ever been engaged. Full table: channel/analysis/2026-12-05.md.

## Rules for the next videos
1. **Frame 0 = the real thing, sharp and bright.** Scene 0 footage must start with a `{"url": ..., "q": ...}` image:
   DEMO = the AI result itself; NEWS = an official product image/screenshot from the company's own newsroom or help page
   (max 2 official stills per video). Stock-only opener only if no official media exists; then a sharp, in-focus,
   daylight clip (no bokeh, no dark rooms). `make_short.py lint` and the post-render frame-0 check print RULE WARNINGs:
   fix them (brightness 100+, background detail 2+) unless impossible, and say why in learnings.
2. **Something changes on screen by 1 s.** Scene 0 lasts at most ~1.5-2 s of speech (one short sentence), then cut to the
   payoff (result full screen, the feature in action). No 3-second static opening.
3. **Break the template every video.** Set `"accent"` in script.json to the next colour in state.json `accent_rotation`
   (then advance `next_accent_index`). Alternate scene-0 `headline_y` between top (~300-380) and middle (~560); vary the
   scene order (not always hook → feature → feature → flow → cta: e.g. result → prompt → result → tip → cta, or
   stat → feature → vs → cta). Never reuse a stock shot from the last 7 days.
4. **DEMO first.** Tue + Thu stay DEMO; on NEWS days, if the story has a visible result (an image, a screen, a before/after),
   show it as the opener. Image quota rule from CLAUDE.md still applies (one generated image per video, stop under 8 units).
5. **Length 22-25 s**, 62-70 words. Run `python3 engine/make_short.py lint <id>` and fix every RULE WARNING.
6. **Voices: am_michael and bf_emma only** (bm_george = long video only).
7. **Brand variety:** never more than 2 Google/Gemini Shorts in a row. Prefer ChatGPT, Instagram/WhatsApp, YouTube, TikTok,
   Claude, phones, free tools everyone can try.
8. Brand in the first second: scene-0 `kicker` = brand + benefit; first spoken sentence names the brand in its first 4 words
   and states the concrete result.
9. **Last line <= 12 words**, echoes the hook word + "Follow AI Daily Drop." Next-episode info only in the description.
10. Topic: something most phone users already use or want free; one product, one concrete result.
11. **Titles for search** (search is now ~all our traffic): product name first, plain words people type, <= 60 chars.
    First description line repeats the product name. 8-12 tags with the exact product + feature names.
12. Hooks: `number`, `question` (brand first), `you-can-now`, `shock-claim`. Avoid `warning` for now.
13. Post at 16:00 PKT. Before scheduling, check the previous day's Metricool post for status ERROR.
14. Keep the series names (Free AI Tool #N, 3 AI Tools You Missed #N) ; the description line about Sunday now reads
    "New AI tutorial every Sunday on our channel." (the Sunday video is a search tutorial, not weekly news).
