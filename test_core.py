# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import MagicMock,patch
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_pass(self):
        self.assertTrue(run(E)["compatible"])
    def test_double(self):
        self.assertIn("double_display_transform",run(dict(E,display_transform_applied=True,transforms=E["transforms"]+["display-transform"]))["issues"])
    def test_wrong_format(self):
        self.assertFalse(run(dict(E,source_format="png"))["compatible"])
    def test_order(self):
        self.assertFalse(run(dict(E,transforms=E["transforms"][::-1]))["compatible"])
    def test_unknown(self):
        self.assertRaises(ValueError,run,dict(E,source_space="unknown"))
    def test_inspect(self):
        from core import inspect
        a=MagicMock();p=a.GetProjectManager.return_value.GetCurrentProject.return_value;p.GetSetting.side_effect=lambda k:"demo" if k=="colorScienceMode" else None;self.assertEqual(inspect(a)["observed_settings"]["colorScienceMode"],"demo");p.SetSetting.assert_not_called()
