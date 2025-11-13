# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pengguna.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QDialog,
    QFormLayout, QHeaderView, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QTableWidget, QTableWidgetItem,
    QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(917, 497)
        self.formLayoutWidget = QWidget(Dialog)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(70, 20, 751, 451))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.label_6 = QLabel(self.formLayoutWidget)
        self.label_6.setObjectName(u"label_6")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_6)

        self.EditID = QLineEdit(self.formLayoutWidget)
        self.EditID.setObjectName(u"EditID")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.EditID)

        self.label = QLabel(self.formLayoutWidget)
        self.label.setObjectName(u"label")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label)

        self.Editnama = QLineEdit(self.formLayoutWidget)
        self.Editnama.setObjectName(u"Editnama")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.Editnama)

        self.label_2 = QLabel(self.formLayoutWidget)
        self.label_2.setObjectName(u"label_2")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_2)

        self.Editemail = QLineEdit(self.formLayoutWidget)
        self.Editemail.setObjectName(u"Editemail")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.Editemail)

        self.label_3 = QLabel(self.formLayoutWidget)
        self.label_3.setObjectName(u"label_3")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_3)

        self.Edithp = QLineEdit(self.formLayoutWidget)
        self.Edithp.setObjectName(u"Edithp")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.Edithp)

        self.label_4 = QLabel(self.formLayoutWidget)
        self.label_4.setObjectName(u"label_4")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label_4)

        self.comboperan = QComboBox(self.formLayoutWidget)
        self.comboperan.addItem("")
        self.comboperan.addItem("")
        self.comboperan.addItem("")
        self.comboperan.setObjectName(u"comboperan")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.comboperan)

        self.label_5 = QLabel(self.formLayoutWidget)
        self.label_5.setObjectName(u"label_5")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.label_5)

        self.Editkatasandi = QLineEdit(self.formLayoutWidget)
        self.Editkatasandi.setObjectName(u"Editkatasandi")
        self.Editkatasandi.setEchoMode(QLineEdit.EchoMode.Password)

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.Editkatasandi)

        self.BtnSimpan = QPushButton(self.formLayoutWidget)
        self.BtnSimpan.setObjectName(u"BtnSimpan")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.FieldRole, self.BtnSimpan)

        self.btnEdit = QPushButton(self.formLayoutWidget)
        self.btnEdit.setObjectName(u"btnEdit")

        self.formLayout.setWidget(7, QFormLayout.ItemRole.FieldRole, self.btnEdit)

        self.btnHapus = QPushButton(self.formLayoutWidget)
        self.btnHapus.setObjectName(u"btnHapus")

        self.formLayout.setWidget(8, QFormLayout.ItemRole.FieldRole, self.btnHapus)

        self.tableWidget = QTableWidget(self.formLayoutWidget)
        if (self.tableWidget.columnCount() < 5):
            self.tableWidget.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        if (self.tableWidget.rowCount() < 5):
            self.tableWidget.setRowCount(5)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tableWidget.setAlternatingRowColors(True)
        self.tableWidget.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        self.formLayout.setWidget(9, QFormLayout.ItemRole.FieldRole, self.tableWidget)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label_6.setText(QCoreApplication.translate("Dialog", u"ID Pengguna :", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"Nama Pengguna :", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u"Email :", None))
        self.label_3.setText(QCoreApplication.translate("Dialog", u"No.HP :", None))
        self.label_4.setText(QCoreApplication.translate("Dialog", u"Peran :", None))
        self.comboperan.setItemText(0, QCoreApplication.translate("Dialog", u"Petani", None))
        self.comboperan.setItemText(1, QCoreApplication.translate("Dialog", u"Petugas", None))
        self.comboperan.setItemText(2, QCoreApplication.translate("Dialog", u"Admin", None))

        self.label_5.setText(QCoreApplication.translate("Dialog", u"Kata Sandi :", None))
        self.BtnSimpan.setText(QCoreApplication.translate("Dialog", u"Simpan", None))
        self.btnEdit.setText(QCoreApplication.translate("Dialog", u"Edit", None))
        self.btnHapus.setText(QCoreApplication.translate("Dialog", u"Hapus", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Dialog", u"ID", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Dialog", u"Nama", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Dialog", u"Email", None));
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Dialog", u"No. HP", None));
        ___qtablewidgetitem4 = self.tableWidget.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Dialog", u"Peran", None));
    # retranslateUi

