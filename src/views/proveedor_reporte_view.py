from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox, QHeaderView
# [Semana 26] Debounce (QTimer) y semáforo visual (QColor, QBrush)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor, QBrush

from views.frm_proveedor_reporte_ui import Ui_Form
from controllers.proveedor_controller import ProveedorController
from exceptions.bodega_exceptions import BodegaException


# [Semana 25] Reporte de Proveedores (Neyra): consultas con filtros multinivel
# [Semana 26] Optimizado con Debounce, botón Limpiar, ordenamiento seguro, semáforo y ficha rápida
class ProveedorReporteView(QWidget, Ui_Form):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)

        self._controlador = ProveedorController()

        # [Semana 25] Comportamiento inicial de la grilla y de la caja de búsqueda
        self._configurar_cabeceras()
        self.txt_buscar.setClearButtonEnabled(True)

        # [Semana 26] OPTIMIZACIÓN 1: temporizador Debounce (450 ms)
        self._timer_busqueda = QTimer(self)
        self._timer_busqueda.setSingleShot(True)
        self._timer_busqueda.timeout.connect(self._aplicar_filtros)

        # [Semana 25] Cada filtro dispara la consulta multinivel
        self.cbo_telefono.currentIndexChanged.connect(self._aplicar_filtros)
        self.chk_con_compras.stateChanged.connect(self._aplicar_filtros)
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
        cabecera.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)  # RUC
        cabecera.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)  # Razón social
        cabecera.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)  # Tipo
        cabecera.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)  # Teléfono
        cabecera.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)  # N.° compras

    # [Semana 26] Patrón Debounce: reinicia el reloj en cada pulsación de tecla
    def _al_escribir_busqueda(self):
        self._timer_busqueda.start(450)

    # [Semana 26] Restablece los filtros sin disparar consultas redundantes (blockSignals)
    def _limpiar_todos_los_filtros(self):
        self._timer_busqueda.stop()
        controles = (self.cbo_telefono, self.chk_con_compras, self.txt_buscar)
        for control in controles:
            control.blockSignals(True)

        self.cbo_telefono.setCurrentIndex(0)
        self.chk_con_compras.setChecked(False)
        self.txt_buscar.clear()

        for control in controles:
            control.blockSignals(False)
        # Una única consulta limpia
        self._aplicar_filtros()

    # [Semana 25] Ejecuta la consulta multinivel contra MySQL y actualiza la grilla
    def _aplicar_filtros(self):
        try:
            telefono = self.cbo_telefono.currentText()
            con_compras = self.chk_con_compras.isChecked()
            criterio = self.txt_buscar.text()

            lista_filtrada = self._controlador.filtrar_reporte(telefono, con_compras, criterio)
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
                QTableWidgetItem(str(reg['ruc'])),                             # RUC
                QTableWidgetItem(str(reg['razon_social'])),                    # Razón social
                QTableWidgetItem(str(reg['tipo'])),                            # Tipo
                QTableWidgetItem(str(reg['telefono'])),                        # Teléfono
                QTableWidgetItem(str(reg['total_compras'])),                   # N.° compras
            ]
            # [Semana 25] ID oculto en la celda 0 para la consulta dinámica al seleccionar
            celdas[0].setData(99, reg['id_proveedor'])
            apagado = (int(reg['total_compras']) == 0)

            for col_idx, item in enumerate(celdas):
                # UX defensiva: celdas de solo lectura
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                if col_idx in [0, 2, 3, 4]:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                # [Semana 26] Semáforo visual
                if apagado:
                    # Registros sin actividad: gris y en cursiva
                    item.setForeground(QBrush(QColor(140, 140, 140)))
                    fuente = item.font()
                    fuente.setItalic(True)
                    item.setFont(fuente)
                elif col_idx == 4:
                    item.setForeground(QBrush(QColor(0, 128, 0)))
                self.tbl_reporte.setItem(fila_idx, col_idx, item)

        # [Semana 26] Reactiva el ordenamiento interactivo por clic en las cabeceras
        self.tbl_reporte.setSortingEnabled(True)

    # [Semana 26] Mensaje claro sobre el resultado de la consulta
    def _actualizar_feedback_ux(self, total: int):
        if total == 0:
            self.lbl_contador.setText("No se encontraron proveedores con los filtros aplicados.")
            self.lbl_detalle.setText("Sin selección activa.")
        elif total == 1:
            self.lbl_contador.setText("Mostrando 1 proveedor encontrado.")
        else:
            self.lbl_contador.setText(f"Mostrando {total} proveedores encontrados.")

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
            datos = self._controlador.obtener_proveedor_por_id(id_registro)
            self.lbl_detalle.setText(
                f"Proveedor: {datos['razon_social']}   |   RUC: {datos['ruc']}   |   "
                f"Teléfono: {datos['telefono'] or 'sin teléfono'}"
            )
        except BodegaException as error:
            self.lbl_detalle.setText(f"No se pudo cargar el detalle: {error}")
