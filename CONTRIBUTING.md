# Contributing

Thank you for helping more people get AI that sounds like them.

## Ways to help
- **Improve a skill:** sharper instructions, better defaults, clearer steps.
- **Add a new skill** that reads the brand brain (ideas in [GOOD_FIRST_ISSUES.md](GOOD_FIRST_ISSUES.md)).
- **Add an example brand brain** in `examples/<your-brand>/brand-brain.md` (real or fictional, no private details).
- **Translate** a skill or the README.
- **Improve the carousel template** or add new layouts.

## Rules for skills
1. Each skill is a folder in `skills/` with a `SKILL.md` that starts with frontmatter:
   ```
   ---
   name: my-skill          # kebab-case, same as the folder name
   description: Use when ...   # when Claude should use it, max 1024 chars, no angle brackets
   ---
   ```
2. Skills that write or design for a brand must **load the brand-brain skill first** and never hard-code one person's brand.
3. Keep `SKILL.md` under 500 lines. Put long references in a `references/` folder.
4. **Never commit** real phone numbers, server IPs, API keys, passwords or personal photo details.
5. Run `python3 tools/build.py --check` before opening a pull request.

## Pull requests
- One change per PR, with a short "what and why".
- Show an example output if your change affects what Claude writes or designs.
- First time? Comment on an issue first so others know you're on it.
