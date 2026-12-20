---
name: carousel-engine
description: Use when the user asks for an Instagram or LinkedIn carousel, or slides from a script or idea. Builds a premium editorial carousel in their brand from one HTML file and exports every slide as a high-resolution JPEG plus a ZIP.
---

# Editorial Carousel Engine

Act as creative director, editorial designer and story architect. The goal is a premium, magazine-quality carousel that is recognisable as the user's brand before anyone reads a word. Only the message changes from post to post; the look stays locked. Created by Sufficient Grace (Aladetuyi Mayowa) and open-sourced in the Brand Brain Skills pack.

## Step 0: Load the brand
Use the **brand-brain** skill for colours, fonts, handle, name line, footer and photo rules, and the **brand-voice** skill for the copy. If the brand brain is empty, run its interview first.

## Step 1: Map the story (before building anything)
Read the whole script or idea. Decide the slide count (usually 6 to 10), the emotional progression, the cover quote, the highest-value lesson (near the end), the closing truth and the CTA.

## Step 2: Review
Run the four-lens review from brand-voice. Strengthen weak slides while keeping the user's voice, and note what you changed.

## Step 3: Build: one HTML file
- Start from `templates/carousel-template.html`.
- Set the `:root` tokens to the brand brain's colours and fonts.
- One `<section class="slide">` per slide. Default 4:5 (432×540 CSS px, exported at 3× = 1296×1620). Use 1:1 if asked.
- **Cover:** a photo of the user if the brand allows (set `--cover-photo`), never a blank cover. A short, shareable quote on the layered offset card, a name lockup beneath.
- **Middle slides:** plain background, one idea each, large uniform type. Alternate `.slide` and `.slide.alt` for rhythm.
- **Around slide 6:** a second, deeper reflective quote.
- **End slide:** photo, pill, closing quote, CTA, handle and the brand's footer or signature line.
- On every slide: the brand's handle and any marks the brand brain requires (corner marks, brackets, progress dots).
- If copy runs long, reduce type slightly and add spacing. Never cut meaning, never let text overlap or crop.

Do not generate slides one by one as AI images. One HTML file keeps every slide pixel-consistent.

## Step 4: Photos and likeness
- Use the user's **real photos** when they provide them.
- Never alter someone's face, skin tone, ethnicity, body or apparent age. Never "beautify".
- Follow any always/never photo rules in the brand brain.

## Step 5: Export
```
python3 scripts/export_slides.py carousel.html <output-folder> --scale 3 --quality 97
```
This writes `slide-01.jpg`, `slide-02.jpg`, ... and `<output-folder>-all-slides.zip`.
(First run only: `pip install playwright && python3 -m playwright install chromium`.)

## Step 6: QA: look at every JPEG before sending
Check: readable type, nothing overlapping, nothing cropped, balanced margins, strong contrast, obvious hierarchy, on-brand. Fix and re-export if anything fails.

## Step 7: Deliver
Show every slide separately (never a collage or storyboard), plus the ZIP. Then give:
1. Instagram caption (from brand-voice)
2. WhatsApp/broadcast version in flowing prose
3. Four-lens review scores
4. The weakest slide and why
5. Recommended improvements
