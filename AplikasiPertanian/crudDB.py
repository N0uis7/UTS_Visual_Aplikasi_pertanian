import mysql.connector

class CrudDB:
    def __init__(self):
        try:
            self.conn = mysql.connector.connect(
                host="localhost",
                user="root",          # ganti kalau user MySQL kamu beda
                password="",          # isi kalau MySQL kamu pakai password
                database="dbpertanian"
            )
            self.cursor = self.conn.cursor(dictionary=True)
            print(" Koneksi ke database berhasil!")
        except mysql.connector.Error as e:
            print(" Gagal konek ke database:", e)

    # ==========================================================
    # CRUD UNTUK PENGGUNA
    # ==========================================================
    def simpan_pengguna(self, id_pengguna, nama, email, no_hp, peran, kata_sandi):
        try:
            sql = """INSERT INTO pengguna
                     (id_pengguna, nama_pengguna, email, no_hp, peran, kata_sandi)
                     VALUES (%s, %s, %s, %s, %s, %s)"""
            val = (id_pengguna, nama, email, no_hp, peran, kata_sandi)
            self.cursor.execute(sql, val)
            self.conn.commit()
            print(" Data pengguna berhasil disimpan!")
        except mysql.connector.Error as e:
            print(" Gagal menyimpan data pengguna:", e)

    def ambil_semua(self, tabel):
        try:
            self.cursor.execute(f"SELECT * FROM {tabel}")
            return self.cursor.fetchall()
        except mysql.connector.Error as e:
            print(" Gagal mengambil data:", e)
            return []

    def hapus_pengguna(self, id_pengguna):
        try:
            sql = "DELETE FROM pengguna WHERE id_pengguna = %s"
            self.cursor.execute(sql, (id_pengguna,))
            self.conn.commit()
            print(" Data pengguna berhasil dihapus!")
        except mysql.connector.Error as e:
            print(" Gagal menghapus data pengguna:", e)

    def edit_pengguna(self, id_pengguna, nama, email, no_hp, peran, kata_sandi):
        try:
            sql = """UPDATE pengguna
                     SET nama_pengguna=%s, email=%s, no_hp=%s, peran=%s, kata_sandi=%s
                     WHERE id_pengguna=%s"""
            val = (nama, email, no_hp, peran, kata_sandi, id_pengguna)
            self.cursor.execute(sql, val)
            self.conn.commit()
            print(" Data pengguna berhasil diperbarui!")
        except mysql.connector.Error as e:
            print(" Gagal memperbarui data pengguna:", e)

    # ==========================================================
    # CRUD UNTUK TABEL LAHAN
    # ==========================================================
    def simpan_lahan(self, id_pengguna, nama_pemilik, luas_lahan, alamat):
        try:
            sql = """INSERT INTO lahan (id_pengguna, nama_pemilik, luas_lahan, alamat)
                     VALUES (%s, %s, %s, %s)"""
            val = (id_pengguna, nama_pemilik, luas_lahan, alamat)
            self.cursor.execute(sql, val)
            self.conn.commit()
            print(" Data lahan berhasil disimpan!")
        except mysql.connector.Error as e:
            print(" Gagal menyimpan data lahan:", e)

    def ambil_semua_lahan(self):
        try:
            sql = "SELECT * FROM lahan ORDER BY id_lahan DESC"
            self.cursor.execute(sql)
            return self.cursor.fetchall()
        except mysql.connector.Error as e:
            print(" Gagal mengambil data lahan:", e)
            return []

    def hapus_lahan(self, id_lahan):
        try:
            sql = "DELETE FROM lahan WHERE id_lahan = %s"
            self.cursor.execute(sql, (id_lahan,))
            self.conn.commit()
            print(" Data lahan berhasil dihapus!")
        except mysql.connector.Error as e:
            print(" Gagal menghapus data lahan:", e)

    def edit_lahan(self, id_lahan, id_pengguna, nama_pemilik, luas_lahan, alamat):
        try:
            sql = """UPDATE lahan
                     SET id_pengguna=%s, nama_pemilik=%s, luas_lahan=%s, alamat=%s
                     WHERE id_lahan=%s"""
            val = (id_pengguna, nama_pemilik, luas_lahan, alamat, id_lahan)
            self.cursor.execute(sql, val)
            self.conn.commit()
            print(" Data lahan berhasil diperbarui!")
        except mysql.connector.Error as e:
            print(" Gagal memperbarui data lahan:", e)

    # ==========================================================
    # CRUD UNTUK TABEL TANAMAN
    # ==========================================================
    def simpan_tanaman(self, nama_tanaman, jenis_tanaman, tanggal_tanam, status_tanaman):
        """Simpan data tanaman baru"""
        try:
            sql = """INSERT INTO tanaman (nama_tanaman, jenis_tanaman, tanggal_tanam, status_tanaman)
                     VALUES (%s, %s, %s, %s)"""
            val = (nama_tanaman, jenis_tanaman, tanggal_tanam, status_tanaman)
            self.cursor.execute(sql, val)
            self.conn.commit()
            print(" Data tanaman berhasil disimpan!")
        except mysql.connector.Error as e:
            print(" Gagal menyimpan data tanaman:", e)

    def ambil_semua_tanaman(self):
        """Ambil semua data dari tabel tanaman"""
        try:
            sql = "SELECT * FROM tanaman ORDER BY id_tanaman DESC"
            self.cursor.execute(sql)
            return self.cursor.fetchall()
        except mysql.connector.Error as e:
            print(" Gagal mengambil data tanaman:", e)
            return []

    def hapus_tanaman(self, id_tanaman):
        """Hapus data tanaman berdasarkan ID"""
        try:
            sql = "DELETE FROM tanaman WHERE id_tanaman = %s"
            self.cursor.execute(sql, (id_tanaman,))
            self.conn.commit()
            print(" Data tanaman berhasil dihapus!")
        except mysql.connector.Error as e:
            print(" Gagal menghapus data tanaman:", e)

    def edit_tanaman(self, id_tanaman, nama_tanaman, jenis_tanaman, tanggal_tanam, status_tanaman):
        """Edit data tanaman"""
        try:
            sql = """UPDATE tanaman
                     SET nama_tanaman=%s, jenis_tanaman=%s, tanggal_tanam=%s, status_tanaman=%s
                     WHERE id_tanaman=%s"""
            val = (nama_tanaman, jenis_tanaman, tanggal_tanam, status_tanaman, id_tanaman)
            self.cursor.execute(sql, val)
            self.conn.commit()
            print(" Data tanaman berhasil diperbarui!")
        except mysql.connector.Error as e:
            print(" Gagal memperbarui data tanaman:", e)

    # ==========================================================
    # CRUD UNTUK TABEL PANEN
    # ==========================================================
    def simpan_panen(self, Lahan, id_tanaman, tanggal_panen, berat_panen_kg, kualitas):
        try:
            sql = """INSERT INTO panen (Lahan, id_tanaman, tanggal_panen, berat_panen_kg, kualitas)
                     VALUES (%s, %s, %s, %s, %s)"""
            val = (Lahan, id_tanaman, tanggal_panen, berat_panen_kg, kualitas)
            self.cursor.execute(sql, val)
            self.conn.commit()
            print(" Data panen berhasil disimpan!")
        except mysql.connector.Error as e:
            print(" Gagal menyimpan data panen:", e)

    def edit_panen(self, id_panen, Lahan, id_tanaman, tanggal_panen, berat_panen_kg, kualitas):
        try:
            sql = """UPDATE panen
                     SET Lahan=%s, id_tanaman=%s, tanggal_panen=%s, berat_panen_kg=%s, kualitas=%s
                     WHERE id_panen=%s"""
            val = (Lahan, id_tanaman, tanggal_panen, berat_panen_kg, kualitas, id_panen)
            self.cursor.execute(sql, val)
            self.conn.commit()
            print(" Data panen berhasil diperbarui!")
        except mysql.connector.Error as e:
            print(" Gagal memperbarui data panen:", e)

    def hapus_panen(self, id_panen):
        try:
            sql = "DELETE FROM panen WHERE id_panen = %s"
            self.cursor.execute(sql, (id_panen,))
            self.conn.commit()
            print(" Data panen berhasil dihapus!")
        except mysql.connector.Error as e:
            print(" Gagal menghapus data panen:", e)


    # ==========================================================
    # CRUD UNTUK TABEL STOK
    # ==========================================================
    def simpan_stok(self, id_tanaman, jumlah, lokasi, tanggal, ket):
        """Menyimpan data stok baru"""
        try:
            sql = """INSERT INTO stok (id_tanaman, jumlah_stok_kg, lokasi_gudang, tanggal_update, keterangan)
                    VALUES (%s, %s, %s, %s, %s)"""
            val = (id_tanaman, jumlah, lokasi, tanggal, ket)
            self.cursor.execute(sql, val)
            self.conn.commit()
            print(" Data stok berhasil disimpan!")
        except Exception as e:
            print(" Gagal menyimpan data stok:", e)

    def ambil_semua_stok(self):
        """Mengambil semua data stok"""
        try:
            sql = """SELECT s.id_stok, t.nama_tanaman, s.jumlah_stok_kg,
                    s.lokasi_gudang, s.tanggal_update, s.keterangan
                    FROM stok s
                    JOIN tanaman t ON s.id_tanaman = t.id_tanaman
                    ORDER BY s.id_stok DESC"""
            self.cursor.execute(sql)
            return self.cursor.fetchall()
        except Exception as e:
            print(" Gagal mengambil data stok:", e)
            return []

    def edit_stok(self, id_stok, id_tanaman, jumlah, lokasi, tanggal, ket):
        """Mengedit data stok berdasarkan ID"""
        try:
            sql = """UPDATE stok
                    SET id_tanaman=%s, jumlah_stok_kg=%s, lokasi_gudang=%s,
                    tanggal_update=%s, keterangan=%s
                     WHERE id_stok=%s"""
            val = (id_tanaman, jumlah, lokasi, tanggal, ket, id_stok)
            self.cursor.execute(sql, val)
            self.conn.commit()
            print(" Data stok berhasil diperbarui!")
        except Exception as e:
            print(" Gagal memperbarui data stok:", e)

    def hapus_stok(self, id_stok):
        """Menghapus data stok berdasarkan ID"""
        try:
            sql = "DELETE FROM stok WHERE id_stok=%s"
            self.cursor.execute(sql, (id_stok,))
            self.conn.commit()
            print(" Data stok berhasil dihapus!")
        except Exception as e:
            print(" Gagal menghapus data stok:", e)


    # ==========================================================
    # AMBIL SEMUA PENGGUNA
    # ==========================================================
    def ambil_semua_pengguna(self):
        try:
            query = "SELECT id_pengguna, nama_pengguna, email, no_hp, peran FROM pengguna"
            self.cursor.execute(query)
            return self.cursor.fetchall()
        except mysql.connector.Error as e:
            print(" Gagal mengambil data pengguna:", e)
            return []
