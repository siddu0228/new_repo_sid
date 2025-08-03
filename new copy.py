import unittest
class Testdata(unittest.TestCase):
    def setUp(self):
        self.user_data = {'name': 'sidda','age':28}
    def test_age(self):
        self.assertEqual(self.user_data['age'], 28)



