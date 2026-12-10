# [Semana 30] html, datetime y clases nativas de impresión para Imprimir / Guardar PDF
import html
from datetime import datetime
from PySide6.QtGui import QTextDocument, QPageLayout
from PySide6.QtPrintSupport import QPrinter, QPrintPreviewDialog
# [Semana 29] csv, ruta de recursos, QIcon, QSize y QFileDialog para exportar a Excel
import csv
from utilidades.recurso_util import obtener_ruta_recurso
from PySide6.QtGui import QIcon
from PySide6.QtCore import QSize
from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox, QHeaderView, QFileDialog
# [Semana 26] Debounce (QTimer) y semáforo visual (QColor, QBrush)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor, QBrush

from views.frm_producto_reporte_ui import Ui_Form
from controllers.producto_controller import ProductoController
from controllers.categoria_controller import CategoriaController
from exceptions.bodega_exceptions import BodegaException


# [Semana 25] Reporte de Productos (Rioja): consultas con filtros multinivel
# [Semana 26] Optimizado con Debounce, botón Limpiar, ordenamiento seguro, semáforo y ficha rápida
class ProductoReporteView(QWidget, Ui_Form):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)

        # [Semana 29] Botón Exportar a Excel: icono portable, ToolTip y evento clicked
        ruta_iconos = obtener_ruta_recurso("assets/icons")    # [Semana 31]
        icono_excel = ruta_iconos / "excel.png"
        if icono_excel.exists():
            self.btn_exportar.setText("")
            self.btn_exportar.setIcon(QIcon(str(icono_excel)))
            self.btn_exportar.setIconSize(QSize(24, 24))
        self.btn_exportar.setToolTip("Exportar resultados filtrados a Excel (CSV)")
        self.btn_exportar.setStyleSheet("""
            QPushButton { background-color: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; }
            QPushButton:hover { background-color: #dcfce7; border: 1px solid #16a34a; }
        """)
        self.btn_exportar.clicked.connect(self._exportar_a_excel)

        # [Semana 30] Botón Imprimir / PDF: icono portable, ToolTip y evento clicked
        icono_imprimir = ruta_iconos / "impresora.png"
        if icono_imprimir.exists():
            self.btn_imprimir.setText("")
            self.btn_imprimir.setIcon(QIcon(str(icono_imprimir)))
            self.btn_imprimir.setIconSize(QSize(24, 24))
        self.btn_imprimir.setToolTip("Imprimir reporte o guardar como PDF")
        self.btn_imprimir.setStyleSheet("""
            QPushButton { background-color: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; }
            QPushButton:hover { background-color: #dbeafe; border: 1px solid #1d4ed8; }
        """)
        self.btn_imprimir.clicked.connect(self._imprimir_reporte)

        self._controlador = ProductoController()

        # [Semana 25] Comportamiento inicial de la grilla y de la caja de búsqueda
        self._configurar_cabeceras()
        self.txt_buscar.setClearButtonEnabled(True)

        # [Semana 26] OPTIMIZACIÓN 1: temporizador Debounce (450 ms)
        self._timer_busqueda = QTimer(self)
        self._timer_busqueda.setSingleShot(True)
        self._timer_busqueda.timeout.connect(self._aplicar_filtros)

        self._cargar_combo_categoria()
        # [Semana 25] Cada filtro dispara la consulta multinivel
        self.cbo_categoria.currentIndexChanged.connect(self._aplicar_filtros)
        self.chk_stock_bajo.stateChanged.connect(self._aplicar_filtros)
        # [Semana 26] El texto espera 450 ms (Debounce) y el botón Limpiar reinicia todo
        self.txt_buscar.textChanged.connect(self._al_escribir_busqueda)
        self.btn_limpiar.clicked.connect(self._limpiar_todos_los_filtros)
        # [Semana 26] Conexión tabla -> consulta dinámica (ficha rápida)
        self.tbl_reporte.itemSelectionChanged.connect(self._al_seleccionar_fila)

        # [Semana 25] Carga inicial
        self._aplicar_filtros()

    # [Semana 25] Ancho responsivo de las columnas
    def _configurar_cabeceras(self):
        cabecera = self.tbl_reporte.horizontalHeader()
        cabecera.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)  # Código
        cabecera.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)  # Producto
        cabecera.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)  # Categoría
        cabecera.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)  # Precio S/
        cabecera.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)  # Stock
        cabecera.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)  # Mínimo
        cabecera.setSectionResizeMode(6, QHeaderView.ResizeMode.ResizeToContents)  # Estado

    # [Semana 25] Sincroniza el combo desde MySQL (opción 0 = todos)
    def _cargar_combo_categoria(self):
        try:
            self.cbo_categoria.clear()
            self.cbo_categoria.addItem("-- Todas las Categorías --", 0)
            for reg in CategoriaController().listar_categorias():
                self.cbo_categoria.addItem(reg['nombre'], reg['id_categoria'])
        except BodegaException as error:
            QMessageBox.critical(self, "Error de Sincronización", f"No se pudo cargar el combo: {error}")

    # [Semana 26] Patrón Debounce: reinicia el reloj en cada pulsación de tecla
    def _al_escribir_busqueda(self):
        self._timer_busqueda.start(450)

    # [Semana 26] Restablece los filtros sin disparar consultas redundantes (blockSignals)
    def _limpiar_todos_los_filtros(self):
        self._timer_busqueda.stop()
        controles = (self.cbo_categoria, self.chk_stock_bajo, self.txt_buscar)
        for control in controles:
            control.blockSignals(True)

        self.cbo_categoria.setCurrentIndex(0)
        self.chk_stock_bajo.setChecked(False)
        self.txt_buscar.clear()

        for control in controles:
            control.blockSignals(False)
        # Una única consulta limpia
        self._aplicar_filtros()

    # [Semana 25] Ejecuta la consulta multinivel contra MySQL y actualiza la grilla
    def _aplicar_filtros(self):
        try:
            categoria_id = self.cbo_categoria.currentData()
            if categoria_id is None:
                categoria_id = 0
            stock_bajo = self.chk_stock_bajo.isChecked()
            criterio = self.txt_buscar.text()

            lista_filtrada = self._controlador.filtrar_reporte(categoria_id, stock_bajo, criterio)
            self._renderizar_tabla(lista_filtrada)
            # [Semana 26] Contador de resultados
            self._actualizar_feedback_ux(len(lista_filtrada))
        except BodegaException as ex:
            self.lbl_contador.setText(f"Error al consultar datos: {ex}")

    # [Semana 26] Ordenamiento seguro + ID oculto + semáforo visual
    def _renderizar_tabla(self, lista):
        # IMPORTANTE: desactivar el ordenamiento antes de insertar filas para evitar desalineación
        self.tbl_reporte.setSortingEnabled(False)
        self.tbl_reporte.setRowCount(0)

        for fila_idx, reg in enumerate(lista):
            self.tbl_reporte.insertRow(fila_idx)
            celdas = [
                QTableWidgetItem(str(reg['codigo_barras'])),                   # Código
                QTableWidgetItem(str(reg['nombre_producto'])),                 # Producto
                QTableWidgetItem(str(reg['categoria'])),                       # Categoría
                QTableWidgetItem(f"{float(reg['precio_producto']):.2f}"),      # Precio S/
                QTableWidgetItem(str(reg['stock_actual'])),                    # Stock
                QTableWidgetItem(str(reg['stock_minimo'])),                    # Mínimo
                QTableWidgetItem(str(reg['estado_stock'])),                    # Estado
            ]
            # [Semana 25] ID oculto en la celda 0 para la consulta dinámica al seleccionar
            celdas[0].setData(99, reg['id_producto'])
            apagado = False

            for col_idx, item in enumerate(celdas):
                # UX defensiva: celdas de solo lectura
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                if col_idx in [0, 2, 3, 4, 5, 6]:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                # [Semana 26] Semáforo visual
                if reg['estado_stock'] == 'Stock bajo':
                    # Alerta de reposición: fila en rojo claro
                    item.setBackground(QBrush(QColor(255, 214, 214)))
                elif col_idx == 6:
                    item.setForeground(QBrush(QColor(0, 128, 0)))
                self.tbl_reporte.setItem(fila_idx, col_idx, item)

        # [Semana 26] Reactiva el ordenamiento interactivo por clic en las cabeceras
        self.tbl_reporte.setSortingEnabled(True)

    # [Semana 26] Mensaje claro sobre el resultado de la consulta
    def _actualizar_feedback_ux(self, total: int):
        if total == 0:
            self.lbl_contador.setText("No se encontraron productos con los filtros aplicados.")
            self.lbl_detalle.setText("Sin selección activa.")
        elif total == 1:
            self.lbl_contador.setText("Mostrando 1 producto encontrado.")
        else:
            self.lbl_contador.setText(f"Mostrando {total} productos encontrados.")

    # [Semana 26] Ficha rápida: al seleccionar una fila consulta el registro completo por su ID
    def _al_seleccionar_fila(self):
        fila = self.tbl_reporte.currentRow()
        if fila < 0:
            return
        item_id = self.tbl_reporte.item(fila, 0)
        if not item_id:
            return
        id_registro = item_id.data(99)
        try:
            datos = self._controlador.obtener_producto_por_id(id_registro)
            faltan = datos['stock_minimo'] - datos['stock_actual']
            aviso = f"faltan {faltan} unidades para el mínimo" if faltan > 0 else (
                "está justo en el mínimo: reponer pronto" if faltan == 0 else "stock suficiente")
            self.lbl_detalle.setText(
                f"Producto: {datos['nombre_producto']}   |   Stock: {datos['stock_actual']} "
                f"(mínimo {datos['stock_minimo']})   |   {aviso}"
            )
        except BodegaException as error:
            self.lbl_detalle.setText(f"No se pudo cargar el detalle: {error}")

    # [Semana 29] Exporta las cabeceras y filas visibles/filtradas de tbl_reporte a CSV para Excel
    def _exportar_a_excel(self):
        total_filas = self.tbl_reporte.rowCount()
        if total_filas == 0:
            QMessageBox.warning(self, "Sin Datos", "No hay registros filtrados en la tabla para exportar.")
            return

        ruta, _ = QFileDialog.getSaveFileName(
            self,
            "Guardar Reporte en Excel (CSV)",
            "Reporte_Productos.csv",
            "Archivo CSV para Excel (*.csv)"
        )
        if not ruta:
            return  # cancelación limpia

        try:
            total_cols = self.tbl_reporte.columnCount()
            cabeceras = [self.tbl_reporte.horizontalHeaderItem(c).text() for c in range(total_cols)]
            # utf-8-sig (BOM) -> Excel reconoce tildes y ñ; delimiter=";" -> una columna por celda
            with open(ruta, mode="w", newline="", encoding="utf-8-sig") as archivo:
                escritor = csv.writer(archivo, delimiter=";")
                escritor.writerow(cabeceras)
                for fila in range(total_filas):
                    datos_fila = [
                        self.tbl_reporte.item(fila, col).text() if self.tbl_reporte.item(fila, col) else ""
                        for col in range(total_cols)
                    ]
                    escritor.writerow(datos_fila)
            QMessageBox.information(self, "Exportación Exitosa",
                                    f"Se exportaron {total_filas} registros correctamente.")
        except PermissionError:
            QMessageBox.critical(self, "Archivo Abierto", "Cierre el archivo en Excel antes de volver a exportarlo.")
        except Exception as error:
            QMessageBox.critical(self, "Error", f"No se pudo exportar el archivo: {error}")

    # [Semana 30] Construye el documento ejecutivo con los registros filtrados y abre Vista Previa / PDF
    def _imprimir_reporte(self):
        total_filas = self.tbl_reporte.rowCount()
        # [Semana 30] Validación defensiva: no se abre la vista previa con la grilla vacía
        if total_filas == 0:
            QMessageBox.warning(self, "Sin Datos", "No hay registros filtrados en la tabla para imprimir.")
            return

        total_cols = self.tbl_reporte.columnCount()

        # [Semana 30] 1. Cabeceras de la grilla, sanitizadas con html.escape()
        cabeceras_html = "".join(
            f"<th style='background-color:#1e3a8a; color:white; padding:6px; text-align:left;'>"
            f"{html.escape(self.tbl_reporte.horizontalHeaderItem(c).text())}</th>"
            for c in range(total_cols)
        )

        # [Semana 30] 2. Filas filtradas visibles (celda vacía -> texto vacío)
        filas_html = ""
        for fila in range(total_filas):
            celdas = "".join(
                f"<td style='padding:5px; border:1px solid #cbd5e1;'>"
                f"{html.escape(self.tbl_reporte.item(fila, col).text() if self.tbl_reporte.item(fila, col) else '')}</td>"
                for col in range(total_cols)
            )
            filas_html += f"<tr>{celdas}</tr>"

        # [Semana 30] 3. Metadatos de auditoría: fecha de emisión y filtros activos
        fecha_actual = datetime.now().strftime("%d/%m/%Y %H:%M")
        filtros_activos = (
            f"Categoría: {self.cbo_categoria.currentText()} | "
            f"Solo stock bajo: {'Sí' if self.chk_stock_bajo.isChecked() else 'No'} | "
            f"Búsqueda: '{self.txt_buscar.text().strip() or 'Todos'}'"
        )

        # [Semana 30] 4. Estructura visual del documento ejecutivo
        documento_html = f"""
        <div style="font-family: Arial, sans-serif; color: #1e293b;">
            <p style="font-size: 9pt; color: #475569; margin-bottom: 0;">Bodega D&amp;T – Sistema de Gestión Comercial y Control de Abastecimiento</p>
            <h2 style="color: #1e3a8a; margin-top: 2px; margin-bottom: 4px;">Reporte Ejecutivo de Productos</h2>
            <p style="font-size: 9pt; color: #475569; margin-top: 0;">
                <b>Filtros aplicados:</b> {html.escape(filtros_activos)} &nbsp;|&nbsp;
                <b>Fecha de emisión:</b> {fecha_actual}
            </p>
            <table width="100%" cellspacing="0" style="border-collapse: collapse; font-size: 9pt;">
                <thead><tr>{cabeceras_html}</tr></thead>
                <tbody>{filas_html}</tbody>
            </table>
            <p style="font-size: 9pt; text-align: right; margin-top: 10px;">
                Total de registros incluidos: <b>{total_filas}</b>
            </p>
        </div>
        """

        # [Semana 30] 5. Impresora en horizontal + Vista Previa (imprimir o guardar en .pdf)
        impresora = QPrinter(QPrinter.PrinterMode.HighResolution)
        impresora.setPageOrientation(QPageLayout.Orientation.Landscape)

        documento = QTextDocument()
        documento.setHtml(documento_html)

        vista_previa = QPrintPreviewDialog(impresora, self)
        vista_previa.setWindowTitle("Vista Previa de Impresión / Guardar PDF")
        vista_previa.resize(950, 680)
        vista_previa.paintRequested.connect(documento.print_)
        vista_previa.exec()
