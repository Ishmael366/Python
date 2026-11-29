import unittest
import main as m

class BehaviorTests(unittest.TestCase):
    def test_behavior(self):
        from decimal import Decimal
        stock={'water':300,'milk':200,'coffee':100};ok,change,_=m.purchase(stock,'latte','3');self.assertTrue(ok);self.assertEqual(change,Decimal('.50'));self.assertEqual(stock['water'],100)
        before=dict(stock);ok,refund,_=m.purchase(stock,'latte','3');self.assertFalse(ok);self.assertEqual(refund,3);self.assertEqual(stock,before)
        stock={'water':300,'milk':200,'coffee':100};before=dict(stock);self.assertFalse(m.purchase(stock,'espresso','1')[0]);self.assertEqual(stock,before)

if __name__ == "__main__":unittest.main()
