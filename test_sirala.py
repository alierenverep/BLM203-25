import unittest
from itertools import product
from sirala import calistir, selection, insertion, oku, dogrula


class TestSirala(unittest.TestCase):
    def kontrol(self, d, beklenen):
        for f, sonuc in zip((selection, insertion), beklenen):
            self.assertEqual(calistir(list(enumerate(d)), f)[1:3], sonuc)

    def test_01_normal(self):
        self.kontrol([3, 1, 2], [(3, 4), (3, 4)])

    def test_02_bos(self):
        self.kontrol([], [(0, 0)] * 2)

    def test_03_tek(self):
        self.kontrol([9], [(0, 0)] * 2)

    def test_04_sirali(self):
        self.kontrol([1, 2, 3, 4], [(6, 0), (3, 0)])

    def test_05_ters(self):
        self.kontrol([4, 3, 2, 1], [(6, 4), (6, 9)])

    def test_06_esit(self):
        self.kontrol([5, 5, 5], [(3, 0), (2, 0)])

    def test_07_negatif(self):
        self.kontrol([0, -2, 4], [(3, 2), (2, 2)])

    def test_08_kararlilik(self):
        for f, ids in [(selection, [3, 2, 1]), (insertion, [3, 1, 2])]:
            self.assertEqual([x[0] for x in calistir(oku("2,2,1"), f)[0]], ids)

    def test_09_metin(self):
        self.assertRaises(ValueError, oku, "1,x")

    def test_10_bos_alan(self):
        self.assertRaises(ValueError, oku, "1,,3")

    def test_11_kimlik(self):
        self.assertRaises(ValueError, dogrula, [(1, 2), (1, 3)], [(1, 2), (1, 3)])

    def test_12_deger(self):
        self.assertRaises(ValueError, dogrula, [(1, 2)], [(1, 3)])

    def test_13_taramali(self):
        for d in product(range(3), repeat=6):
            veri = list(enumerate(d))
            for f in (selection, insertion):
                a, k, w, m, _ = calistir(veri, f)
                self.assertEqual([v for i, v in a], sorted(d))
                if f == selection:
                    self.assertEqual(k, 15)
                    self.assertLessEqual(w, 10)
                else:
                    self.assertEqual(a, sorted(veri, key=lambda x: x[1]))
                    ters = sum(x > y for i, y in enumerate(d) for x in d[:i])
                    hareket = sum(any(x > y for x in d[:i]) for i, y in enumerate(d))
                    self.assertEqual(w, ters + hareket)

