# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtUiTools import QUiLoader
from crudDB import CrudDB

class Stok(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Load file .ui
        loader = QUiLoader()
        self.ui = loader.load("stok.ui", self)
        self.db = CrudDB()

        # Hubungkan tombol
        self.ui.BtnSimpan.clicked.connect(self.simpan)
        self.ui.BtnUbah.clicked.connect(self.ubah)
        self.ui.BtnHapus.clicked.connect(self.hapus)
        self.ui.tableWidget.cellClicked.connect(self.pilih_data)

        # Isi combobox tanaman
        self.isi_combo_tanaman()

        # Tampilkan data awal
        self.load_data()

    # =====================================================
    # ISI COMBOBOX TANAMAN
    # =====================================================
    def isi_combo_tanaman(self):
        try:
            data = self.db.ambil_semua("tanaman")
            self.ui.comboIDTanaman.clear()
            for row in data:
                tampil = f"{row['id_tanaman']} - {row['nama_tanaman']}"
                self.ui.comboIDTanaman.addItem(tampil, row['id_tanaman'])
        except Exception as e:
            print("Gagal load data tanaman:", e)

    # =====================================================
    # LOAD DATA STOK KE TABLE
    # =====================================================
    def load_data(self):
        try:
            data = self.db.ambil_semua_stok()
            self.ui.tableWidget.setRowCount(0)
            self.ui.tableWidget.setColumnCount(6)
            self.ui.tableWidget.setHorizontalHeaderLabels([
                "ID Stok", "Nama Tanaman", "Jumlah (Kg)",
                "Lokasi Gudang", "Tanggal Update", "Keterangan"
            ])

            for row_num, row in enumerate(data):
                self.ui.tableWidget.insertRow(row_num)
                self.ui.tableWidget.setItem(row_num, 0, QTableWidgetItem(str(row["id_stok"])))
                self.ui.tableWidget.setItem(row_num, 1, QTableWidgetItem(str(row["nama_tanaman"])))
                self.ui.tableWidget.setItem(row_num, 2, QTableWidgetItem(str(row["jumlah_stok_kg"])))
                self.ui.tableWidget.setItem(row_num, 3, QTableWidgetItem(str(row["lokasi_gudang"])))
                self.ui.tableWidget.setItem(row_num, 4, QTableWidgetItem(str(row["tanggal_update"])))
                self.ui.tableWidget.setItem(row_num, 5, QTableWidgetItem(str(row["keterangan"])))
        except Exception as e:
            print("Gagal load data stok:", e)

    # =====================================================
    # SIMPAN DATA
    # =====================================================
    def simpan(self):
        id_tanaman = self.ui.comboIDTanaman.currentData()
        jumlah = self.ui.EditJumlahStok.text()
        lokasi = self.ui.EditLokasiGudang.text()
        tanggal = self.ui.EditTanggalUpdate.text()
        ket = self.ui.textEdit.toPlainText()

        if not (id_tanaman and jumlah and lokasi):
            QMessageBox.warning(self, "Peringatan", "Lengkapi semua data stok!")
            return

        try:
            self.db.simpan_stok(id_tanaman, jumlah, lokasi, tanggal, ket)
            QMessageBox.information(self, "Sukses", "Data stok berhasil disimpan!")
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menyimpan data stok:\n{e}")

    # =====================================================
    # UBAH DATA
    # =====================================================
    def ubah(self):
        id_stok = self.ui.EditIdStok.text()
        id_tanaman = self.ui.comboIDTanaman.currentData()
        jumlah = self.ui.EditJumlahStok.text()
        lokasi = self.ui.EditLokasiGudang.text()
        tanggal = self.ui.EditTanggalUpdate.text()
        ket = self.ui.textEdit.toPlainText()

        if not id_stok:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diubah!")
            return

        try:
            self.db.edit_stok(id_stok, id_tanaman, jumlah, lokasi, tanggal, ket)
            QMessageBox.information(self, "Sukses", "Data stok berhasil diubah!")
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal mengubah data stok:\n{e}")

    # =====================================================
    # HAPUS DATA
    # =====================================================
    def hapus(self):
        id_stok = self.ui.EditIdStok.text()
        if not id_stok:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return

        try:
            self.db.hapus_stok(id_stok)
            QMessageBox.information(self, "Sukses", "Data stok berhasil dihapus!")
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menghapus data stok:\n{e}")

    # =====================================================
    # PILIH DATA DARI TABLE
    # =====================================================
    def pilih_data(self, row, col):
        try:
            self.ui.EditIdStok.setText(self.ui.tableWidget.item(row, 0).text())
            self.ui.EditJumlahStok.setText(self.ui.tableWidget.item(row, 2).text())
            self.ui.EditLokasiGudang.setText(self.ui.tableWidget.item(row, 3).text())
            self.ui.EditTanggalUpdate.setText(self.ui.tableWidget.item(row, 4).text())
            self.ui.textEdit.setPlainText(self.ui.tableWidget.item(row, 5).text())
        except Exception as e:
            print("Gagal pilih data:", e)
