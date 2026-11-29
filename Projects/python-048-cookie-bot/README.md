# Cookie Strategist

A bounded Selenium game-playing bot for the official course practice version of Cookie Clicker. It clicks the real game control, checks rendered affordable-store states, buys an available upgrade, and reports the displayed result. It never touches donation, purchase or unrelated controls. Audio is muted.

With Chrome and requirements.txt available, run python main.py --seconds 60. --visible shows the browser. The program creates its own browser session and does not use personal browser profiles. Selenium may need a compatible driver; set CHROMEDRIVER_PATH to an already installed driver to avoid automatic driver retrieval.

Run python -B -m unittest -v for amount parsing; set RUN_BROWSER_TESTS=1 only in an environment prepared for the real practice-game smoke test. No browser or Selenium package was installed on the Mac. The target game remains the instructor's/original game's application; its source and assets are not copied into this project.
