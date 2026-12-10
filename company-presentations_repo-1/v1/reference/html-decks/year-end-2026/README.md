# Year-end update 2026: From Budy to BudyII

This folder holds the deck for the 2026 year-end business update. The audience is friends, family, and investors on a Zoom call. The deck has 18 slides. Plan about 30 minutes for the story and 15 minutes for questions.

## Open the deck

Open `BudyII-Year-End-Update.html` in Chrome. It is one self-contained file. All images and the Dreamer and Doer slide are inside it, so you can send it as an attachment.

## Controls

| Key or button | Action |
| --- | --- |
| Right arrow, Space, or click | Next step or slide |
| Left arrow | Previous step or slide |
| A number, then Enter | Go to that slide |
| M, or click the slide title in the bottom bar | Open the slide list |
| G | Show all slides as a grid |
| F | Full screen |
| N | Speaker notes |
| R | Replay the animation on the current slide |
| Home / End | First / last slide |

Move the mouse to show the bottom navigation bar. It hides after 2.5 seconds.

## Slide order

1. Budy to BudyII (opening cut)
2. Today (agenda)
3. What senior living taught us
4. 74 interviews
5. The builder
6. Meet BudyII
7. What is BudyII
8. A builder's life is messy. Delegate it to BudyII.
9. AI does not take delegation
10. What is behind it (Dreamer and Doer)
11. Call and email
12. Let's build together (email Samay: ksamay@budy.bot)
13. Questions
14. Appendix
15. Beta stories
16. The split
17. By invitation only (appendix)
18. Do you see yourself here? (appendix)

## Edit the deck

The deck is built from the BudyII deck in `../budyii-deck.html` on the `add-budyii-deck` branch.

| File in `src/` | Content |
| --- | --- |
| `new-parts.html` | The new slides and their CSS. Each slide is a block `<!--S:name-->...<!--/S-->`. |
| `base.html` | The original BudyII deck: the engine and the five product slides. |
| `build.py` | Merges the new slides with the original slides and sets the slide order. Writes `src/index.html` and `src/arch.html`. |
| `finalize.py` | Adds the navigation bar, the slide list, and the number jump. Writes the single file `../BudyII-Year-End-Update.html`. |
| `*.png`, `*.jpg` | Logos, the BudyII robot, and the founder photo. |

To change text, edit `src/new-parts.html`. To change the slide order, edit the `order=[...]` line in `src/build.py`.

Then run these commands from `src/`:

```bash
python3 build.py . && python3 finalize.py .
```

The commands need only Python 3. They do not need a package install.

`src/index.html` is a multi-file version of the same deck. It needs the image files and `arch.html` beside it.
