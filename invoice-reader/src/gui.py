import sys
import json
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget, QLabel, QPushButton
)
from PyQt5.QtCore import Qt

from pdf_reader import PdfReader
from xml_reader import XmlReader
from main import procesar_factura

class DragDropWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAcceptDrops(True)
        self.file_path = None

        self.label = QLabel("Arrastra aquí tu factura PDF o XML", self)
        self.label.setAlignment(Qt.AlignCenter)
        self.table = QTableWidget(self)
        self.button = QPushButton("Procesar", self)
        self.button.clicked.connect(self.on_process_clicked)

        layout = QVBoxLayout(self)
        layout.addWidget(self.label)
        layout.addWidget(self.button)
        layout.addWidget(self.table)

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()

    def dropEvent(self, event):
        urls = event.mimeData().urls()
        if urls:
            self.file_path = urls[0].toLocalFile()
            self.label.setText(f"Archivo listo: {self.file_path}")

    def on_process_clicked(self):
        if not self.file_path:
            self.label.setText("Primero arrastra un archivo PDF o XML.")
            return
        self.label.setText(f"Procesando: {self.file_path}")
        self.process_file(self.file_path)

    def process_file(self, file_path):
        respuesta = procesar_factura(file_path)
        self.label.setText("Resultado AI:")

        # Intenta parsear la respuesta como JSON
        try:
            # Busca el primer bloque JSON en la respuesta
            json_match = None
            if isinstance(respuesta, str):
                import re
                match = re.search(r'\{.*\}', respuesta, re.DOTALL)
                if match:
                    json_match = match.group(0)
            if json_match:
                datos = json.loads(json_match)
            else:
                datos = json.loads(respuesta)

            productos = datos.get("productos", [])
            headers = ["codigo", "descripcion", "cantidad", "precio_unitario", "precio_total", "iva", "categoria"]

            self.table.clear()
            self.table.setColumnCount(len(headers))
            self.table.setRowCount(len(productos))
            self.table.setHorizontalHeaderLabels(headers)
            for row_idx, producto in enumerate(productos):
                for col_idx, header in enumerate(headers):
                    value = str(producto.get(header, ""))
                    self.table.setItem(row_idx, col_idx, QTableWidgetItem(value))
        except Exception as e:
            # Si no es JSON, muestra la respuesta en una sola celda
            self.table.clear()
            self.table.setRowCount(1)
            self.table.setColumnCount(1)
            self.table.setHorizontalHeaderLabels(["Respuesta"])
            self.table.setItem(0, 0, QTableWidgetItem(str(respuesta)))

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Factura Reader - Drag & Drop")
        self.setGeometry(100, 100, 1000, 600)
        self.widget = DragDropWidget(self)
        self.setCentralWidget(self.widget)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())