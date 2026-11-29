import unittest,os
@unittest.skipUnless(os.environ.get('RUN_BROWSER_TESTS')=='1','Browser smoke is run explicitly in CI')
class BrowserBehavior(unittest.TestCase):
 def test_actual_practice_game(self):
  from browser import browser
  from main import play
  driver=browser()
  try:
   result=play(driver,seconds=5);self.assertGreater(result['clicks'],0);self.assertIn('cookie',result['cookies_display'].lower())
  finally:driver.quit()
