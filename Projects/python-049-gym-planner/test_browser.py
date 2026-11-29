import unittest,os
@unittest.skipUnless(os.environ.get('RUN_BROWSER_TESTS')=='1','Explicit remote practice-site test only')
class BrowserBehavior(unittest.TestCase):
 def test_booking_and_rerun_do_not_duplicate(self):
  from browser import browser
  from main import plan
  driver=browser()
  try:
   before=plan(driver);self.assertTrue(before['read_only']);self.assertGreater(len(before['candidates']),0)
   booked=plan(driver,book=True,waitlist=True);self.assertEqual(booked['failed'],0,booked);self.assertTrue(booked['verification_passed'])
   repeated=plan(driver,book=True,waitlist=True);self.assertEqual(repeated['booked'],0);self.assertEqual(repeated['waitlisted'],0)
  finally:driver.quit()
