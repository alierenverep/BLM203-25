import tkinter as tk
from tkinter import ttk
from sirala import oku, calistir, selection, insertion, uret


def hesapla():
    sonuc.delete(*sonuc.get_children())
    detay.set("")
    try:
        d = oku(girdi.get())
        if len(d) > 2000:
            raise ValueError("Pencerede en fazla 2000 kayıt kullanın.")
        if not butce.get().isdecimal() or int(butce.get()) < 1:
            raise ValueError("Yuva bütçesi pozitif bir tam sayı olmalı.")
        limit = int(butce.get())
    except ValueError as hata:
        durum.set(str(hata))
        return
    metin = []
    for f, ad in [(selection, "Selection Sort"), (insertion, "Insertion Sort")]:
        a, k, w, m, ns = calistir(d, f)
        sonuc.insert("", "end", values=(ad, k, w, m, f"{ns/1e6:.4f}", limit//m if m else "Yazma yok"))
        metin.append(ad + "     " + "    ".join(f"{i}:{v}" for i,v in a[:8]) + (" …" if len(a)>8 else ""))
    detay.set("\n".join(metin))
    durum.set(f"{len(d)} kayıt sıralandı. Her iki yöntemde tüm kimlik ve ölçüm çiftleri korundu.")


def ornek(tur):
    girdi.set(",".join(str(v) for _, v in uret(tur, 100)))
    hesapla()


root = tk.Tk()
root.title("BLM203-25 • Bellekte sıralama")
root.minsize(830, 510)
root.configure(bg="#edf3f7")
alan = tk.Frame(root, bg="#edf3f7", padx=26, pady=20)
alan.pack(fill="both", expand=True)


def etiket(metin, boy=11, renk="#183451", **kw):
    w = tk.Label(alan, text=metin, font=("Segoe UI", boy), bg="#edf3f7",
                 fg=renk, justify="left", anchor="w", **kw)
    w.pack(fill="x", pady=4)
    return w


etiket("Ölçüm kayıtlarının yazma maliyeti", 20)
etiket("Ölçümleri virgülle ayırın. Sağdaki kutuya yuva başına yazma bütçesini girin.")
girdi, butce, durum, detay = [tk.StringVar(value=v) for v in ("23,23,21,24", "100000", "", "")]
satir = tk.Frame(alan, bg="#edf3f7")
satir.pack(fill="x", pady=8)
ttk.Entry(satir, textvariable=girdi, font=("Segoe UI", 12)).pack(side="left", fill="x", expand=True)
ttk.Entry(satir, textvariable=butce, width=11, font=("Segoe UI", 12)).pack(side="left", padx=10)
tk.Button(satir, text="Karşılaştır", command=hesapla, bg="#006b67", fg="white",
          font=("Segoe UI", 11, "bold"), padx=12, relief="flat").pack(side="left")
bar = tk.Frame(alan, bg="#edf3f7")
bar.pack(fill="x", pady=6)
tk.Label(bar, text="100 kayıtla dene   ", bg="#edf3f7").pack(side="left")
for tur in ("rastgele", "az bozuk", "ters", "tekrar"):
    ttk.Button(bar, text=tur.capitalize(), command=lambda x=tur: ornek(x)).pack(side="left", padx=3)
ttk.Style().configure("Treeview", rowheight=32, font=("Segoe UI", 10))
baslik = ["Yöntem", "Karşılaştırma", "Yazma", "En yoğun yuva", "Süre (ms)", "Tam tur"]
sonuc = ttk.Treeview(alan, columns=baslik, show="headings", height=2)
for ad, w in zip(baslik, [145,125,100,130,105,115]):
    sonuc.heading(ad, text=ad)
    sonuc.column(ad, width=w, anchor="center")
sonuc.pack(fill="x", pady=12)
etiket("", 11, "#006b67", textvariable=durum)
etiket("Sıralı çıktı  •  Kimlik:ölçüm biçiminde ilk 8 kayıt", 10)
etiket("", 10, textvariable=detay)
etiket("Tam tur, aynı yazma düzeniyle bütçenin izin verdiği sıralama sayısıdır. Süre tek çalıştırmaya aittir.", 9)
root.bind("<Return>", lambda event: hesapla())
hesapla()
root.mainloop()
