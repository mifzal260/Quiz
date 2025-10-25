# ======================================
# Permainan "Trivia & Kuiz Misteri"
# Versi Akhir + Bunyi Bip
# ======================================

# ---------- Fungsi Bunyi ----------
def bip(f=900, d=120):
    """
    Fungsi bunyi 'bip'.
    - f = frekuensi (Hz)
    - d = durasi (ms)
    Cuba guna winsound.Beep() di Windows.
    Jika gagal, fallback ke loceng terminal '\a'.
    """
    try:
        import winsound
        winsound.Beep(int(f), int(d))
    except Exception:
        print('\a', end='')

# ---------- Fungsi Asas ----------
def semak_jawapan(jawapan, betul):
    return jawapan.strip().lower() == betul.lower()

def kira_markah(betul, total):
    return round((betul / total) * 100, 2)

# ---------- Soalan ----------
def pilih_tahap():
    print("\nPilih Tahap Kesukaran:")
    print("1. Mudah")
    print("2. Sederhana")
    print("3. Sukar")
    tahap = input("Masukkan pilihan (1/2/3): ")

    if tahap == "1":
        print("\nAnda pilih tahap MUDAH.")
        return [
            {"soalan": "Berapakah 2 + 3?", "jawapan": "5"},
            {"soalan": "Warna langit pada hari cerah?", "jawapan": "biru"},
            {"soalan": "Buah berwarna kuning dan manis?", "jawapan": "pisang"},
        ]
    elif tahap == "2":
        print("\nAnda pilih tahap SEDERHANA.")
        return [
            {"soalan": "Negara asal sukan badminton?", "jawapan": "england"},
            {"soalan": "Watak utama dalam siri Naruto?", "jawapan": "naruto uzumaki"},
            {"soalan": "Ibu negara Korea Selatan?", "jawapan": "seoul"},
        ]
    elif tahap == "3":
        print("\nAnda pilih tahap SUKAR.")
        return [
            {"soalan": "Siapakah pengasas teori relativiti?", "jawapan": "albert einstein"},
            {"soalan": "Berapakah bilangan planet dalam sistem suria?", "jawapan": "8"},
            {"soalan": "Negara mana mencipta anime One Piece?", "jawapan": "jepun"},
        ]
    else:
        print("Pilihan tidak sah. Cuba lagi.")
        return pilih_tahap()

# ---------- Soalan & Jawapan ----------
def papar_soalan(senarai_soalan, pemain):
    betul = 0
    for i, s in enumerate(senarai_soalan, start=1):
        print(f"\nSoalan {i}: {s['soalan']}")
        jawapan = input("Jawapan anda: ").strip().lower()

        if jawapan in ["exit", "keluar"]:
            print("\n↩️ Anda memilih untuk keluar dari kuiz.")
            bip(400, 200)  # bip rendah keluar
            return "keluar"

        if semak_jawapan(jawapan, s['jawapan']):
            print("✅ Betul!")
            bip(1000, 150)  # bip tinggi (betul)
            betul += 1
        else:
            print(f"❌ Salah. Jawapan sebenar: {s['jawapan']}")
            bip(400, 200)   # bip rendah (salah)

    pemain["markah"] = kira_markah(betul, len(senarai_soalan))
    print(f"\nSkor {pemain['nama']}: {pemain['markah']}%")
    bip(800, 150)  # bip pendek tamat giliran
    return "teruskan"

# ---------- Prosedur Utama ----------
def main_kuiz():
    print("===================================")
    print("     PERMAINAN TRIVIA & KUIZ      ")
    print("===================================")
    bip(800, 120)  # bip mula
    print("Arahan:")
    print("🟡 Taip 'exit' atau 'keluar' bila-bila masa untuk keluar dari kuiz.\n")

    while True:
        soalan = pilih_tahap()
        bil = int(input("\nBerapa orang pemain? "))
        pemain_list = []
        for i in range(bil):
            nama = input(f"Nama pemain {i+1}: ")
            pemain_list.append({"nama": nama, "markah": 0})

        keluar = False
        for p in pemain_list:
            print(f"\nGiliran {p['nama']} bermula!")
            keputusan = papar_soalan(soalan, p)
            if keputusan == "keluar":
                keluar = True
                break

        if keluar:
            print("\nTerima kasih kerana bermain!")
            bip(500, 250)  # bunyi tamat keluar awal
            print("Program tamat. Jumpa lagi! 👋")
            bip(300, 400)
            break

        print("\n=== Keputusan Akhir ===")
        if bil == 1:
            print(f"{pemain_list[0]['nama']} mendapat {pemain_list[0]['markah']}% markah.")
        else:
            pemain_list.sort(key=lambda x: x["markah"], reverse=True)
            for idx, p in enumerate(pemain_list, start=1):
                print(f"{idx}. {p['nama']} - {p['markah']}%")
            print(f"\n🏆 Pemenang: {pemain_list[0]['nama']}! Tahniah!")

        print("\nTerima kasih kerana bermain!")
        main_lagi = input("Nak main lagi? (ya/tidak): ").lower()
        if main_lagi != "ya":
            print("Program tamat. Jumpa lagi! 👋")
            bip(300, 400)  # bunyi tamat
            break

# ---------- Jalankan Program ----------
main_kuiz()
