from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox, QHeaderView
# [Semana 26] Debounce (QTimer) y semáforo visual (QColor, QBrush)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor, QBrush

from views.frm_cliente_reporte_ui import Ui_Form
from controllers.cliente_controller import ClienteController
from exceptions.bodega_exceptions import BodegaException


# [Semana 25] Reporte de Clientes (Caicay): consultas con filtros multinivel
# [Semana 26] Optimizado con Debounce, botón Limpiar, ordenamiento seguro, semáforo y ficha rápida
class ClienteReporteView(QWidget, Ui_Form):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)

        self._controlador = ClienteController()

        # [Semana 25] Comportamiento inicial de la grilla y de la caja de búsqueda
        self._configurar_cabeceras()
        self.txt_buscar.setClearButtonEnabled(True)

        # [Semana 26] OPTIMIZACIÓN 1: temporizador Debounce (450 ms)
        self._timer_busqueda = QTimer(self)
        self._timer_busqueda.setSingleShot(True)
        self._timer_busqueda.timeout.connect(self._aplicar_filtros)

        # [Semana 25] Cada filtro dispara la consulta multinivel
        self.cbo_tipo_documento.currentIndexChanged.connect(self._aplicar_filtros)
        self.chk_activos.stateChanged.connect(self._aplicar_filtros)
        self.chk_con_deuda.stateChanged.connect(self._aplicar_filtros)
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
        cabecera.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)  # Tipo
        cabecera.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)  # Documento
        cabecera.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)  # Nombre completo
        cabecera.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)  # Límite S/
        cabecera.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)  # Deuda S/
        cabecera.setSectionResizeMode(5, QHeaderView.ResizeMode.ResizeToContents)  # Disponible S/
        cabecera.setSectionResizeMode(6, QHeaderView.ResizeMode.ResizeToContents)  # Estado

    # [Semana 26] Patrón Debounce: reinicia el reloj en cada pulsación de tecla
    def _al_escribir_busqueda(self):
        self._timer_busqueda.start(450)

    # [Semana 26] Restablece los filtros sin disparar consultas redundantes (blockSignals)
    def _limpiar_todos_los_filtros(self):
        self._timer_busqueda.stop()
        controles = (self.cbo_tipo_documento, self.chk_activos, self.chk_con_deuda, self.txt_buscar)
        for control in controles:
            control.blockSignals(True)

        self.cbo_tipo_documento.setCurrentIndex(0)
        self.chk_activos.setChecked(False)
        self.chk_con_deuda.setChecked(False)
        self.txt_buscar.clear()

        for control in controles:
            control.blockSignals(False)
        # Una única consulta limpia
        self._aplicar_filtros()

    # [Semana 25] Ejecuta la consulta multinivel contra MySQL y actualiza la grilla
    def _aplicar_filtros(self):
        try:
            tipo_documento = self.cbo_tipo_documento.currentText()
            activos = self.chk_activos.isChecked()
            con_deuda = self.chk_con_deuda.isChecked()
            criterio = self.txt_buscar.text()

            lista_filtrada = self._controlador.filtrar_reporte(tipo_documento, activos, con_deuda, criterio)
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
                QTableWidgetItem(str(reg['tipo_documento'])),                  # Tipo
                QTableWidgetItem(str(reg['numero_documento'])),                # Documento
                QTableWidgetItem(str(reg['nombre_completo'])),                 # Nombre completo
                QTableWidgetItem(f"{float(reg['limite_credito']):.2f}"),       # Límite S/
                QTableWidgetItem(f"{float(reg['saldo_deudor']):.2f}"),         # Deuda S/
                QTableWidgetItem(f"{float(reg['disponible']):.2f}"),           # Disponible S/
                QTableWidgetItem(str(reg['estado'])),                          # Estado
            ]
            # [Semana 25] ID oculto en la celda 0 para la consulta dinámica al seleccionar
            celdas[0].setData(99, reg['id_cliente'])
            apagado = (reg['estado'] == 'Inactivo')

            for col_idx, item in enumerate(celdas):
                # UX defensiva: celdas de solo lectura
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                if col_idx in [0, 1, 3, 4, 5, 6]:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                # [Semana 26] Semáforo visual
                if apagado:
                    # Registros sin actividad: gris y en cursiva
                    item.setForeground(QBrush(QColor(140, 140, 140)))
                    fuente = item.font()
                    fuente.setItalic(True)
                    item.setFont(fuente)
                elif col_idx == 6:
                    item.setForeground(QBrush(QColor(0, 128, 0)))
                if col_idx == 4 and float(reg['saldo_deudor']) > 0 and not apagado:
                    # Cliente con deuda: monto en naranja
                    item.setForeground(QBrush(QColor(230, 120, 0)))
                self.tbl_reporte.setItem(fila_idx, col_idx, item)

        # [Semana 26] Reactiva el ordenamiento interactivo por clic en las cabeceras
        self.tbl_reporte.setSortingEnabled(True)

    # [Semana 26] Mensaje claro sobre el resultado de la consulta
    def _actualizar_feedback_ux(self, total: int):
        if total == 0:
            self.lbl_contador.setText("No se encontraron clientes con los filtros aplicados.")
            self.lbl_detalle.setText("Sin selección activa.")
        elif total == 1:
            self.lbl_contador.setText("Mostrando 1 cliente encontrado.")
        else:
            self.lbl_contador.setText(f"Mostrando {total} clientes encontrados.")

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
            datos = self._controlador.obtener_cliente_por_id(id_registro)
            disponible = float(datos['limite_credito']) - float(datos['saldo_deudor'])
            self.lbl_detalle.setText(
                f"Cliente: {datos['nombre_completo']}   |   Límite: S/ {float(datos['limite_credito']):.2f}   |   "
                f"Deuda: S/ {float(datos['saldo_deudor']):.2f}   |   Disponible: S/ {disponible:.2f}"
            )
        except BodegaException as error:
            self.lbl_detalle.setText(f"No se pudo cargar el detalle: {error}")
