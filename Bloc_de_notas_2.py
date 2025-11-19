import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QTextEdit, QAction, QFileDialog, QMessageBox, QFontDialog
)
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import QFileInfo

class BlocDeNotas(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Bloc de Notas")
        self.setGeometry(100, 100, 800, 600)

        self.text_area = QTextEdit()
        self.setCentralWidget(self.text_area)
        self.ruta_archivo = None

        self.crear_menu()

    def crear_menu(self):
        menu = self.menuBar()

        archivo =  menu.addMenu("Archivo")

        nuevo = QAction("Nuevo", self)
        nuevo.triggered.connect(self.nuevo_archivo)
        archivo.addAction(nuevo)

        abrir = QAction("Abrir", self)
        abrir.triggered.connect(self.abrir_archivo)
        archivo.addAction(abrir)

        guardar = QAction("Guardar", self)
        guardar.triggered.connect(self.guardar_archivo)
        archivo.addAction(guardar)

        salir = QAction("Salir", self)
        salir.triggered.connect(self.close)
        archivo.addAction(salir)

        editar = menu.addMenu("Editar")

        cortar = QAction("Cortar", self)
        cortar.triggered.connect(self.text_area.cut)
        editar.addAction(cortar)

        copiar = QAction("Copiar", self)
        copiar.triggered.connect(self.text_area.copy)
        editar.addAction(copiar) 

        pegar = QAction("Pegar", self)
        pegar.triggered.connect(self.text_area.paste)
        editar.addAction(pegar)

        formato = menu.addMenu("Formato")

        fuente = QAction("Cambiar Fuente", self)
        fuente.triggered.connect(self.cambiar_fuente)
        formato.addAction(fuente)

    def nuevo_archivo(self):
        self.text_area.clear()
        self.ruta_archivo = None
        self.setWindowTitle("Bloc de Notas - Nuevo Documento")

    def abrir_archivo(self):
        ruta, _ = QFileDialog.getOpenFileName(self, "Abrir archivo", "", "Archivos de texto (*.txt);;Todos los archivos (*)")
        if ruta:
            with open(ruta, 'r', encoding='uft-8')as archivo:
                contenido = archivo.read()
                self.text_area.setText(contenido)
                self.ruta_archivo = ruta
                self.setWindowTitle(f"Bloc de Notas - {QFileInfo(ruta).fileName()}")

    def guardar_archivo(self):
        if self.ruta_archivo is None:
            ruta, _ = QFileDialog.getOpenFileNames(self, "Guardar archivo", "", "Archivo de texto (*.txt);;Todos los archivos (*)")
            if ruta:
                self.ruta_archivo = ruta
        if self.ruta_archivo:
            try:
                with open(self.ruta_archivo, "w", encoding='utf-8')as archivo:
                    archivo.write(self.text_area.toPlainText())
                    self.setWindowTitle(f"Bloc de Notas - {QFileInfo(self.ruta_archivo).fileName()}")
            except Exception as e:
                QMessageBox.warning(self, "Error", f"No se pudo guardar el archivo: {e}")

    def cambiar_fuente(self):
        fuente, ok = QFontDialog.getFont()
        if ok:
            self.text_area.setFont(fuente)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = BlocDeNotas()
    ventana.show()
    sys.exit(app.exec_())