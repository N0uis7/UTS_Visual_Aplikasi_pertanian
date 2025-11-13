# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'tanaman.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QFormLayout,
    QHeaderView, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QTableWidget, QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(746, 545)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(90, 60, 581, 441))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.formLayoutWidget)
        self.label.setObjectName(u"label")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label)

        self.label_2 = QLabel(self.formLayoutWidget)
        self.label_2.setObjectName(u"label_2")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_2)

        self.label_3 = QLabel(self.formLayoutWidget)
        self.label_3.setObjectName(u"label_3")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_3)

        self.label_4 = QLabel(self.formLayoutWidget)
        self.label_4.setObjectName(u"label_4")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_4)

        self.label_5 = QLabel(self.formLayoutWidget)
        self.label_5.setObjectName(u"label_5")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label_5)

        self.EditIDTanaman = QLineEdit(self.formLayoutWidget)
        self.EditIDTanaman.setObjectName(u"EditIDTanaman")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.EditIDTanaman)

        self.EditNamaTanaman = QLineEdit(self.formLayoutWidget)
        self.EditNamaTanaman.setObjectName(u"EditNamaTanaman")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.EditNamaTanaman)

        self.EditJenisTanaman = QLineEdit(self.formLayoutWidget)
        self.EditJenisTanaman.setObjectName(u"EditJenisTanaman")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.EditJenisTanaman)

        self.TanggalTanam = QDateEdit(self.formLayoutWidget)
        self.TanggalTanam.setObjectName(u"TanggalTanam")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.TanggalTanam)

        self.comboBox = QComboBox(self.formLayoutWidget)
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.setObjectName(u"comboBox")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.comboBox)

        self.BtnSimpan = QPushButton(self.formLayoutWidget)
        self.BtnSimpan.setObjectName(u"BtnSimpan")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.BtnSimpan)

        self.BtnUbah = QPushButton(self.formLayoutWidget)
        self.BtnUbah.setObjectName(u"BtnUbah")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.FieldRole, self.BtnUbah)

        self.BtnHapus = QPushButton(self.formLayoutWidget)
        self.BtnHapus.setObjectName(u"BtnHapus")

        self.formLayout.setWidget(7, QFormLayout.ItemRole.FieldRole, self.BtnHapus)

        self.tableWidget = QTableWidget(self.formLayoutWidget)
        if (self.tableWidget.columnCount() < 4):
            self.tableWidget.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        if (self.tableWidget.rowCount() < 5):
            self.tableWidget.setRowCount(5)
        self.tableWidget.setObjectName(u"tableWidget")

        self.formLayout.setWidget(8, QFormLayout.ItemRole.FieldRole, self.tableWidget)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label.setText(QCoreApplication.translate("Form", u"ID Tanaman", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Nama Tanaman", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Jenis Tanaman", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Tanggal Tanam", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Status Tanaman", None))
        self.comboBox.setItemText(0, QCoreApplication.translate("Form", u"Sedang Tumbuh", None))
        self.comboBox.setItemText(1, QCoreApplication.translate("Form", u"Siap Panen", None))
        self.comboBox.setItemText(2, QCoreApplication.translate("Form", u"Gagal", None))

        self.BtnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.BtnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.BtnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID Tanaman", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama Tanaman", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Tanggal Tanam", None));
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Status Tanaman", None));
    # retranslateUi

