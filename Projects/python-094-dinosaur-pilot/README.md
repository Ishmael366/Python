# Dinosaur Pilot

A bounded pixel-based controller for the actual built-in Chrome dinosaur game at chrome://dino/. It captures the game canvas, looks for contrasting obstacle pixels ahead of the dinosaur and sends jump keys with a cooldown. It supports light and dark backgrounds. This is automation of the original game, not a recreated browser game, a replacement demo, or a guaranteed high-score bot.

## Run

Use Python 3.12, an existing Chrome installation and a compatible driver. Install requirements.txt in your own virtual environment. Set CHROMEDRIVER if your driver is already installed; the browser helper otherwise uses Selenium Manager. `python main.py --visible --seconds 60` runs for at most one minute. Close the browser or interrupt the command to stop. Browser audio is muted.

`python -m unittest -v` checks the image classifier; `RUN_BROWSER_TESTS=1 python -m unittest -v` also opens the actual offline Chrome game and verifies observed frames and jump actions. No social account, external website, paid service or uploaded screenshots are used.
