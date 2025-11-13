# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtUiTools import QUiLoader
from crudDB import CrudDB

class panen(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Load file .ui
        loader = QUiLoader()
        self.ui = loader.load("panen.ui", self)
        self.db = CrudDB()

        # Hubungkan tombol ke fungsi
        self.ui.BtnSimpan.clicked.connect(self.simpan)
        self.ui.BtnUbah.clicked.connect(self.ubah)
        self.ui.BtnHapus.clicked.connect(self.hapus)
        self.ui.tablePanen.cellClicked.connect(self.pilih_data)

        # Isi combobox dari tabel lahan & tanaman
        self.comboLahan()
        self.isi_combo_tanaman()

        # Load data panen awal
        self.load_data()

    # =====================================================
    # ISI COMBOBOX LAHAN & TANAMAN
    # =====================================================
    def comboLahan(self):
        try:
            data = self.db.ambil_semua("Lahan")
            self.ui.ComboLahan.clear()
            for row in data:
                # Tampilkan ID + Nama Pemilik di combobox
                tampil = f"{row['Lahan']} - {row['nama_pemilik']}"
                self.ui.ComboLahan.addItem(tampil, row['Lahan'])
        except Exception as e:
            print("Gagal load data Lahan:", e)

    def isi_combo_tanaman(self):
        try:
            data = self.db.ambil_semua("tanaman")
            self.ui.ComboIdTanaman.clear()
            for row in data:
                tampil = f"{row['id_tanaman']} - {row['nama_tanaman']}"
                self.ui.ComboIdTanaman.addItem(tampil, row['id_tanaman'])
        except Exception as e:
            print("Gagal load data tanaman:", e)

    # =====================================================
    # TAMPILKAN DATA PANEN KE TABLE
    # =====================================================
    def load_data(self):
        try:
            sql = """SELECT p.id_panen, l.nama_pemilik, t.nama_tanaman,
                            p.tanggal_panen, p.berat_panen_kg, p.kualitas
                     FROM panen p
                     JOIN Lahan l ON p.Lahan = l.Lahan
                     JOIN tanaman t ON p.id_tanaman = t.id_tanaman
                     ORDER BY p.id_panen DESC"""
            self.db.cursor.execute(sql)
            data = self.db.cursor.fetchall()

            self.ui.tablePanen.setRowCount(0)
            self.ui.tablePanen.setColumnCount(6)
            self.ui.tablePanen.setHorizontalHeaderLabels([
                "ID Panen", "Nama Pemilik", "Nama Tanaman",
                "Tanggal Panen", "Berat (Kg)", "Kualitas"
            ])

            for row_num, row in enumerate(data):
                self.ui.tablePanen.insertRow(row_num)
                self.ui.tablePanen.setItem(row_num, 0, QTableWidgetItem(str(row["id_panen"])))
                self.ui.tablePanen.setItem(row_num, 1, QTableWidgetItem(str(row["nama_pemilik"])))
                self.ui.tablePanen.setItem(row_num, 2, QTableWidgetItem(str(row["nama_tanaman"])))
                self.ui.tablePanen.setItem(row_num, 3, QTableWidgetItem(str(row["tanggal_panen"])))
                self.ui.tablePanen.setItem(row_num, 4, QTableWidgetItem(str(row["berat_panen_kg"])))
                self.ui.tablePanen.setItem(row_num, 5, QTableWidgetItem(str(row["kualitas"])))
        except Exception as e:
            print("Gagal load data panen:", e)

    # =====================================================
    # SIMPAN DATA
    # =====================================================
    def simpan(self):
        Lahan = self.ui.ComboLahan.currentData()
        id_tanaman = self.ui.ComboIdTanaman.currentData()
        tanggal_panen = self.ui.EditTanggalPanen.text()
        berat = self.ui.EditBeratPanen.text()
        kualitas = self.ui.ComboKualitas.currentText()

        if not (Lahan and id_tanaman and berat):
            QMessageBox.warning(self, "Peringatan", "Lengkapi semua data panen!")
            return

        try:
            sql = """INSERT INTO panen (Lahan, id_tanaman, tanggal_panen, berat_panen_kg, kualitas)
                     VALUES (%s, %s, %s, %s, %s)"""
            val = (Lahan, id_tanaman, tanggal_panen, berat, kualitas)
            self.db.cursor.execute(sql, val)
            self.db.conn.commit()
            QMessageBox.information(self, "Sukses", "Data panen berhasil disimpan!")
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menyimpan data:\n{e}")

    # =====================================================
    # UBAH DATA
    # =====================================================
    def ubah(self):
        id_panen = self.ui.EditIdPanen.text()
        Lahan = self.ui.ComboLahan.currentData()
        id_tanaman = self.ui.ComboIdTanaman.currentData()
        tanggal_panen = self.ui.EditTanggalPanen.text()
        berat = self.ui.EditBeratPanen.text()
        kualitas = self.ui.ComboKualitas.currentText()

        if not id_panen:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diubah!")
            return

        try:
            sql = """UPDATE panen
                     SET Lahan=%s, id_tanaman=%s, tanggal_panen=%s,
                         berat_panen_kg=%s, kualitas=%s
                     WHERE id_panen=%s"""
            val = (Lahan, id_tanaman, tanggal_panen, berat, kualitas, id_panen)
            self.db.cursor.execute(sql, val)
            self.db.conn.commit()
            QMessageBox.information(self, "Sukses", "Data panen berhasil diubah!")
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal mengubah data:\n{e}")

    # =====================================================
    # HAPUS DATA
    # =====================================================
    def hapus(self):
        id_panen = self.ui.EditIdPanen.text()
        if not id_panen:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return

        try:
            sql = "DELETE FROM panen WHERE id_panen=%s"
            self.db.cursor.execute(sql, (id_panen,))
            self.db.conn.commit()
            QMessageBox.information(self, "Sukses", "Data panen berhasil dihapus!")
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menghapus data:\n{e}")

    # =====================================================
    # AMBIL DATA DARI TABEL SAAT DIKLIK
    # =====================================================
    def pilih_data(self, row, col):
        self.ui.EditIdPanen.setText(self.ui.tablePanen.item(row, 0).text())
        self.ui.EditBeratPanen.setText(self.ui.tablePanen.item(row, 4).text())
        # Kualitas
        kualitas = self.ui.tablePanen.item(row, 5).text()
        index = self.ui.ComboKualitas.findText(kualitas)
        if index >= 0:
            self.ui.ComboKualitas.setCurrentIndex(index)
