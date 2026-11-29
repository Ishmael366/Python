import unittest
import main as m

class BehaviorTests(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(m.transform('Attack at Dawn!',3),'Dwwdfn dw Gdzq!')
        self.assertEqual(m.transform('Abc Z!',-1),'Zab Y!')
        self.assertEqual(m.transform(m.transform('Café 123',53),-53),'Café 123')

if __name__ == "__main__":unittest.main()
