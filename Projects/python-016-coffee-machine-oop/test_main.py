import unittest
import main as m

class BehaviorTests(unittest.TestCase):
    def test_behavior(self):
        shop=m.CoffeeShop();self.assertEqual(shop.order('espresso','2'),m.Decimal('.50'));self.assertEqual(shop.register.revenue,m.Decimal('1.50'))
        before=dict(shop.maker.resources)
        with self.assertRaises(ValueError):shop.order('latte','1')
        self.assertEqual(shop.maker.resources,before);self.assertEqual(shop.register.revenue,m.Decimal('1.50'))
        shop.maker.resources['water']=0
        with self.assertRaises(ValueError):shop.order('espresso','10')
        self.assertEqual(shop.register.revenue,m.Decimal('1.50'))

if __name__ == "__main__":unittest.main()
