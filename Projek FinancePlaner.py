class Uang:
    """Class untuk mengelola uang dan alokasi budget"""

    def __init__(self, total_uang):
        self.total_uang = total_uang
        self.kebutuhan = 0
        self.tabungan = 0
        self.self_dev = 0

        self.rincian_kebutuhan = []
        self.rincian_tabungan = []
        self.rincian_self_dev = []

    def hitung_alokasi(self, persentase_kebutuhan=70, persentase_tabungan=20, persentase_self_dev=10):
        """Menghitung alokasi berdasarkan persentase"""
        self.kebutuhan = self.total_uang * persentase_kebutuhan / 100
        self.tabungan = self.total_uang * persentase_tabungan / 100
        self.self_dev = self.total_uang * persentase_self_dev / 100

    def tambah_pengeluaran_kebutuhan(self, nama, jumlah):
        self.rincian_kebutuhan.append({"nama": nama, "jumlah": jumlah})

    def tambah_tabungan(self, nama, jumlah):
        self.rincian_tabungan.append({"nama": nama, "jumlah": jumlah})

    def tambah_self_dev(self, nama, jumlah):
        self.rincian_self_dev.append({"nama": nama, "jumlah": jumlah})

    def total_pengeluaran(self, kategori):
        if kategori == "kebutuhan":
            return sum(item["jumlah"] for item in self.rincian_kebutuhan)
        elif kategori == "tabungan":
            return sum(item["jumlah"] for item in self.rincian_tabungan)
        elif kategori == "self_dev":
            return sum(item["jumlah"] for item in self.rincian_self_dev)
        return 0

    def sisa_budget(self, kategori):
        if kategori == "kebutuhan":
            return self.kebutuhan - self.total_pengeluaran("kebutuhan")
        elif kategori == "tabungan":
            return self.tabungan - self.total_pengeluaran("tabungan")
        elif kategori == "self_dev":
            return self.self_dev - self.total_pengeluaran("self_dev")
        return 0

    def tampilkan_alokasi(self):
        print("\n" + "=" * 60)
        print(f"{'ALOKASI BUDGET OTOMATIS':^60}")
        print("=" * 60)
        print(f"Total Uang Anda : Rp {self.total_uang:,.0f}")
        print("=" * 60)
        print(f"\n1. Kebutuhan Sehari-hari (70%) : Rp {self.kebutuhan:,.0f}")
        print(f"2. Tabungan & Investasi (20%)  : Rp {self.tabungan:,.0f}")
        print(f"3. Self Development (10%)      : Rp {self.self_dev:,.0f}")
        print("\n" + "=" * 60 + "\n")

    def tampilkan_laporan(self):
        print("\n" + "=" * 60)
        print(f"{'LAPORAN FINANCEPLANNER':^60}")
        print("=" * 60)
        print(f"Total Uang : Rp {self.total_uang:,.0f}")
        print("=" * 60)

        # Kebutuhan
        print(f"\n1. KEBUTUHAN SEHARI-HARI (70%) : Rp {self.kebutuhan:,.0f}")
        print("-" * 60)
        if self.rincian_kebutuhan:
            for item in self.rincian_kebutuhan:
                print(f" - {item['nama']:<30} Rp {item['jumlah']:>12,.0f}")
            print("-" * 60)
            print(f" Total Pengeluaran : Rp {self.total_pengeluaran('kebutuhan'):,.0f}")
            print(f" Sisa Budget       : Rp {self.sisa_budget('kebutuhan'):,.0f}")
        else:
            print(" Belum ada pengeluaran")

        # Tabungan
        print(f"\n2. TABUNGAN & INVESTASI (20%) : Rp {self.tabungan:,.0f}")
        print("-" * 60)
        if self.rincian_tabungan:
            for item in self.rincian_tabungan:
                print(f" - {item['nama']:<30} Rp {item['jumlah']:>12,.0f}")
            print("-" * 60)
            print(f" Total Tabungan : Rp {self.total_pengeluaran('tabungan'):,.0f}")
            print(f" Sisa Budget    : Rp {self.sisa_budget('tabungan'):,.0f}")
        else:
            print(" Belum ada tabungan")

        # Self Development
        print(f"\n3. SELF DEVELOPMENT (10%) : Rp {self.self_dev:,.0f}")
        print("-" * 60)
        if self.rincian_self_dev:
            for item in self.rincian_self_dev:
                print(f" - {item['nama']:<30} Rp {item['jumlah']:>12,.0f}")
            print("-" * 60)
            print(f" Total Pengeluaran : Rp {self.total_pengeluaran('self_dev'):,.0f}")
            print(f" Sisa Budget       : Rp {self.sisa_budget('self_dev'):,.0f}")
        else:
            print(" Belum ada pengeluaran self development")

        print("\n" + "=" * 60)
        total = (
            self.total_pengeluaran("kebutuhan")
            + self.total_pengeluaran("tabungan")
            + self.total_pengeluaran("self_dev")
        )
        print(f"TOTAL PENGELUARAN : Rp {total:,.0f}")
        print(f"SISA UANG         : Rp {self.total_uang - total:,.0f}")
        print("=" * 60 + "\n")


def input_pengeluaran(uang_obj, kategori, budget_max):
    print(f"\n--- INPUT {kategori.upper()} ---")
    print(f"Budget tersedia : Rp {budget_max:,.0f}")

    while True:
        nama = input("Nama pengeluaran (atau 'selesai'): ").strip()
        if nama.lower() == "selesai":
            break

        try:
            jumlah = int(input("Jumlah (Rp): "))
            if kategori == "kebutuhan":
                uang_obj.tambah_pengeluaran_kebutuhan(nama, jumlah)
            elif kategori == "tabungan":
                uang_obj.tambah_tabungan(nama, jumlah)
            elif kategori == "self_dev":
                uang_obj.tambah_self_dev(nama, jumlah)

            sisa = uang_obj.sisa_budget(kategori)
            print(f"✓ Berhasil! Sisa budget: Rp {sisa:,.0f}\n")

            if sisa < 0:
                print("⚠ PERINGATAN: Budget melebihi alokasi!\n")
        except ValueError:
            print("❌ Input harus berupa angka!\n")


def main():
    print("\n" + "=" * 60)
    print(f"{'SELAMAT DATANG DI FINANCEPLANNER':^60}")
    print(f"{'Program Perencanaan Keuangan Sederhana':^60}")
    print("=" * 60)

    while True:
        try:
            total_uang = int(input("\nMasukkan total uang Anda (Rp): "))
            if total_uang <= 0:
                print("❌ Uang harus lebih dari 0")
                continue
            break
        except ValueError:
            print("❌ Input tidak valid")

    uang_saya = Uang(total_uang)
    uang_saya.hitung_alokasi()
    uang_saya.tampilkan_alokasi()

    pilih = input("Apakah ingin memasukkan detail pengeluaran? (y/n): ").lower()

    if pilih == "y":
        input_pengeluaran(uang_saya, "kebutuhan", uang_saya.kebutuhan)
        input_pengeluaran(uang_saya, "tabungan", uang_saya.tabungan)
        input_pengeluaran(uang_saya, "self_dev", uang_saya.self_dev)
        uang_saya.tampilkan_laporan()
    else:
        print("\n✓ Alokasi selesai. Gunakan sebagai panduan keuangan Anda.\n")


if __name__ == "__main__":
    main()
