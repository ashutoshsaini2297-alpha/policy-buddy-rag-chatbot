import unittest
from demo import answer
class RetrievalTests(unittest.TestCase):
 def test_registration_source(self): self.assertIn('registration.md',answer('Where is OPD registration counter?'))
 def test_unknown_abstains(self): self.assertIn('Insufficient',answer('What is the cafeteria menu?'))
if __name__ == '__main__': unittest.main()
