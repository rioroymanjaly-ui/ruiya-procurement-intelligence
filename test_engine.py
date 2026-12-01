import unittest
from datetime import date,timedelta
from engine import evaluate
class TestEngine(unittest.TestCase):
 def setUp(self):
  self.r=dict(part='A',condition='New',qty=10,sale=180,max_days=21,confirmed=True,demo=False)
  self.q=dict(supplier='A',part='A',condition='New',unit=65,freight=250,duty=4,other=50,moq=10,stock=10,days=14,verified=True,compliance=True,source='reference',expiry=str(date.today()+timedelta(days=1)),demo=False,quality=90,delivery=80)
 def test_cost(self): self.assertEqual(evaluate(self.r,self.q)['landed'],986)
 def test_profit(self): self.assertEqual(evaluate(self.r,self.q)['contribution'],814)
 def test_review(self): self.assertEqual(evaluate(self.r,self.q)['status'],'REVIEW REQUIRED')
 def test_score(self): self.assertEqual(evaluate(self.r,self.q)['score'],85)
 def test_blockers(self):
  for key,val,expected in [('part','B','part mismatch'),('condition','Used','condition mismatch'),('moq',11,'MOQ'),('stock',0,'stock'),('days',30,'lead time'),('verified',False,'supplier evidence'),('compliance',False,'compliance'),('expiry','2000-01-01','expired'),('demo',True,'simulation')]:
   with self.subTest(key=key): self.assertIn(expected,evaluate(self.r,dict(self.q,**{key:val}))['blockers'])
 def test_buyer(self): self.assertIn('buyer not confirmed',evaluate(dict(self.r,confirmed=False),self.q)['blockers'])
 def test_threshold(self): self.assertIn('below EUR 300',evaluate(dict(self.r,sale=20),self.q)['blockers'])
 def test_negative(self):
  with self.assertRaises(ValueError): evaluate(self.r,dict(self.q,unit=-1))
if __name__=='__main__': unittest.main()
