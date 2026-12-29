# Brand Brain Skills

[Português](docs/README.pt.md)

**Free Claude skills that make AI write, design and build like *your* brand, not like a robot.**

Most people re-explain their brand to AI in every single chat: their tone, their colours, the words they never use, how they want things done. These skills fix that. You fill in one **Brand Brain** file once (or let Claude interview you), and every skill reads it before it writes a caption, designs a carousel or plans an app.

Built by **Sufficient Grace (Aladetuyi Mayowa)**, a Lagos founder, from the exact system he uses to run his businesses. Free and open source under the MIT license.

---

## The skills

| Skill | What it does |
|---|---|
| **brand-brain** | Holds your brand identity, voice, visuals and rules. Interviews you to fill it in if it's empty. Every other skill reads it first. |
| **brand-voice** | Writes captions, posts, scripts and broadcasts in *your* voice, then runs a four-lens review (strategy, psychology, trust, long-term brand risk) before handing anything over. |
| **carousel-engine** | Builds premium editorial carousels in your brand from one HTML file and exports every slide as a high-res JPEG plus a ZIP. |
| **app-builder** | For non-technical founders: turns an app idea into a full blueprint (PRD → TRD → App Flow → UI/UX → Backend Schema → Implementation Plan), and gives server steps one at a time in plain language. |

---

## Install (no coding needed)

### Claude app (claude.ai, desktop or mobile)
1. Go to the [latest release](../../releases/latest) and download the `.skill` files (or download this repo as a ZIP and run `python3 tools/build.py`).
2. In Claude, open **Settings → Capabilities → Skills** and upload each `.skill` file. *(Menu names can change; look for "Skills".)*
3. Start a new chat and say: **"Set up my brand brain."** Claude will interview you and fill it in.
4. Download the filled-in brand brain Claude gives you, put it in `skills/brand-brain/references/brand-brain.md`, rebuild, and re-upload **brand-brain** so it remembers you permanently.

### Claude Code
```bash
git clone https://github.com/Yomigold/brand-brain-skills.git
cp -r brand-brain-skills/skills/* ~/.claude/skills/
```
Then edit `~/.claude/skills/brand-brain/references/brand-brain.md`, or ask Claude to "set up my brand brain".

---

## Try it

> "Set up my brand brain."
>
> "Write tomorrow's Instagram caption about why cheap customers cost the most."
>
> "Turn this script into a carousel." *(paste your script)*
>
> "I have an app idea: a booking app for hairstylists in Lagos."

---

## See a real example

[`examples/sufficient-grace/brand-brain.md`](examples/sufficient-grace/brand-brain.md) is a complete, real brand brain: identity, voice rules, content structure, colour palette, carousel system and business rules. Use it as a guide for filling in yours.

---

## Repo layout

```
skills/
  brand-brain/       SKILL.md + references/brand-brain.md (your brand lives here)
  brand-voice/       SKILL.md
  carousel-engine/   SKILL.md + templates/carousel-template.html + scripts/export_slides.py
  app-builder/       SKILL.md
examples/            completed brand brains
tools/build.py       validates every skill and packages dist/*.skill
```

## Build and validate

```bash
python3 tools/build.py          # validate + create dist/*.skill
python3 tools/build.py --check  # validate only
```

The build fails if a skill is badly formatted or if it spots something that looks like a secret key or server IP, so private details never slip into a public skill.

---

## Contributing

Everyone is welcome, especially creators, founders and developers across Africa. Add a new skill, improve a prompt, add an example brand brain, or translate a skill.
Start with [CONTRIBUTING.md](CONTRIBUTING.md) and the [good first issues](GOOD_FIRST_ISSUES.md).

## License

MIT © Sufficient Grace Aladetuyi

*Sufficient Grace | Structure First. Scale Second.*
