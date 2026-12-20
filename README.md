# Number Guessing Game (Tkinter)

This project converts the Week 3 Session 2 console number-guessing exercise into a graphical Tkinter application.

## Original logic retained
- The secret number is selected randomly from 1 to 100.
- The player has a maximum of 3 attempts.
- The game gives a “Go higher” or “Go lower” hint after an incorrect guess.
- The game reports a correct guess or reveals the answer when attempts run out.

## Project Screenshot

![Tkinter Number Guessing Game](tkinter_assignment_screenshot.png)

## Tkinter widgets used
1. Frame — groups the application layout.
2. Label — displays headings, instructions, and status.
3. LabelFrame — groups the guess controls and history.
4. Entry — accepts the player's guess.
5. Button — checks the guess.
6. Checkbutton — turns hints on or off.
7. Radiobutton — changes the history text size.
8. Spinbox — displays the attempt limit.
9. ttk.Progressbar — shows used attempts.
10. Listbox — displays guess history.
11. Scrollbar — scrolls the history list.
12. Text — displays a short tip.
13. Canvas — displays a decorative bar.
14. Menu — provides Game and Help options.

## Run
Python 3 with Tkinter is required. Run:

```bash
python number_guessing_game.py
```

Tkinter is included with most standard Python installations. On some Linux systems, install the `python3-tk` package if needed.
