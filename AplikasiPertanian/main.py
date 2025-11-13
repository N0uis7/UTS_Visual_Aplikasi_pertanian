import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from pengguna import pengguna
from lahan import Lahan
from panen import panen
from tanaman import Tanaman
from stok import Stok

class halamanUtama(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        fileformutama = QFile("main.ui")
        fileformutama.open(QFile.ReadOnly)

        formloader = QUiLoader()
        self.formutama = formloader.load(fileformutama, self)

        self.setMenuBar(self.formutama.menuBar())
        self.resize(self.formutama.size())

        # koneksi menu ke form masing-masing
        self.formutama.actionPengguna.triggered.connect(self.bukapengguna)
        self.formutama.actionLahan.triggered.connect(self.bukalahan)
        self.formutama.actionpanen.triggered.connect(self.bukapanen)
        self.formutama.actiontanaman.triggered.connect(self.bukatanaman)
        self.formutama.actionstok.triggered.connect(self.bukaStok)


        fileformutama.close()

    def bukapengguna(self):
        self.formpengguna = pengguna()
        self.formpengguna.show()

    def bukalahan(self):
        self.formlahan = Lahan()
        self.formlahan.show()

    def bukapanen(self):
        self.formpanen = panen()
        self.formpanen.show()

    def bukatanaman(self):
        self.formtanaman = Tanaman()
        self.formtanaman.show()

    def bukaStok(self):
        self.formstok = Stok()
        self.formstok.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = halamanUtama()
    widget.show()
    sys.exit(app.exec())
