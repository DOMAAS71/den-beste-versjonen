import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from beregn_maal import beregn

class Maal(unittest.TestCase):
    def test_pilot(self):
        r=beregn({"for_kjerne_min":144,"for_arbeid_min":480,"etter_kjerne_min":240,"etter_arbeid_min":480,"frigjort_min":120,"flyttet_min":96,"for_min_per_oppgave":30,"etter_min_per_oppgave":20,"sammenlignbart_volum":12,"for_uten_omarbeiding":10,"for_leveranser":12,"etter_uten_omarbeiding":11,"etter_leveranser":12,"ny_metode":3,"anledninger":4})
        self.assertEqual([r["for_kjerne_prosent"],r["etter_kjerne_prosent"],r["endring_prosentpoeng"],r["verdifaktor_prosent"],r["beregnet_netto_min"],r["adopsjon_prosent"]],[30,50,20,80,120,75])
        self.assertAlmostEqual(r["for_kvalitet_prosent"],83.3333333333)
        self.assertAlmostEqual(r["etter_kvalitet_prosent"],91.6666666667)
    def test_mangler(self):
        self.assertIsNone(beregn({})["verdifaktor_prosent"])
    def test_null(self):
        self.assertIsNone(beregn({"frigjort_min":0,"flyttet_min":0})["verdifaktor_prosent"])
        self.assertEqual(beregn({"frigjort_min":100,"flyttet_min":0})["verdifaktor_prosent"],0)
    def test_feil(self):
        for d in ({"frigjort_min":10,"flyttet_min":11},{"for_kjerne_min":1,"for_arbeid_min":0},{"ny_metode":True},{"frigjort_min":-1},{"falskt_felt":12}):
            with self.assertRaises(ValueError): beregn(d)
    def test_forverring(self):
        self.assertEqual(beregn({"for_min_per_oppgave":20,"etter_min_per_oppgave":30,"sammenlignbart_volum":12})["beregnet_netto_min"],-120)
if __name__=="__main__": unittest.main()
