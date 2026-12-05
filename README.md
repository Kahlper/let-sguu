# Number Guessing Game

A small Python game, organized so it is easy to read, test, and extend.

## Files

| File | Purpose |
| --- | --- |
| `number_guess.py` | The game: constants, logic (`Game`), UI functions, `main()` |
| `test_number_guess.py` | Automated tests for the game logic |

## Run it

Locally:

```bash
python number_guess.py
```

In Google Colab:

```python
!git clone https://github.com/<your-username>/<your-repo>.git
%cd <your-repo>
%run number_guess.py
!pip install -q pytest && pytest
```

Replace `<your-username>` and `<your-repo>` with your real GitHub username and
repository name (without the `<` `>`).

Use `%run`, not `!python`: only `%run` lets you type answers to `input()` in a
Colab cell.

## Put it on GitHub

```bash
git init
git add .
git commit -m "Add number guessing game"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

## Ideas to extend it

- Difficulty levels (change `MAX_NUMBER` and `MAX_ATTEMPTS`)
- A score that saves to a JSON file
- "Hot / cold" hints based on distance
- Let the computer guess your number (binary search!)
