# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtUiTools import QUiLoader
from crudDB import CrudDB

class Tanaman(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Load UI file
        loader = QUiLoader()
        self.ui = loader.load("tanaman.ui", self)
        self.db = CrudDB()

        # Hubungkan tombol ke fungsi
        self.ui.BtnSimpan.clicked.connect(self.simpan)
        self.ui.BtnUbah.clicked.connect(self.ubah)
        self.ui.BtnHapus.clicked.connect(self.hapus)
        self.ui.tableWidget.cellClicked.connect(self.pilih_data)

        # Tampilkan data saat awal
        self.load_data()

    # =====================================================
    # TAMPILKAN DATA DARI DATABASE
    # =====================================================
    def load_data(self):
        try:
            self.db.cursor.execute("SELECT id_tanaman, nama_tanaman, jenis_tanaman, tanggal_tanam, status_tanaman FROM tanaman")
            data = self.db.cursor.fetchall()

            self.ui.tableWidget.setRowCount(0)
            self.ui.tableWidget.setColumnCount(5)
            self.ui.tableWidget.setHorizontalHeaderLabels(
                ["ID Tanaman", "Nama Tanaman", "Jenis Tanaman", "Tanggal Tanam", "Status"]
            )

            for row_num, row in enumerate(data):
                self.ui.tableWidget.insertRow(row_num)
                self.ui.tableWidget.setItem(row_num, 0, QTableWidgetItem(str(row["id_tanaman"])))
                self.ui.tableWidget.setItem(row_num, 1, QTableWidgetItem(row["nama_tanaman"]))
                self.ui.tableWidget.setItem(row_num, 2, QTableWidgetItem(row["jenis_tanaman"]))
                self.ui.tableWidget.setItem(row_num, 3, QTableWidgetItem(str(row["tanggal_tanam"])))
                self.ui.tableWidget.setItem(row_num, 4, QTableWidgetItem(row["status_tanaman"]))
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal memuat data tanaman:\n{e}")

    # =====================================================
    # SIMPAN DATA TANAMAN
    # =====================================================
    def simpan(self):
        nama_tanaman = self.ui.EditNamaTanaman.text()
        jenis_tanaman = self.ui.EditJenisTanaman.text()
        tanggal_tanam = self.ui.TanggalTanam.text()
        status_tanaman = self.ui.comboBox.currentText()

        if not nama_tanaman:
            QMessageBox.warning(self, "Peringatan", "Nama tanaman tidak boleh kosong!")
            return

        try:
            sql = """INSERT INTO tanaman (nama_tanaman, jenis_tanaman, tanggal_tanam, status_tanaman)
                     VALUES (%s, %s, %s, %s)"""
            val = (nama_tanaman, jenis_tanaman, tanggal_tanam, status_tanaman)
            self.db.cursor.execute(sql, val)
            self.db.conn.commit()
            QMessageBox.information(self, "Sukses", "Data tanaman berhasil disimpan!")
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menyimpan data tanaman:\n{e}")

    # =====================================================
    # UBAH DATA TANAMAN
    # =====================================================
    def ubah(self):
        id_tanaman = self.ui.EditIDTanaman.text()
        nama_tanaman = self.ui.EditNamaTanaman.text()
        jenis_tanaman = self.ui.EditJenisTanaman.text()
        tanggal_tanam = self.ui.TanggalTanam.text()
        status_tanaman = self.ui.comboBox.currentText()

        if not id_tanaman:
            QMessageBox.warning(self, "Peringatan", "Pilih data tanaman yang akan diubah!")
            return

        try:
            sql = """UPDATE tanaman
                     SET nama_tanaman=%s, jenis_tanaman=%s, tanggal_tanam=%s, status_tanaman=%s
                     WHERE id_tanaman=%s"""
            val = (nama_tanaman, jenis_tanaman, tanggal_tanam, status_tanaman, id_tanaman)
            self.db.cursor.execute(sql, val)
            self.db.conn.commit()
            QMessageBox.information(self, "Sukses", "Data tanaman berhasil diperbarui!")
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal mengubah data tanaman:\n{e}")

    # =====================================================
    # HAPUS DATA TANAMAN
    # =====================================================
    def hapus(self):
        id_tanaman = self.ui.EditIDTanaman.text()
        if not id_tanaman:
            QMessageBox.warning(self, "Peringatan", "Pilih data tanaman yang akan dihapus!")
            return

        try:
            sql = "DELETE FROM tanaman WHERE id_tanaman = %s"
            self.db.cursor.execute(sql, (id_tanaman,))
            self.db.conn.commit()
            QMessageBox.information(self, "Sukses", "Data tanaman berhasil dihapus!")
            self.load_data()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menghapus data tanaman:\n{e}")

    # =====================================================
    # PILIH DATA SAAT KLIK DI TABEL
    # =====================================================
    def pilih_data(self, row, col):
        self.ui.EditIDTanaman.setText(self.ui.tableWidget.item(row, 0).text())
        self.ui.EditNamaTanaman.setText(self.ui.tableWidget.item(row, 1).text())
        self.ui.EditJenisTanaman.setText(self.ui.tableWidget.item(row, 2).text())
        self.ui.TanggalTanam.setText(self.ui.tableWidget.item(row, 3).text())
        self.ui.comboBox.setCurrentText(self.ui.tableWidget.item(row, 4).text())
