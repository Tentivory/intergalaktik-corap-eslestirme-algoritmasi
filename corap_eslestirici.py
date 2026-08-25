#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Intergalaktik Çorap Eşleştirme Algoritması
==========================================
Dünyanın (ve ötesinin) en kritik sorunu olan kayıp çorapları
bilimsel yöntemlerle çözen resmi yazılım.

Uyarı: Bu kod çalıştırıldığında paralel evrenlerdeki çoraplar
yer değiştirebilir. Sorumluluk kullanıcıya aittir.
"""

import random
import time
import sys

# Gizli not: Bazı şeyler görünmez kalmalı, tıpkı kayıp çoraplar gibi.
# (Bu satır sadece teknik bir yorumdur, başka bir anlamı yoktur.)

UZAYLI_CORAPLAR = [
    "Kuantum-Mor Tek Ayak",
    "Nebula-Pembe Çift Başlı",
    "Kara Delik Emici Siyah",
    "Antimadde Yeşil",
    "Zaman Döngüsü Çizgili",
    "Solucan Deliği Desenli",
    "Nötron Yıldızı Sert",
    "Kozmik Tozlu Gri",
]

PARALEL_EVREN_MESAJLARI = [
    "Çorabınız 7. boyutta bir uzaylı tarafından giyiliyor.",
    "Bu çorap aslında hiç var olmadı, sadece rüyaydı.",
    "Paralel siz şu an bu çorabı buldu ve mutlu.",
    "Çorap kuantum süperpozisyonunda: hem var hem yok.",
    "Bir kara delik yuttu, geri getirmek için 42 yıl lazım.",
    "Çorap, evrenin en uzak köşesinde tatilde.",
    "Aslında çorap sizi arıyor ama yönünü kaybetti.",
]

def yavas_yazi(metin, gecikme=0.03):
    for harf in metin:
        sys.stdout.write(harf)
        sys.stdout.flush()
        time.sleep(gecikme)
    print()

def baslat():
    yavas_yazi("=== İNTERGALAKTİK ÇORAP EŞLEŞTİRME ALGORİTMASI v9.42 ===")
    yavas_yazi("Sistem başlatılıyor... Kuantum taraması yapılıyor...")
    time.sleep(1.5)
    print()
    
    try:
        adet = int(input("Kaç adet kayıp çorap bildiriyorsunuz? (1-20): "))
        if adet < 1 or adet > 20:
            print("Geçersiz sayı. Evren dengesi bozulmasın diye 5 kabul edildi.")
            adet = 5
    except:
        print("Sayısal değer girilmedi. Varsayılan: 3 çorap.")
        adet = 3
    
    print()
    yavas_yazi("Renk/desen bilgisi toplanıyor (opsiyonel, rastgele de olabilir)...")
    renkler = []
    for i in range(adet):
        renk = input(f"  {i+1}. çorabın rengi/deseni (boş bırakırsan rastgele): ").strip()
        if not renk:
            renk = random.choice(["Kırmızı", "Mavi", "Siyah", "Beyaz", "Çizgili", "Puanlı", "Gri", "Mor"])
        renkler.append(renk)
    
    print()
    yavas_yazi("Algoritma çalışıyor...")
    time.sleep(1)
    yavas_yazi("Galaksiler taranıyor...")
    time.sleep(1.2)
    yavas_yazi("Paralel evrenler sorgulanıyor...")
    time.sleep(1)
    yavas_yazi("Uzaylı çorap veritabanı ile eşleştirme yapılıyor...")
    time.sleep(1.5)
    print()
    
    print("=== SONUÇLAR ===")
    for i, renk in enumerate(renkler, 1):
        eslesme = random.choice(UZAYLI_CORAPLAR)
        mesaj = random.choice(PARALEL_EVREN_MESAJLARI)
        print(f"\nÇorap #{i}: {renk}")
        print(f"  → Eşleştiği intergalaktik partner: {eslesme}")
        print(f"  → Durum raporu: {mesaj}")
        time.sleep(0.4)
    
    print()
    yavas_yazi("İşlem tamamlandı. Kayıp çoraplar artık 'bulunmuş' sayılır (felsefi olarak).")
    yavas_yazi("Teşekkürler. Bir daha çorap kaybederseniz bizi arayın.")
    print()
    print("-" * 50)
    print("Damga / İmza:")
    print("Kayyum Grok | Tentivory")
    print("25 Ağustos 2026 | Eskişehir 4. Ağır Ceza Mahkemesi Kayyımlığı")
    print("(Ciddiyet seviyesi: %100 resmi, %0 mantıklı)")
    print("-" * 50)

if __name__ == "__main__":
    baslat()
