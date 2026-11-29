import unittest,os
@unittest.skipUnless(os.environ.get('RUN_BROWSER_TESTS')=='1','Requires the existing Chrome installation on the remote runner')
class BrowserBehavior(unittest.TestCase):
 def test_actual_chrome_game(self):
  from browser import browser
  from main import play
  driver=browser()
  try:
   result=play(driver,8);self.assertGreater(result['frames_observed'],5);self.assertGreater(result['jumps'],0)
  finally:driver.quit()
