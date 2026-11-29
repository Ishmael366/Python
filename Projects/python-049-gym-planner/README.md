# Class Planner

A Selenium planner for the actual course's Snack & Lift practice app. It selects upcoming Tuesday/Thursday classes at a configured time, recognises existing reservations, optionally books or joins a waitlist, retries simulated network failures, and verifies the rendered My Bookings result. The application stores dummy practice data in the browser; this project does not target a real gym or make real appointments.

Run python main.py to inspect the plan without booking. --book enables practice reservations; --waitlist also enables full-class waitlists. --time 18:00 changes the desired class time. The official public student fixture credentials are used by default, or supply GYM_EMAIL and GYM_PASSWORD. No personal browser profile is reused, and audio is muted.

Chrome plus requirements.txt are needed. No browser packages were installed on the Mac. Model checks run with python -B -m unittest -v; RUN_BROWSER_TESTS=1 enables the real practice-app test in a prepared remote environment. CSS and ID selectors come from the instructor's published UI guide and component source; the app's code, photos and assets are not republished here.
