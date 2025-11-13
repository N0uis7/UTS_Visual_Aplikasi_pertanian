# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtUiTools import QUiLoader
from crudDB import CrudDB

class Lahan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Load file .ui
        loader = QUiLoader()
        self.ui = loader.load("lahan.ui", self)
        self.db = CrudDB()

        # Hubungkan tombol ke fungsi
        self.ui.BtnSimpan.clicked.connect(self.simpan)
        self.ui.BtnUbah.clicked.connect(self.ubah)
        self.ui.BtnHapus.clicked.connect(self.hapus)
        self.ui.tableWidget.cellClicked.connect(self.pilih_data)

        # Muat data awal
        self.load_data()

    # =====================================================
    # TAMPILKAN DATA DARI DATABASE
    # =====================================================
    def load_data(self):
        self.db.cursor.execute("SELECT id_lahan, id_pengguna, nama_pemilik, luas_lahan, alamat FROM lahan")
        data = self.db.cursor.fetchall()

        self.ui.tableWidget.setRowCount(0)
        self.ui.tableWidget.setColumnCount(5)
        self.ui.tableWidget.setHorizontalHeaderLabels(
            ["ID Lahan", "ID Pengguna", "Nama Pemilik", "Luas Lahan", "Alamat"]
        )

        for row_num, row in enumerate(data):
            self.ui.tableWidget.insertRow(row_num)
            self.ui.tableWidget.setItem(row_num, 0, QTableWidgetItem(str(row["id_lahan"])))
            self.ui.tableWidget.setItem(row_num, 1, QTableWidgetItem(str(row["id_pengguna"])))
            self.ui.tableWidget.setItem(row_num, 2, QTableWidgetItem(str(row["nama_pemilik"])))
            self.ui.tableWidget.setItem(row_num, 3, QTableWidgetItem(str(row["luas_lahan"])))
            self.ui.tableWidget.setItem(row_num, 4, QTableWidgetItem(str(row["alamat"])))

    # =====================================================
    # SIMPAN DATA LAHAN
    # =====================================================
    def simpan(self):
        id_pengguna = self.ui.EditPengguna.text()
        nama_pemilik = self.ui.EditNamaPemilik.text()
        luas_lahan = self.ui.EditLuas.text()
        alamat = self.ui.EditAlamat.text()

        if not (id_pengguna and nama_pemilik):
            QMessageBox.warning(self, "Peringatan", "Lengkapi data terlebih dahulu!")
            return

        try:
            sql = """INSERT INTO lahan (id_pengguna, nama_pemilik, luas_lahan, alamat)
                     VALUES (%s, %s, %s, %s)"""
            val = (id_pengguna, nama_pemilik, luas_lahan, alamat)
            self.db.cursor.execute(sql, val)
            self.db.conn.commit()
            QMessageBox.information(self, "Sukses", "Data lahan berhasil disimpan!")
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menyimpan data:\n{e}")

    # =====================================================
    # UBAH DATA LAHAN
    # =====================================================
    def ubah(self):
        id_lahan = self.ui.EditIdLahan.text()
        id_pengguna = self.ui.EditPengguna.text()
        nama_pemilik = self.ui.EditNamapemilik.text()
        luas_lahan = self.ui.EditLuas.text()
        alamat = self.ui.EditAlamat.text()

        if not id_lahan:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diubah!")
            return

        try:
            sql = """UPDATE lahan
                     SET id_pengguna=%s, nama_pemilik=%s, luas_lahan=%s, alamat=%s
                     WHERE id_lahan=%s"""
            val = (id_pengguna, nama_pemilik, luas_lahan, alamat, id_lahan)
            self.db.cursor.execute(sql, val)
            self.db.conn.commit()
            QMessageBox.information(self, "Sukses", "Data lahan berhasil diperbarui!")
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal mengubah data:\n{e}")

    # =====================================================
    # HAPUS DATA LAHAN
    # =====================================================
    def hapus(self):
        id_lahan = self.ui.EditIdLahan.text()
        if not id_lahan:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return

        try:
            sql = "DELETE FROM lahan WHERE id_lahan = %s"
            self.db.cursor.execute(sql, (id_lahan,))
            self.db.conn.commit()
            QMessageBox.information(self, "Sukses", "Data lahan berhasil dihapus!")
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menghapus data:\n{e}")

    # =====================================================
    # AMBIL DATA SAAT KLIK DI TABEL
    # =====================================================
    def pilih_data(self, row, col):
        self.ui.EditLahan.setText(self.ui.tableWidget.item(row, 0).text())
        self.ui.EditPengguna.setText(self.ui.tableWidget.item(row, 1).text())
        self.ui.EditNamaPemilik.setText(self.ui.tableWidget.item(row, 2).text())
        self.ui.EditLuas.setText(self.ui.tableWidget.item(row, 3).text())
        self.ui.EditAlamat.setText(self.ui.tableWidget.item(row, 4).text())
