# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_Main(object):
    def setupUi(self, Main):
        if not Main.objectName():
            Main.setObjectName(u"Main")
        Main.resize(800, 600)
        self.actionPengguna = QAction(Main)
        self.actionPengguna.setObjectName(u"actionPengguna")
        self.actionLahan = QAction(Main)
        self.actionLahan.setObjectName(u"actionLahan")
        self.actionstok = QAction(Main)
        self.actionstok.setObjectName(u"actionstok")
        self.actiontanaman = QAction(Main)
        self.actiontanaman.setObjectName(u"actiontanaman")
        self.actionpanen = QAction(Main)
        self.actionpanen.setObjectName(u"actionpanen")
        self.centralwidget = QWidget(Main)
        self.centralwidget.setObjectName(u"centralwidget")
        Main.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(Main)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 25))
        self.menuMenu_Utama = QMenu(self.menubar)
        self.menuMenu_Utama.setObjectName(u"menuMenu_Utama")
        Main.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(Main)
        self.statusbar.setObjectName(u"statusbar")
        Main.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuMenu_Utama.menuAction())
        self.menuMenu_Utama.addAction(self.actionPengguna)
        self.menuMenu_Utama.addAction(self.actionLahan)
        self.menuMenu_Utama.addAction(self.actionpanen)
        self.menuMenu_Utama.addAction(self.actiontanaman)
        self.menuMenu_Utama.addAction(self.actionstok)

        self.retranslateUi(Main)

        QMetaObject.connectSlotsByName(Main)
    # setupUi

    def retranslateUi(self, Main):
        Main.setWindowTitle(QCoreApplication.translate("Main", u"Main", None))
        self.actionPengguna.setText(QCoreApplication.translate("Main", u"Pengguna", None))
        self.actionLahan.setText(QCoreApplication.translate("Main", u"Lahan", None))
        self.actionstok.setText(QCoreApplication.translate("Main", u"stok", None))
        self.actiontanaman.setText(QCoreApplication.translate("Main", u"tanaman", None))
        self.actionpanen.setText(QCoreApplication.translate("Main", u"panen", None))
        self.menuMenu_Utama.setTitle(QCoreApplication.translate("Main", u"Menu Utama", None))
    # retranslateUi

