# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'panen.ui'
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
        Form.resize(699, 528)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(60, 40, 571, 451))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.formLayoutWidget)
        self.label.setObjectName(u"label")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label)

        self.label_5 = QLabel(self.formLayoutWidget)
        self.label_5.setObjectName(u"label_5")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_5)

        self.label_4 = QLabel(self.formLayoutWidget)
        self.label_4.setObjectName(u"label_4")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_4)

        self.label_3 = QLabel(self.formLayoutWidget)
        self.label_3.setObjectName(u"label_3")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_3)

        self.label_2 = QLabel(self.formLayoutWidget)
        self.label_2.setObjectName(u"label_2")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label_2)

        self.label_6 = QLabel(self.formLayoutWidget)
        self.label_6.setObjectName(u"label_6")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.label_6)

        self.EditIDPanen = QLineEdit(self.formLayoutWidget)
        self.EditIDPanen.setObjectName(u"EditIDPanen")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.EditIDPanen)

        self.comboLahan = QComboBox(self.formLayoutWidget)
        self.comboLahan.setObjectName(u"comboLahan")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.comboLahan)

        self.comboIDTanaman = QComboBox(self.formLayoutWidget)
        self.comboIDTanaman.setObjectName(u"comboIDTanaman")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.comboIDTanaman)

        self.EditTanggalPanen = QDateEdit(self.formLayoutWidget)
        self.EditTanggalPanen.setObjectName(u"EditTanggalPanen")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.EditTanggalPanen)

        self.EditBeratPanen = QLineEdit(self.formLayoutWidget)
        self.EditBeratPanen.setObjectName(u"EditBeratPanen")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.EditBeratPanen)

        self.comboKualitas = QComboBox(self.formLayoutWidget)
        self.comboKualitas.addItem("")
        self.comboKualitas.addItem("")
        self.comboKualitas.setObjectName(u"comboKualitas")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.comboKualitas)

        self.BtnSimpan = QPushButton(self.formLayoutWidget)
        self.BtnSimpan.setObjectName(u"BtnSimpan")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.FieldRole, self.BtnSimpan)

        self.BtnUbah = QPushButton(self.formLayoutWidget)
        self.BtnUbah.setObjectName(u"BtnUbah")

        self.formLayout.setWidget(7, QFormLayout.ItemRole.FieldRole, self.BtnUbah)

        self.BtnHapus = QPushButton(self.formLayoutWidget)
        self.BtnHapus.setObjectName(u"BtnHapus")

        self.formLayout.setWidget(8, QFormLayout.ItemRole.FieldRole, self.BtnHapus)

        self.tablePanen = QTableWidget(self.formLayoutWidget)
        if (self.tablePanen.columnCount() < 6):
            self.tablePanen.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        self.tablePanen.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tablePanen.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tablePanen.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tablePanen.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tablePanen.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tablePanen.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        if (self.tablePanen.rowCount() < 3):
            self.tablePanen.setRowCount(3)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tablePanen.setItem(0, 0, __qtablewidgetitem6)
        self.tablePanen.setObjectName(u"tablePanen")

        self.formLayout.setWidget(9, QFormLayout.ItemRole.FieldRole, self.tablePanen)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label.setText(QCoreApplication.translate("Form", u"ID Panen", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"ID Lahan", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"ID Tanaman", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Tanggal Panen", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Berat Panen", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"Kualitas", None))
        self.comboKualitas.setItemText(0, QCoreApplication.translate("Form", u"Bagus", None))
        self.comboKualitas.setItemText(1, QCoreApplication.translate("Form", u"Rusak", None))

        self.BtnSimpan.setText(QCoreApplication.translate("Form", u"Simpah", None))
        self.BtnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.BtnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        ___qtablewidgetitem = self.tablePanen.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID Panen", None));
        ___qtablewidgetitem1 = self.tablePanen.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"ID Lahan", None));
        ___qtablewidgetitem2 = self.tablePanen.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"ID Tanaman", None));
        ___qtablewidgetitem3 = self.tablePanen.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Tanggal Panen", None));
        ___qtablewidgetitem4 = self.tablePanen.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Berat Panen", None));
        ___qtablewidgetitem5 = self.tablePanen.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Form", u"Kualitas", None));

        __sortingEnabled = self.tablePanen.isSortingEnabled()
        self.tablePanen.setSortingEnabled(False)
        self.tablePanen.setSortingEnabled(__sortingEnabled)

    # retranslateUi

