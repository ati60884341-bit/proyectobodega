from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox, QHeaderView, QDialog
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QBrush

from views.frm_categoria_list_ui import Ui_Form
from views.categoria_form_dialog import CategoriaFormDialog
from controllers.categoria_controller import CategoriaController
from exceptions.bodega_exceptions import BodegaException, ValidacionDatosError, IntegridadReferencialError


# [Semana 20] Vista MAESTRO del catálogo de Categorías (Soto)
class CategoriaListView(QWidget, Ui_Form):

    def __init__(self, padre=None):
        super().__init__(padre)
        self.setupUi(self)

        self._controlador = CategoriaController()
        self._configurar_cabeceras_tabla()
        # [Semana 20] «X» para limpiar la caja de búsqueda
        self.txt_buscar.setClearButtonEnabled(True)

        # [Semana 20] Conexiones del buscador reactivo
        self.btn_buscar.clicked.connect(self._cargar_grilla)
        self.txt_buscar.returnPressed.connect(self._cargar_grilla)
        self.txt_buscar.textChanged.connect(self._al_cambiar_texto_busqueda)

        # [Semana 21-23] Botones de mantenimiento: Nuevo, Editar, Eliminar
        self.btn_nuevo.clicked.connect(self._al_hacer_clic_nuevo)
        self.btn_editar.clicked.connect(self._al_hacer_clic_editar)
        self.btn_eliminar.clicked.connect(self._al_hacer_clic_eliminar)
        # [Semana 22] Doble clic en una fila = Editar
        self.tbl_categorias.itemDoubleClicked.connect(lambda _: self._al_hacer_clic_editar())

        # [Semana 20] Cargar los datos al abrir la ventana
        self._cargar_grilla()

    # [Semana 20] Ancho de columnas: las de texto largo se estiran, el resto se ajusta al contenido
    def _configurar_cabeceras_tabla(self):
        cabecera = self.tbl_categorias.horizontalHeader()
        cabecera.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)  # Categoría
        cabecera.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)  # N.° productos

    # ---------------------------------------------------------------
    # [Semana 20] Acción 1: mostrar la grilla y buscar
    # ---------------------------------------------------------------
    def _cargar_grilla(self):
        try:
            lista = self._controlador.listar_categorias(self.txt_buscar.text())
            self._renderizar_tabla(lista)
        except BodegaException as ex:
            QMessageBox.critical(self, "Error", str(ex))

    def _al_cambiar_texto_busqueda(self, texto: str):
        # [Semana 20] Si se borra todo el texto (o se pulsa la «X»), vuelve el listado completo
        if not texto.strip():
            self._cargar_grilla()

    def _renderizar_tabla(self, lista):
        self.tbl_categorias.setRowCount(0)
        for fila_idx, reg in enumerate(lista):
            self.tbl_categorias.insertRow(fila_idx)
            celdas = [
                QTableWidgetItem(str(reg['nombre'])),                      # Categoría
                QTableWidgetItem(str(reg['total_productos'])),             # N.° productos
            ]
            # [Semana 20] ¡Magia arquitectónica!: el ID real se oculta en la memoria de la celda 0
            celdas[0].setData(99, reg['id_categoria'])

            for col_idx, item in enumerate(celdas):
                # [Semana 20] Proteger celdas contra escritura manual
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                if col_idx in [1]:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)

            for col_idx, item in enumerate(celdas):
                self.tbl_categorias.setItem(fila_idx, col_idx, item)

        self.label_conteo.setText(f"Se muestran los últimos ({len(lista)}) registros (Top 20)")

    # ---------------------------------------------------------------
    # [Semana 21] Acción 2: Nuevo registro
    # ---------------------------------------------------------------
    def _al_hacer_clic_nuevo(self):
        modal = CategoriaFormDialog(parent=self)
        if modal.exec() == QDialog.DialogCode.Accepted:
            self._cargar_grilla()                # si se guardó con éxito, recarga la tabla

    # ---------------------------------------------------------------
    # [Semana 22] Acción 4: Editar (principio DRY: el mismo formulario)
    # ---------------------------------------------------------------
    def _al_hacer_clic_editar(self):
        fila_actual = self.tbl_categorias.currentRow()
        if fila_actual < 0:
            QMessageBox.warning(self, "Selección Requerida", "Seleccione un registro de la lista para editar.")
            return
        # [Semana 22] Rescate del ID oculto almacenado en la celda 0
        id_registro = self.tbl_categorias.item(fila_actual, 0).data(99)
        modal_edicion = CategoriaFormDialog(parent=self, id_categoria_editar=id_registro)
        if modal_edicion.exec() == QDialog.DialogCode.Accepted:
            self._cargar_grilla()

    # ---------------------------------------------------------------
    # [Semana 23] Acción 5: Eliminar (UX defensiva)
    # ---------------------------------------------------------------
    def _al_hacer_clic_eliminar(self):
        fila = self.tbl_categorias.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Selección Requerida", "Seleccione un registro de la lista para eliminar.")
            return

        id_oculto = self.tbl_categorias.item(fila, 0).data(99)
        descripcion = self.tbl_categorias.item(fila, 0).text()

        # [Semana 23] Confirmación explícita con el botón por defecto en 'No'
        respuesta = QMessageBox.question(
            self,
            "Confirmar Eliminación",
            f"¿Está seguro de eliminar el registro:\n\n{descripcion}?\n\nEsta acción no se puede deshacer.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if respuesta == QMessageBox.StandardButton.Yes:
            try:
                # [Semana 23] Borrado físico: falla si otra tabla usa este registro (1451)
                self._controlador.eliminar_categoria(id_oculto)
                QMessageBox.information(self, "Eliminación Confirmada", "El registro fue eliminado del sistema.")
                self._cargar_grilla()
            except IntegridadReferencialError as err:
                QMessageBox.warning(self, "No se puede eliminar", str(err))
            except ValidacionDatosError as adv:
                QMessageBox.warning(self, "Operación No Permitida", str(adv))
            except BodegaException as err:
                QMessageBox.critical(self, "Error de Integridad", str(err))
