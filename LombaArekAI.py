import random
from datetime import datetime, timedelta

# =============================
# GLOBAL USER
# =============================
user_name = ""  # diset lewat menu Nama Pengguna (universal)

# =============================
# DATA KELOLA USAHAKUq
# =============================
usaha_data = {
    "nama_toko": "",
    "saldo": 0,
    "stok": {},  # nama: {"jumlah": , "harga_restock": , "harga_pasar": }
    "pengeluaran": [],
    "penjualan": []  # setiap entry: (nama, jumlah, total, datetime)
}

# =============================
# DATA UMKM SIMULATOR / GAME
# =============================
sim_data = {
    "nama_toko": "",
    "saldo": 1000000,
    "stok": {},      # nama: {"jumlah": , "harga_restock": , "harga_pasar": }
    "pengeluaran": [],
    "penjualan": [],
    "level": 1,
    "xp": 0
}

# =============================
# ITEM TEMPLATES (Makanan & Minuman)
# =============================
food_items = [
    ("Mie Goreng", 4000), ("Nasi Goreng", 12000), ("Roti Tawar", 3500),
    ("Burger", 15000), ("Pizza Mini", 20000), ("Ayam Goreng", 18000),
    ("Sate Ayam", 17000), ("Bakso", 10000), ("Mie Ayam", 12000),
    ("Pecel Lele", 15000), ("Nasi Uduk", 10000), ("Lontong Sayur", 8000),
    ("Soto Ayam", 12000), ("Pempek", 10000), ("Ketoprak", 9000)
]

drink_items = [
    ("Kopi", 2000), ("Teh Manis", 1500), ("Air Mineral", 2500),
    ("Jus Jeruk", 8000), ("Susu", 5000), ("Es Teh", 3000),
    ("Es Kopi", 7000), ("Soda", 6000), ("Smoothie", 12000),
    ("Lemon Tea", 10000)
]

food_drink_items = food_items + drink_items
sim_data_template = []  # template 100+ untuk restock

# =============================
# INIT TEMPLATE 100+ (RESTOCK)
# =============================
def sim_init_template():
    global sim_data_template
    sim_data_template.clear()
    for i in range(100):
        nama, harga_pasar = random.choice(food_drink_items)
        harga_restock = max(1000, harga_pasar - random.randint(0,2000))
        sim_data_template.append({"nama": nama, "harga_restock": harga_restock, "harga_pasar": harga_pasar})

# =============================
# UTILITY: format Rupiah
# =============================
def rp(n):
    try:
        return f"Rp {n:,}"
    except:
        return str(n)

# =============================
# MENU: NAMA PENGGUNA (UNIVERSAL)
# =============================
def set_user_name():
    global user_name
    nama = input("Masukkan nama pengguna (owner): ").strip()
    if nama:
        user_name = nama
        print(f"Nama pengguna tersimpan: {user_name}\n")
    else:
        print("Nama tidak boleh kosong.\n")

# =============================
# MENU: PANDUAN / BANTUAN
# =============================
def panduan():
    print("\n================ PANDUAN APLIKASI =================")
    print(f"Halo {user_name or '(Pengguna belum diset)'} — selamat datang!\n")
    print("Aplikasi ini memiliki dua mode utama:\n")
    print("1) Kelola Usahaku")
    print("   - Untuk pemilik UMKM nyata yang ingin mencatat dan mengelola usaha.")
    print("   - Fungsi: masukkan saldo awal, catat restock persediaan, catat penjualan, cek gudang, lihat pengeluaran,")
    print("     laporan laba (harian/mingguan/bulanan/tahunan), serta melihat riwayat penjualan (dengan tanggal & jam).")
    print("   - Cocok untuk: pencatatan sederhana usaha, laporan kas, dan manajemen stok sehari-hari.\n")
    print("2) UMKM Simulator (Game)")
    print("   - Simulasi praktis buat yang belajar memulai usaha tanpa risiko.")
    print("   - Fitur: restock dari template 100+ pilihan makanan/minuman, gudang toko untuk memeriksa stok,")
    print("     pelanggan datang otomatis (permintaan dipengaruhi level toko), prediksi harga pasar, cek laba,")
    print("     pengeluaran, serta sistem level & XP untuk meningkatkan kemampuan toko.")
    print("   - Cocok untuk: latihan strategi harga, memahami penawaran & permintaan, dan belajar manajemen kecil-kecilan.\n")
    print("Alur singkat UMKM Simulator:")
    print("  - Atur nama toko → Restock → Cek gudang → Pembeli datang → Terima/Tolak penawaran.")
    print("  - Barang yang habis akan otomatis dihapus dari gudang.\n")
    print("Tip singkat: catat harga modal saat restock supaya laporan laba lebih akurat. Gunakan fitur panduan ini kapan saja.")
    print("==================================================\n")

# =============================
# FUNGSI KELOLA USAHAKU (TIDAK DIUBAH; DITAMBAH: DATA PENJUALAN)
# =============================
def set_nama_toko_usaha():
    nama = input("Masukkan nama tokomu (Kelola Usahaku): ").strip()
    if nama:
        usaha_data["nama_toko"] = nama
        print(f"Nama toko berhasil disimpan: {usaha_data['nama_toko']}\n")
    else:
        print("Nama tidak boleh kosong!\n")

def usaha_set_saldo():
    saldo = input("Masukkan saldo awal usaha: ")
    if saldo.isdigit():
        usaha_data["saldo"] = int(saldo)
        print(f"Saldo usaha tersimpan: {rp(usaha_data['saldo'])}\n")
    else:
        print("Input tidak valid!\n")

def usaha_gudang_usahaku():
    print("\n=== GUDANG USAHAKU ===")
    if not usaha_data["stok"]:
        print("Tidak ada barang.")
    else:
        for nama, info in usaha_data["stok"].items():
            print(f"- {nama}: Jumlah {info['jumlah']}, Harga Restock {rp(info['harga_restock'])}, Harga Pasar {rp(info['harga_pasar'])}")
    print()

def usaha_tambah_persediaan():
    print("\n=== TAMBAH PERSEDIAAN ===")
    print(f"Saldo saat ini: {rp(usaha_data['saldo'])}")
    nama = input("Nama barang: ").strip().title()
    jumlah_input = input("Jumlah barang: ")
    harga_input = input("Harga per barang (modal/restock): ")
    harga_pasar_input = input("Harga pasar per barang: ")
    if not (jumlah_input.isdigit() and harga_input.isdigit() and harga_pasar_input.isdigit()):
        print("Input harus angka!\n")
        return
    jumlah = int(jumlah_input)
    harga_restock = int(harga_input)
    harga_pasar = int(harga_pasar_input)
    total = jumlah * harga_restock
    if total > usaha_data["saldo"]:
        print("Saldo tidak cukup!\n")
        return
    usaha_data["saldo"] -= total
    if nama in usaha_data["stok"]:
        usaha_data["stok"][nama]["jumlah"] += jumlah
        usaha_data["stok"][nama]["harga_restock"] = harga_restock
        usaha_data["stok"][nama]["harga_pasar"] = harga_pasar
    else:
        usaha_data["stok"][nama] = {"jumlah": jumlah, "harga_restock": harga_restock, "harga_pasar": harga_pasar}
    usaha_data["pengeluaran"].append((f"Restock {nama}", total))
    print(f"{jumlah} {nama} berhasil ditambahkan ke gudang. Sisa saldo: {rp(usaha_data['saldo'])}\n")

def usaha_catat_penjualan():
    if not usaha_data["stok"]:
        print("Tidak ada barang di gudang!")
        return
    nama = input("Nama barang yang terjual: ").strip().title()
    if nama not in usaha_data["stok"] or usaha_data["stok"][nama]["jumlah"] <= 0:
        print("Barang tidak tersedia!\n")
        return
    jumlah_input = input("Jumlah terjual: ")
    if not jumlah_input.isdigit():
        print("Input harus angka!\n")
        return
    jumlah = int(jumlah_input)
    if jumlah > usaha_data["stok"][nama]["jumlah"]:
        print("Jumlah melebihi stok!\n")
        return
    harga_jual_input = input("Harga jual per barang: ")
    if not harga_jual_input.isdigit():
        print("Input harus angka!\n")
        return
    harga_jual = int(harga_jual_input)
    total = jumlah * harga_jual
    usaha_data["stok"][nama]["jumlah"] -= jumlah
    if usaha_data["stok"][nama]["jumlah"] == 0:
        del usaha_data["stok"][nama]   # hapus barang kalau habis
    usaha_data["penjualan"].append((nama, jumlah, total, datetime.now()))
    usaha_data["saldo"] += total
    print(f"Penjualan {jumlah} {nama} tercatat. Total diterima: {rp(total)}\n")

def usaha_laba():
    now = datetime.now()
    periods = {
        "Harian": now - timedelta(days=1),
        "Mingguan": now - timedelta(days=7),
        "Bulanan": now - timedelta(days=30),
        "Tahunan": now - timedelta(days=365)
    }
    print("\n=== LAPORAN LABA USAHA ===")
    for period_name, since in periods.items():
        total_penjualan = sum(s[2] for s in usaha_data["penjualan"] if s[3] >= since)
        total_pengeluaran = sum(p[1] for p in usaha_data["pengeluaran"])
        laba_bersih = total_penjualan - total_pengeluaran
        print(f"{period_name} -> Laba Kotor: {rp(total_penjualan)}, Laba Bersih: {rp(laba_bersih)}")
    print()

def usaha_dompet():
    print(f"\nSaldo saat ini: {rp(usaha_data['saldo'])}\n")

def usaha_pengeluaran():
    print("\nPengeluaran usaha:")
    if not usaha_data["pengeluaran"]:
        print("Belum ada pengeluaran tercatat.")
    for desc, biaya in usaha_data["pengeluaran"]:
        print(f"- {desc}: {rp(biaya)}")
    print()

def usaha_simulasi_harga():
    print("\nSimulasi harga pasar:")
    if not usaha_data["stok"]:
        print("Belum ada stok untuk disimulasikan.")
    for nama, info in usaha_data["stok"].items():
        saran = random.randint(max(1000, info["harga_restock"]-500), info["harga_pasar"]+2000)
        print(f"{nama}: harga saran jual {rp(saran)}")
    print()

def usaha_restart():
    usaha_data["saldo"] = 0
    usaha_data["stok"].clear()
    usaha_data["penjualan"].clear()
    usaha_data["pengeluaran"].clear()
    usaha_data["nama_toko"] = ""
    print("Data usaha berhasil direset!\n")

# ======= NEW: DATA PENJUALAN (RIWAYAT) =======
def usaha_data_penjualan():
    print("\n=== RIWAYAT PENJUALAN USAHA ===")
    if not usaha_data["penjualan"]:
        print("Belum ada penjualan tercatat.")
    else:
        for idx, (nama, qty, total, t) in enumerate(usaha_data["penjualan"], start=1):
            print(f"{idx}. {t.strftime('%Y-%m-%d %H:%M:%S')} | {nama} x{qty} | Masuk: {rp(total)}")
    print()

# =============================
# FUNGSI UMKM SIMULATOR / GAME
# =============================
def set_nama_toko_umkm():
    nama = input("Masukkan nama tokomu (UMKM Simulator): ").strip()
    if nama:
        sim_data["nama_toko"] = nama
        print(f"Nama toko berhasil disimpan: {sim_data['nama_toko']}\n")
    else:
        print("Nama tidak boleh kosong!\n")

# Restock: jangan simpan jika jumlah = 0; jika ada item dan jumlah dikurangi sampai 0, hapus
def sim_restock():
    print("\n=== RESTOCK MAKANAN & MINUMAN ===")
    print(f"Saldo saat ini: {rp(sim_data['saldo'])}")
    if not sim_data_template:
        sim_init_template()
    while True:
        pilihan = random.sample(sim_data_template, 10)
        for idx, item in enumerate(pilihan, start=1):
            print(f"{idx}. {item['nama']} - Harga Pasar: {rp(item['harga_pasar'])}, Harga Restock default: {rp(item['harga_restock'])}")
        print("0. Masukkan manual / selesai")
        pilih_input = input("Pilih nomor barang untuk direstock (atau 0 untuk manual/selesai): ")
        if not pilih_input.isdigit():
            print("Input harus angka.")
            continue
        pilih = int(pilih_input)
        if pilih == 0:
            # manual input -> tanya apakah mau lanjut atau selesai
            manual = input("Masukkan 'm' untuk tambah manual, atau 's' untuk selesai: ").strip().lower()
            if manual == 's':
                break
            if manual != 'm':
                print("Pilihan tidak valid.")
                continue
            nama = input("Nama barang (manual): ").strip().title()
            harga_restock_input = input("Harga modal/restock: ")
            harga_pasar_input = input("Harga pasar: ")
            jumlah_input = input("Jumlah (masukkan 0 untuk batal/hapus): ")
            if not (harga_restock_input.isdigit() and harga_pasar_input.isdigit() and jumlah_input.isdigit()):
                print("Input harus angka.\n")
                continue
            harga_restock = int(harga_restock_input)
            harga_pasar = int(harga_pasar_input)
            jumlah = int(jumlah_input)
        else:
            if 1 <= pilih <= len(pilihan):
                item = pilihan[pilih-1]
                nama = item["nama"]
                jumlah_input = input("Jumlah yang direstock (masukkan 0 untuk batal/hapus): ")
                if not jumlah_input.isdigit():
                    print("Jumlah harus angka.")
                    continue
                jumlah = int(jumlah_input)
                harga_restock = item["harga_restock"]
                harga_pasar = item["harga_pasar"]
            else:
                print("Pilihan tidak valid.")
                continue

        # Jika user memasukkan 0: jangan simpan; jika item ada di gudang, hapus
        if jumlah == 0:
            if nama in sim_data["stok"]:
                del sim_data["stok"][nama]
                print(f"{nama} dihapus dari gudang (jumlah 0).")
            else:
                print(f"{nama} tidak disimpan (jumlah 0).")
            continue

        total = jumlah * harga_restock
        if total > sim_data["saldo"]:
            print("Saldo tidak cukup!\n")
            continue

        sim_data["saldo"] -= total
        if nama in sim_data["stok"]:
            sim_data["stok"][nama]["jumlah"] += jumlah
            sim_data["stok"][nama]["harga_restock"] = harga_restock
            sim_data["stok"][nama]["harga_pasar"] = harga_pasar
        else:
            sim_data["stok"][nama] = {"jumlah": jumlah, "harga_restock": harga_restock, "harga_pasar": harga_pasar}
        sim_data["pengeluaran"].append((f"Restock {nama}", total))
        print(f"{jumlah} {nama} berhasil direstock. Sisa saldo: {rp(sim_data['saldo'])}\n")

    # pastikan tidak ada item dengan jumlah 0 (bersih-bersih)
    sim_data["stok"] = {k: v for k, v in sim_data["stok"].items() if v["jumlah"] > 0}

def sim_gudang_toko():
    print(f"\n=== GUDANG TOKO {sim_data['nama_toko'] or '(belum diset)'} ===")
    if not sim_data["stok"]:
        print("Tidak ada barang di gudang.")
    else:
        # tampilkan hanya item jumlah > 0 (item yg 0 sudah dihapus saat transaksi atau restock)
        for idx, (nama, info) in enumerate(list(sim_data["stok"].items()), start=1):
            print(f"{idx}. {nama} - Jumlah: {info['jumlah']}, Harga Restock: {rp(info['harga_restock'])}, Harga Pasar: {rp(info['harga_pasar'])}")
    print()

# Helper: buat daftar permintaan pelanggan otomatis sesuai level
def generate_customer_orders():
    lvl = sim_data.get("level", 1)
    min_cust = 1 + (lvl - 1)
    max_cust = 1 + lvl*2
    num_customers = random.randint(min_cust, max_cust)
    orders = []
    available_items = list(sim_data["stok"].keys())
    if not available_items:
        return orders
    for _ in range(num_customers):
        min_items = 1
        max_items = min(4, 1 + lvl//2)
        item_count = random.randint(min_items, max_items)
        customer_order = []
        chosen = random.sample(available_items, min(item_count, len(available_items)))
        for nama in chosen:
            base_price = sim_data["stok"][nama]["harga_pasar"]
            qty = random.randint(1, 1 + lvl)
            lower = 0.85 - (lvl-1)*0.02
            lower = max(0.6, lower)
            upper = 1.10 + (lvl-1)*0.03
            offered_price = int(base_price * random.uniform(lower, upper))
            customer_order.append((nama, qty, offered_price))
        orders.append(customer_order)
    return orders

def sim_pembeli_datang():
    if not sim_data["stok"]:
        print("Inventory kosong, silakan restock dulu!")
        return
    orders = generate_customer_orders()
    if not orders:
        print("Tidak ada pelanggan karena stok kosong.")
        return

    print(f"\n=== Pelanggan datang ke TOKO {sim_data['nama_toko'] or '(belum diset)'} (Level {sim_data['level']}) ===")
    customer_no = 0
    for customer_order in orders:
        customer_no += 1
        print(f"\n-- Pelanggan #{customer_no} memesan: --")
        for nama, qty, offered_price in customer_order:
            print(f"{nama} x {qty}  | Tawaran: {rp(offered_price)} per item")
            # cek stok (item mungkin sudah dihapus jika habis)
            if nama not in sim_data["stok"] or sim_data["stok"][nama]["jumlah"] < qty:
                print(f"> Stok {nama} tidak cukup atau tidak tersedia -> pelanggan batal untuk item ini.")
                # jika item exists but jumlah <=0, ensure it's removed (safety)
                if nama in sim_data["stok"] and sim_data["stok"][nama]["jumlah"] <= 0:
                    del sim_data["stok"][nama]
                continue
            decision = input("Terima penawaran untuk item ini? (y/n): ").strip().lower()
            if decision == "y":
                total = offered_price * qty
                sim_data["stok"][nama]["jumlah"] -= qty
                # jika jumlah turun menjadi 0 atau kurang, hapus supaya tidak tampil 0
                if sim_data["stok"][nama]["jumlah"] <= 0:
                    del sim_data["stok"][nama]
                sim_data["saldo"] += total
                sim_data["penjualan"].append((nama, qty, total, datetime.now()))
                sim_data["xp"] += max(1, qty)
                print(f"> Terjual {qty} {nama}, diterima {rp(total)}")
            else:
                print("> Menolak tawaran untuk item ini.")
    # cek naik level otomatis berdasarkan XP
    xp_needed = 10 * sim_data["level"]
    if sim_data["xp"] >= xp_needed:
        sim_data["xp"] -= xp_needed
        sim_data["level"] += 1
        print(f"\n🎉 TOKO naik ke level {sim_data['level']}! (XP dikurangi {xp_needed})")
    print("\nSesi pelanggan selesai.\n")

def sim_lihat_saldo():
    print(f"\nSaldo saat ini: {rp(sim_data['saldo'])}\n")

def sim_laba():
    now = datetime.now()
    periods = {
        "Harian": now - timedelta(days=1),
        "Mingguan": now - timedelta(days=7),
        "Bulanan": now - timedelta(days=30),
        "Tahunan": now - timedelta(days=365)
    }
    print("\n=== LAPORAN LABA UMKM SIMULATOR ===")
    for period_name, since in periods.items():
        total_penjualan = sum(s[2] for s in sim_data["penjualan"] if s[3] >= since)
        total_pengeluaran = sum(p[1] for p in sim_data["pengeluaran"])
        laba_bersih = total_penjualan - total_pengeluaran
        print(f"{period_name} -> Laba Kotor: {rp(total_penjualan)}, Laba Bersih: {rp(laba_bersih)}")
    print()

def sim_pengeluaran():
    print("\nPengeluaran usaha:")
    if not sim_data["pengeluaran"]:
        print("Belum ada pengeluaran tercatat.")
    for desc, biaya in sim_data["pengeluaran"]:
        print(f"- {desc}: {rp(biaya)}")
    print()

def sim_simulasi_harga():
    print("\nSimulasi harga pasar:")
    if not sim_data["stok"]:
        print("Belum ada stok untuk disimulasikan.")
    for nama, info in sim_data["stok"].items():
        saran = random.randint(max(1000, info["harga_restock"]-500), info["harga_pasar"]+2000)
        print(f"{nama}: harga saran jual {rp(saran)}")
    print()

def sim_level_info():
    print(f"\n=== INFO LEVEL TOKO ===")
    print(f"Nama toko: {sim_data['nama_toko'] or '(belum diset)'}")
    print(f"Level: {sim_data['level']}, XP: {sim_data['xp']}")
    upgrade_cost = 10000 * sim_data["level"]
    print(f"Biaya upgrade langsung ke level {sim_data['level']+1}: {rp(upgrade_cost)}")
    ans = input("Mau bayar untuk upgrade langsung? (y/n): ").strip().lower()
    if ans == "y":
        if sim_data["saldo"] >= upgrade_cost:
            sim_data["saldo"] -= upgrade_cost
            sim_data["level"] += 1
            print(f"Upgrade berhasil! Sekarang level {sim_data['level']}. Sisa saldo {rp(sim_data['saldo'])}")
        else:
            print("Saldo tidak cukup untuk upgrade.")
    print()

def sim_restart():
    sim_data["saldo"] = 1000000
    sim_data["stok"].clear()
    sim_data["penjualan"].clear()
    sim_data["pengeluaran"].clear()
    sim_data["nama_toko"] = ""
    sim_data["level"] = 1
    sim_data["xp"] = 0
    sim_init_template()
    print("Data UMKM Simulator berhasil direset!\n")

# ======= NEW: TAMPILAN RIWAYAT PENJUALAN SIMULATOR =======
def sim_data_penjualan():
    print("\n=== RIWAYAT PENJUALAN UMKM SIMULATOR ===")
    if not sim_data["penjualan"]:
        print("Belum ada penjualan tercatat.")
    else:
        for idx, (nama, qty, total, t) in enumerate(sim_data["penjualan"], start=1):
            print(f"{idx}. {t.strftime('%Y-%m-%d %H:%M:%S')} | {nama} x{qty} | Masuk: {rp(total)}")
    print()

# =============================
# MENU UMKM SIMULATOR / GAME (lengkap)
# =============================
def menu_umkm_simulator():
    sim_init_template()
    while True:
        print(f"""
============================
       🏪 UMKM SIMULATOR 🏪      
============================
User: {user_name or '(Pengguna belum diset)'} | Toko: {sim_data['nama_toko'] or '(belum diset)'} | Level: {sim_data['level']}
1. Set Nama Toko
2. Restock Makanan & Minuman
3. Gudang Toko
4. Pembeli Datang
5. Lihat Saldo
6. Lihat Laba (Harian, Mingguan, Bulanan, Tahunan)
7. Pengeluaran
8. Simulasi Harga Pasar
9. Level & Upgrade
10. Riwayat Penjualan (Data Penjualan)
11. Reset UMKM Simulator
0. Kembali
""")
        pilih = input("Pilih menu: ")
        if pilih=="1": set_nama_toko_umkm()
        elif pilih=="2": sim_restock()
        elif pilih=="3": sim_gudang_toko()
        elif pilih=="4": sim_pembeli_datang()
        elif pilih=="5": sim_lihat_saldo()
        elif pilih=="6": sim_laba()
        elif pilih=="7": sim_pengeluaran()
        elif pilih=="8": sim_simulasi_harga()
        elif pilih=="9": sim_level_info()
        elif pilih=="10": sim_data_penjualan()
        elif pilih=="11": sim_restart()
        elif pilih=="0": break
        else: print("Pilihan tidak valid!\n")

# =============================
# MENU KELOLA USAHAKU (lengkap; tambah: Riwayat Penjualan)
# =============================
def menu_usaha():
    while True:
        print(f"""
============================
      💼 KELOLA USAHAKU 💼    
============================
User: {user_name or '(Pengguna belum diset)'} | Toko: {usaha_data['nama_toko'] or '(belum diset)'}
1. Set Nama Toko
2. Masukkan saldo awal
3. Gudang Usahaku
4. Tambah Persediaan
5. Catat Penjualan
6. Laporan Laba (Harian, Mingguan, Bulanan, Tahunan)
7. Lihat Saldo
8. Pengeluaran
9. Simulasi Harga Pasar
10. Riwayat Penjualan (Data Penjualan)
11. Reset Data Usaha
0. Kembali
""")
        pilih = input("Pilih menu: ")
        if pilih=="1": set_nama_toko_usaha()
        elif pilih=="2": usaha_set_saldo()
        elif pilih=="3": usaha_gudang_usahaku()
        elif pilih=="4": usaha_tambah_persediaan()
        elif pilih=="5": usaha_catat_penjualan()
        elif pilih=="6": usaha_laba()
        elif pilih=="7": usaha_dompet()
        elif pilih=="8": usaha_pengeluaran()
        elif pilih=="9": usaha_simulasi_harga()
        elif pilih=="10": usaha_data_penjualan()
        elif pilih=="11": usaha_restart()
        elif pilih=="0": break
        else: print("Pilihan tidak valid!\n")

# =============================
# MENU UTAMA (FINAL)
# =============================
def main():
    sim_init_template()
    while True:
        print(f"""
=========================================
     📊 APLIKASI KELOLA USAHA & UMKM SIMULATOR 📦      
=========================================
User: {user_name or '(Pengguna belum diset)'}
1. Kelola Usahaku
2. UMKM Simulator
3. Panduan / Bantuan
4. Nama Pengguna
0. Keluar
""")
        pilih = input("Pilih menu: ")
        if pilih=="1": menu_usaha()
        elif pilih=="2": menu_umkm_simulator()
        elif pilih=="3": panduan()
        elif pilih=="4": set_user_name()
        elif pilih=="0":
            print("Terima kasih telah menggunakan aplikasi! Sampai jumpa.")
            break
        else:
            print("Pilihan tidak valid!\n")

# Jalankan main
if __name__ == "__main__":
    main()
    