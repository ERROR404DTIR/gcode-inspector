import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import analyze
class Tests(unittest.TestCase):
 def test_absolute_moves_and_extrusion(self):
    r=analyze("G21\nG90\nM82\nG1 X10 Y0 E2 F600\n;LAYER:0\n")
    self.assertEqual(r["extruded_mm"],2); self.assertEqual(r["xyz_travel_mm"],10); self.assertEqual(r["layers"],1)
 def test_relative_extrusion(self):
    r=analyze("G21\nM83\nG1 E1 F60\nG1 E-0.5\nG1 E1\n")
    self.assertEqual(r["extruded_mm"],2)
 def test_inches_are_converted(self):
    r=analyze("G20\nG90\nG1 X1 F60\n")
    self.assertAlmostEqual(r["xyz_travel_mm"],25.4)
 def test_bad_diameter(self):
    with self.assertRaises(ValueError): analyze("G1 X1",0)
 def test_move_count(self):
    self.assertEqual(analyze("G1 X1 F100\nG0 X2\n")["moves"],2)
if __name__=="__main__": unittest.main()
