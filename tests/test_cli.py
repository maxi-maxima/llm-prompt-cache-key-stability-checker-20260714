import unittest, tempfile, os, subprocess, sys
class T(unittest.TestCase):
 def test_scan(self):
  p=tempfile.mktemp(); open(p,'w').write('Build at 2026-07-14 10:11 with session_id abc')
  out=subprocess.check_output([sys.executable,'llm-prompt-cache-key-stability-checker-20260714.py',p],text=True)
  self.assertIn('timestamp',out); self.assertIn('nonce_word',out)
