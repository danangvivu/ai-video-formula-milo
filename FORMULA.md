# LOCK-3 — Best AI Video Formula for Animation

A compact, repeatable formula for AI animation video that locks **character,
sound and quality** across every scene. Another creator can rerun it tomorrow
and get the same character, the same sound and the same look in every scene.

The graded entry is the 998-character text `main.py` writes to
`/output/entry.txt` (`python3 main.py --check` to see it). This file is the
same formula expanded, so a human can read the full reasoning behind it.

## 0. The one-line version

> One character sheet + one fixed seed + one reference image, one voice per
> character, one style at one resolution — every scene prompt built from the
> same blocks, and the last frame of each scene becomes the first frame of
> the next.

## 1. Prompt template

```
[CHAR] + [ACTION] + [SETTING] + [LIGHT] + [CAMERA] | style | seed 421337
| NEG: extra limbs, blur, text
```

`[CHAR]` is always the same verbatim block (see §2). `[ACTION]`,
`[SETTING]`, `[LIGHT]` and `[CAMERA]` are the only slots that change per
scene. Nothing else is ever retyped: retyping is how characters drift.

## 2. Character lock

| Lock | Value |
| --- | --- |
| Character sheet | Milo, small orange tabby, big green eyes, blue knitted scarf, white chest |
| Reference image | `milo_ref.png` — front, side and back views, fed into every clip |
| Seed | `421337`, fixed for every generation, every scene, every rerun |
| Rule | The same CHAR block appears verbatim in every scene prompt |

Build the reference first: generate Milo's turnaround sheet with Midjourney
(`--style raw --ar 3:4`, same seed), pick the best front view, and never
regenerate the character — only the scenes around him.

## 3. Sound lock

| Lock | Value |
| --- | --- |
| Voice | One voice per character: Milo's warm meow, ElevenLabs voice `Milo-Warm`, stability 0.45 |
| SFX | Soft rain loop, −18 dB, same loop in every scene |
| Music | Gentle piano, 72 BPM, C-major, the same 8-bar loop in every scene |
| Mix | −14 LUFS, dialogue −3 dB above music bed |

Record all of Milo's lines in one session with the same voice settings, so
the voice cannot drift between scenes. Music and rain never change tempo,
key or level — they are the glue the ear uses to believe the scenes belong
together.

## 4. Quality lock

| Lock | Value |
| --- | --- |
| Format | 9:16, 1080×1920, 24 fps |
| Style | Pixar-style 3D, soft warm lighting — one style string, every scene |
| Motion | Slow push-in only, 4-second clips, no cut inside a scene |
| Negative | `extra limbs, blur, text` in every prompt |

If a clip breaks the look (wrong fur colour, warped scarf, extra leg),
regenerate it with the same seed and the same prompt — never patch it by
changing the prompt, or the next scene will inherit the patch.

## 5. Tool chain

```
Midjourney (character ref) → Kling 2.1 image-to-video (seed-locked clips)
    → ElevenLabs (one voice per character) → CapCut (assemble + mix)
```

No step is interchangeable mid-project: swapping the video model halfway
through is the fastest way to lose the character.

## 6. Workflow

1. **Sheet + ref** — character sheet and `milo_ref.png` turnaround.
2. **Prompt each scene** — fill only the changing slots of the template.
3. **Render seed-locked** — same seed, same CHAR block, same negative.
4. **Voice + SFX + music** — one voice session, fixed loops, −14 LUFS mix.
5. **Continuity check** — last frame vs next first frame; Milo must match
   on fur, eyes, scarf and chest patch before the scene ships.

## 7. Applied scene by scene — Milo the Orange Cat and the Rain Lantern

- **S1.** Milo walks alone, gentle rain, lantern unlit, grey light.
  Prompt: `[CHAR] walks alone down a wet cobbled lane in gentle rain, holding
  an unlit paper lantern, grey-blue light, slow push-in | style | seed 421337
  | NEG: ...`
- **S2.** Lantern glows warm gold, rain turns to sparkles.
  Prompt: `[CHAR] lifts the paper lantern as it lights up warm gold, rain
  turning to sparkles around him, warm rim light, slow push-in | style |
  seed 421337 | NEG: ...`
- **S3.** Milo shares the light with friends under one big umbrella.
  Prompt: `[CHAR] shares the lantern light with his friends under one big
  umbrella, warm gold glow on every face, slow push-in | style | seed 421337
  | NEG: ...`

Sound per scene: S1 rain + piano, Milo's soft meow once; S2 piano swells,
rain thins into sparkle chimes; S3 piano + warm meow + friends' soft
murmurs, same mix throughout.

## 8. Carrying consistency from one scene to the next

- The **last frame** of each scene is exported and used as the **first
  frame + reference** of the next scene.
- Same seed, same negative prompt, same CHAR block — no exceptions.
- If Milo ever drifts, the fix is always: go back to `milo_ref.png` and
  the fixed seed, never edit the character description to match the drift.
- Rerun tomorrow with the same blocks and the same seed, and you get the
  same Milo.

## Run it

```sh
python3 main.py            # writes /output/entry.txt (998 chars, valid)
python3 main.py --check    # validate only
```

Deterministic: two runs produce byte-identical output. No network, no
credentials, no paid API — everything the entry needs is in this repo.
