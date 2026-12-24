---
name: project-card
description: Design the picture of a project in the house style, following Apple's Human Interface Guidelines - the social preview or README banner (one big name, one sentence, one shape on black), or a README picture that explains features with examples. Use when the user asks for a picture, card, banner, cover or social preview for a repository or README, or to redo one ("görsel hazırla", "görseli yenile", "radar görseli gibi").
---

# Project card

Every project has a picture of the same family. Two kinds:

- **Card** (1280×640): the social preview, and the top of the README. Examples: `examples/radar-card.py`, `examples/github-card.py`.
- **Examples** (1280 wide, as high as needed): what the project does, in about five rows, each with a wrong and a right version. Example: `examples/radar-examples.py`.

## Steps

1. Read the project's README and any picture it has. Say in one sentence what the project does; that sentence is the card.
2. Choose one shape that shows that idea (radar: a screen with one blip; `.github`: one document and the projects around it). Not a generic icon, and not three ideas.
3. Copy the nearest example into a temporary folder and change it. Do not edit the examples here.
4. Draw it: `render.sh <script.py> <folder> <name> [height]`. It writes `<name>.svg` and `<name>.png` (twice the size) and a 480-pixel copy to check.
5. Open both the large and the small picture and look. Fix whatever touches, sticks out, is cut off or cannot be read, then draw again.
6. Put both files in `.github/assets/`, with alt text in the README that says what the picture shows. Send the picture to the user.

## Rules

From Apple's [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/) (layout, typography, color, app icons, materials):

- **One idea.** Take things away until only what explains the project is left.
- **Order by importance:** the name first, then one sentence, then the shape.
- **Align and leave space:** 96 pixels at both sides; the name and the sentence start on the same line.
- **One typeface,** at regular to bold weights, never thin or light. Nothing smaller than 20 pixels on a 1280 canvas.
- **One meaning for each color,** and never color alone: a word, an underline or a shape says the same.
- **Depth from filled, overlapping, see-through layers,** not from thin lines.
- **Glass only once,** on the one label.
- **Enough contrast** for all text.

Decided by the user:

- **Plain black background** (`#000`). Rings, dots and grain were tried and turned down.
- **Inter,** from `fonts/`. Apple's own SF fonts are not licensed for this. Google Sans was tried and not chosen.
- No Apple logo, and nothing that makes it look like a product of Apple.

Measures that work: disc centered at 948,320 with radius 236; name 140 to 164 pixels, semibold, letter spacing -5; sentence 36 pixels, medium, `#a1a1a6`, in two lines. A name with a letter that hangs below the line (g, p, y) sits higher, as in `github-card.py`. Each project may have its own color for the disc (radar green, `.github` blue).

In an examples picture, every example is real: run it through the project first. Wrong is orange and underlined, right is green.

## Limits

- Text in the picture is American English, and follows the project's own rules.
- GitHub's social preview takes a PNG under 1 MB, and only the user can upload it: Settings → Social preview.
- Committing, signing and pushing follow the project's `CONTRIBUTING.md`; the user signs and pushes.
