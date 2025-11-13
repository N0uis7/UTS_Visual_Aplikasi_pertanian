# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QWidget, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from crudDB import CrudDB


class pengguna(QWidget):
    def __init__(self):
        super().__init__()

        # === LOAD FILE UI ===
        fileformutama = QFile("pengguna.ui")
        fileformutama.open(QFile.ReadOnly)
        formloader = QUiLoader()
        self.formutama = formloader.load(fileformutama, self)
        fileformutama.close()
        self.db = CrudDB()

        self.resize(self.formutama.size())
        self.formutama.show()

        # === HUBUNGKAN TOMBOL DENGAN FUNGSI ===
        self.formutama.BtnSimpan.clicked.connect(self.simpan_data)
        self.formutama.btnEdit.clicked.connect(self.edit_data)
        self.formutama.btnHapus.clicked.connect(self.hapus_data)

        # === SIAPKAN TABLE ===
        self.formutama.tableWidget.setColumnCount(5)
        self.formutama.tableWidget.setHorizontalHeaderLabels(["ID", "Nama", "Email", "No. HP", "Peran"])

    # =======================
    #   FUNGSI: SIMPAN DATA
    # =======================
    def simpan_data(self):
        id_pengguna = self.formutama.EditID.text()
        nama = self.formutama.Editnama.text()
        email = self.formutama.Editemail.text()
        no_hp = self.formutama.Edithp.text()
        peran = self.formutama.comboperan.currentText()
        kata_sandi = self.formutama.Editkatasandi.text()  # kalau ada kolom password di GUI

        if not id_pengguna or not nama:
            QMessageBox.warning(self, "Peringatan", "ID dan Nama wajib diisi!")
            return

        # Tambah ke tabel GUI
        baris = self.formutama.tableWidget.rowCount()
        self.formutama.tableWidget.insertRow(baris)
        self.formutama.tableWidget.setItem(baris, 0, self._buatItem(id_pengguna))
        self.formutama.tableWidget.setItem(baris, 1, self._buatItem(nama))
        self.formutama.tableWidget.setItem(baris, 2, self._buatItem(email))
        self.formutama.tableWidget.setItem(baris, 3, self._buatItem(no_hp))
        self.formutama.tableWidget.setItem(baris, 4, self._buatItem(peran))

        # Simpan ke database MySQL
        try:
            print(" Menyimpan data ke database...")
            self.db.simpan_pengguna(id_pengguna, nama, email, no_hp, peran, kata_sandi)
            QMessageBox.information(self, "Berhasil", "Data berhasil disimpan ke database!")
            print(" Data pengguna berhasil disimpan ke database!")
        except Exception as e:
            QMessageBox.critical(self, "Gagal", f"Gagal menyimpan ke database: {e}")
            print(" Error saat simpan:", e)

        # Kosongkan input
        self.formutama.EditID.clear()
        self.formutama.Editnama.clear()
        self.formutama.Editemail.clear()
        self.formutama.Edithp.clear()
        self.formutama.Editkatasandi.clear()
        self.formutama.comboperan.setCurrentIndex(0)

    # =======================
    #   FUNGSI: EDIT DATA
    # =======================
    def edit_data(self):
        baris = self.formutama.tableWidget.currentRow()
        if baris < 0:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang ingin diedit!")
            return

        id_pengguna = self.formutama.EditID.text()
        nama = self.formutama.Editnama.text()
        email = self.formutama.Editemail.text()
        no_hp = self.formutama.Edithp.text()

        self.formutama.tableWidget.setItem(baris, 0, self._buatItem(id_pengguna))
        self.formutama.tableWidget.setItem(baris, 1, self._buatItem(nama))
        self.formutama.tableWidget.setItem(baris, 2, self._buatItem(email))
        self.formutama.tableWidget.setItem(baris, 3, self._buatItem(no_hp))

        QMessageBox.information(self, "Berhasil", "Data berhasil diperbarui!")

    # =======================
    #   FUNGSI: HAPUS DATA
    # =======================
    def hapus_data(self):
        baris = self.formutama.tableWidget.currentRow()
        if baris < 0:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang ingin dihapus!")
            return

        self.formutama.tableWidget.removeRow(baris)
        QMessageBox.information(self, "Berhasil", "Data berhasil dihapus!")

    # =======================
    #   FUNGSI BANTUAN
    # =======================
    def _buatItem(self, teks):
        from PySide6.QtWidgets import QTableWidgetItem
        return QTableWidgetItem(teks)
