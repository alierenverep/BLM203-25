"""BLM203-25 | Bellekteki her yuva bir ölçüm kaydı tutar."""
import argparse
import csv
import random
from time import perf_counter_ns
from statistics import median


class Sayac:
    def __init__(self, n):
        self.karsilastirma = 0
        self.hucre = [0] * n

    def kucuk(self, x, y):
        self.karsilastirma += 1
        return x[1] < y[1]

    def yaz(self, a, i, kayit):
        a[i] = kayit
        self.hucre[i] += 1


def selection(a, s):
    for i in range(len(a) - 1):
        en_az = i
        for j in range(i + 1, len(a)):
            if s.kucuk(a[j], a[en_az]):
                en_az = j
        if en_az != i:
            eski = a[i]
            s.yaz(a, i, a[en_az])
            s.yaz(a, en_az, eski)


def insertion(a, s):
    for i in range(1, len(a)):
        elde = a[i]
        j = i
        while j and s.kucuk(elde, a[j - 1]):
            s.yaz(a, j, a[j - 1])
            j -= 1
        if j != i:
            s.yaz(a, j, elde)


def dogrula(girdi, cikti):
    if len(set(k for k, v in girdi)) != len(girdi):
        raise ValueError("Kimlikler benzersiz olmalı.")
    if len(girdi) != len(cikti) or dict(girdi) != dict(cikti):
        raise ValueError("Kayıt kaybı veya değer değişimi.")
    if any(x[1] > y[1] for x, y in zip(cikti, cikti[1:])):
        raise ValueError("Sıra hatası.")


def calistir(veri, algoritma):
    a = veri.copy()
    s = Sayac(len(a))
    bas = perf_counter_ns()
    algoritma(a, s)
    sure = perf_counter_ns() - bas
    dogrula(veri, a)
    return a, s.karsilastirma, sum(s.hucre), max(s.hucre, default=0), sure


def uret(tur, n):
    rng = random.Random(20325 + n)
    d = list(range(n))
    if tur == "rastgele":
        rng.shuffle(d)
    elif tur == "ters":
        d.reverse()
    elif tur == "az bozuk":
        for j in rng.sample(range(n // 2), n // 20):
            i = 2 * j
            d[i], d[i+1] = d[i+1], d[i]
    elif tur == "tekrar":
        d = [rng.randrange(8) for _ in d]
    else:
        raise ValueError("Bilinmeyen veri türü.")
    return list(enumerate(d, 1))


def deney():
    with open("ham.csv", "w", newline="", encoding="utf-8") as h, open(
            "ozet.csv", "w", newline="", encoding="utf-8") as o:
        ham, ozet = csv.writer(h), csv.writer(o)
        alan = ["tur", "n", "yontem", "karsilastirma", "yazma", "en_yogun"]
        ham.writerow(alan + ["tekrar", "ns"])
        ozet.writerow(alan + ["medyan_ms", "min_ms", "maks_ms"])
        for tur in ("rastgele", "az bozuk", "ters", "tekrar"):
            for n in (100, 500, 1000):
                veri = uret(tur, n)
                zaman = {selection: [], insertion: []}
                for f in zaman:
                    calistir(veri, f)
                for t in range(7):
                    for f in list(zaman)[::1 if t % 2 == 0 else -1]:
                        _, k, w, m, ns = calistir(veri, f)
                        zaman[f].append(ns)
                        ham.writerow([tur, n, f.__name__, k, w, m, t+1, ns])
                for f, sureler in zaman.items():
                    _, k, w, m, _ = calistir(veri, f)
                    ozet.writerow([tur, n, f.__name__, k, w, m] +
                                  [x / 1e6 for x in (median(sureler), min(sureler), max(sureler))])
    print("Sonuçlar ham.csv ve ozet.csv dosyalarına yazıldı.")


def oku(metin):
    if not metin.strip():
        raise ValueError("En az bir ölçüm girin.")
    try:
        return list(enumerate(map(int, metin.split(",")), 1))
    except ValueError:
        raise ValueError("Virgülle ayrılmış tam sayılar girin.") from None


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Ölçümleri yazma maliyetine göre karşılaştır.")
    grup = p.add_mutually_exclusive_group()
    grup.add_argument("--deney", action="store_true", help="Ölçümleri CSV olarak üret")
    grup.add_argument("--veri", help="Virgülle ayrılmış tam sayılar")
    p.add_argument("--limit", type=int, default=100000, help="Yuva başına yazma bütçesi")
    args = p.parse_args()
    if args.limit < 1:
        p.error("Bütçe pozitif olmalı.")
    if args.deney:
        deney()
    else:
        try:
            veri = oku(args.veri if args.veri is not None else input("Ölçümler (ör. 23,21,21,24): "))
        except (ValueError, EOFError) as hata:
            p.error(str(hata))
        for f in (selection, insertion):
            a, k, w, m, _ = calistir(veri, f)
            print(f.__name__, " ".join(f"{i}:{v}" for i, v in a))
            print(f"Karşılaştırma={k}  Yazma={w}  En yoğun yuva={m}")
            print("Kayıtlar doğrulandı. Tam tur:", args.limit // m if m else "yazma yok")

