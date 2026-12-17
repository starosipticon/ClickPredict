import unittest
from PIL import Image
from unittest.mock import patch
from tempfile import TemporaryDirectory
from pathlib import Path
from clickpredict.analysis import analyze_image
from clickpredict.feedback import record_choice

class AlphaTests(unittest.TestCase):
    def test_analysis(self):
        _, r = analyze_image(Image.new('RGB',(100,100),'black'),'Demo',True)
        self.assertEqual(r['predicted_ctr'],5.24)
        self.assertEqual(len(r['recommendations']),2)
    def test_rights(self):
        self.assertIsNone(analyze_image(Image.new('RGB',(10,10)), 'Demo',False)[1])
    def test_missing(self):
        self.assertIsNone(analyze_image(None,'Demo',True)[1])
    def test_title(self):
        self.assertIsNone(analyze_image(Image.new('RGB',(10,10)), ' ',True)[1])
    def test_feedback(self):
        with TemporaryDirectory() as d, patch('clickpredict.feedback.LOG',Path(d)/'feedback.jsonl'):
            self.assertIn('сохранено',record_choice({'record_id':'test'},'Передать на проверку'))
            self.assertIn('pending_review',(Path(d)/'feedback.jsonl').read_text())
            self.assertIn('допустимое',record_choice({'record_id':'test'},'invalid'))
if __name__ == '__main__': unittest.main()
