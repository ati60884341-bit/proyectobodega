from PySide6.QtWidgets import QWidget, QVBoxLayout, QMessageBox
from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter, QColor
from PySide6.QtCharts import (
    QChart, QChartView, QPieSeries,
    QBarSeries, QBarSet, QBarCategoryAxis, QValueAxis
)
from views.frm_dashboard_ui import Ui_Form
from controllers.producto_controller import ProductoController
from controllers.categoria_controller import CategoriaController
from exceptions.bodega_exceptions import BodegaException
from views.producto_form_dialog import ProductoFormDialog


# [Semana 27] Tablero Gerencial de Inventario: KPIs + gráficos dinámicos (QtCharts) + integración TX
# POO: herencia múltiple (QWidget + Ui_Form), encapsulamiento (atributos con _) y
# composición (reutiliza ProductoFormDialog, el formulario transaccional de la Semana 21).
class DashboardView(QWidget, Ui_Form):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)

        # [Semana 27] Controladores (la Vista nunca llama directo al Modelo)
        self._controlador_prod = ProductoController()
        self._controlador_cat = CategoriaController()

        # [Semana 27] Visores donde Python dibuja los gráficos dentro de los QFrame vacíos
        self._vista_pastel = self._crear_visor_grafico(self.frame_grafico_estado)
        self._vista_barras = self._crear_visor_grafico(self.frame_grafico_categorias)

        # [Semana 27] Filtro de categorías sincronizado desde MySQL
        self._cargar_combo_categorias()

        # [Semana 27] Cada cambio de filtro recalcula tarjetas y gráficos al instante
        self.cbo_categoria.currentIndexChanged.connect(self._actualizar_tablero)
        self.cbo_rango_precio.currentIndexChanged.connect(self._actualizar_tablero)
        self.chk_stock_bajo.stateChanged.connect(self._actualizar_tablero)
        # [Semana 27] Integración transaccional en vivo
        self.btn_nuevo_tx.clicked.connect(self._abrir_registro_transaccional)

        self._actualizar_tablero()

    # [Semana 27] Inserta un QChartView dentro del contenedor diseñado en Qt Designer
    def _crear_visor_grafico(self, contenedor_frame) -> QChartView:
        if contenedor_frame.layout() is None:
            layout = QVBoxLayout(contenedor_frame)
            layout.setContentsMargins(4, 4, 4, 4)
        visor = QChartView()
        visor.setRenderHint(QPainter.RenderHint.Antialiasing)
        contenedor_frame.layout().addWidget(visor)
        return visor

    # [Semana 27] Llena el combo de categorías conservando la opción elegida
    def _cargar_combo_categorias(self):
        try:
            self.cbo_categoria.blockSignals(True)
            categoria_previa = self.cbo_categoria.currentData()

            categorias = self._controlador_cat.listar_categorias()
            self.cbo_categoria.clear()
            self.cbo_categoria.addItem("-- Todas las Categorías --", 0)
            for c in categorias:
                self.cbo_categoria.addItem(c['nombre'], c['id_categoria'])

            if categoria_previa is not None:
                indice = self.cbo_categoria.findData(categoria_previa)
                if indice >= 0:
                    self.cbo_categoria.setCurrentIndex(indice)

            self.cbo_categoria.blockSignals(False)
        except BodegaException as error:
            QMessageBox.critical(self, "Error de Sincronización", f"No se pudo cargar categorías: {error}")

    # [Semana 27] Lee los filtros, pide los datos agregados y refresca KPIs y gráficos
    def _actualizar_tablero(self):
        try:
            categoria_id = self.cbo_categoria.currentData()
            if categoria_id is None:
                categoria_id = 0
            rango_precio = self.cbo_rango_precio.currentText()
            solo_stock_bajo = self.chk_stock_bajo.isChecked()

            datos = self._controlador_prod.obtener_estadisticas_dashboard(categoria_id, rango_precio, solo_stock_bajo)
            por_categoria = self._controlador_prod.obtener_productos_por_categoria(categoria_id, rango_precio, solo_stock_bajo)

            total = int(datos.get("total_productos", 0))
            normal = int(datos.get("total_stock_normal", 0))
            bajo = int(datos.get("total_stock_bajo", 0))
            valor = float(datos.get("valor_inventario", 0))

            # [Semana 27] Tarjetas KPI (verde = normal, rojo = alerta de reposición)
            self.lbl_kpi_total.setText(str(total))
            self.lbl_kpi_normal.setText(str(normal))
            self.lbl_kpi_bajo.setText(str(bajo))
            self.lbl_kpi_valor.setText(f"{valor:,.2f}")
            self.lbl_kpi_normal.setStyleSheet("color: #2E7D32;")
            self.lbl_kpi_bajo.setStyleSheet("color: #C62828;" if bajo > 0 else "color: #9E9E9E;")

            self._dibujar_grafico_pastel(normal, bajo, total)
            self._dibujar_grafico_barras(por_categoria)
        except BodegaException as error:
            QMessageBox.critical(self, "Error en Tablero", str(error))

    # [Semana 27] Gráfico circular: porcentaje de productos con stock normal vs stock bajo
    def _dibujar_grafico_pastel(self, normal: int, bajo: int, total: int):
        serie = QPieSeries()
        divisor = total if total > 0 else 1
        pct_normal = round((normal / divisor) * 100, 1)
        pct_bajo = round((bajo / divisor) * 100, 1)

        if normal > 0:
            porcion_normal = serie.append(f"Normal: {normal} ({pct_normal}%)", normal)
            porcion_normal.setBrush(QColor("#2E7D32"))
            porcion_normal.setLabelVisible(True)

        if bajo > 0:
            porcion_bajo = serie.append(f"Bajo: {bajo} ({pct_bajo}%)", bajo)
            porcion_bajo.setBrush(QColor("#C62828"))
            porcion_bajo.setLabelVisible(True)

        if total == 0:
            porcion_vacia = serie.append("Sin datos (0%)", 1)
            porcion_vacia.setBrush(QColor("#E0E0E0"))
            porcion_vacia.setLabelVisible(True)

        grafico = QChart()
        grafico.addSeries(serie)
        grafico.setTitle("Estado del Stock (%)")
        grafico.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)
        grafico.legend().setAlignment(Qt.AlignmentFlag.AlignBottom)
        self._vista_pastel.setChart(grafico)

    # [Semana 27] Barras agrupadas: por cada categoría, productos con stock normal y con stock bajo
    def _dibujar_grafico_barras(self, por_categoria: list):
        conjunto_normal = QBarSet("Stock normal")
        conjunto_normal.setColor(QColor("#2E7D32"))
        conjunto_bajo = QBarSet("Stock bajo")
        conjunto_bajo.setColor(QColor("#C62828"))

        nombres = []
        maximo = 1
        for fila in por_categoria:
            nombres.append(fila['categoria'])
            conjunto_normal.append(int(fila['stock_normal']))
            conjunto_bajo.append(int(fila['stock_bajo']))
            maximo = max(maximo, int(fila['stock_normal']), int(fila['stock_bajo']))

        serie = QBarSeries()
        serie.append(conjunto_normal)
        serie.append(conjunto_bajo)
        serie.setLabelsVisible(True)

        grafico = QChart()
        grafico.addSeries(serie)
        grafico.setTitle("Productos por Categoría")
        grafico.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)

        eje_x = QBarCategoryAxis()
        eje_x.append(nombres if nombres else ["Sin datos"])
        grafico.addAxis(eje_x, Qt.AlignmentFlag.AlignBottom)
        serie.attachAxis(eje_x)

        eje_y = QValueAxis()
        eje_y.setLabelFormat("%d")
        eje_y.setRange(0, maximo + 1)
        eje_y.setTickCount(maximo + 2)        # una marca por cada número entero
        grafico.addAxis(eje_y, Qt.AlignmentFlag.AlignLeft)
        serie.attachAxis(eje_y)

        grafico.legend().setAlignment(Qt.AlignmentFlag.AlignBottom)
        self._vista_barras.setChart(grafico)

    # [Semana 27] Composición: reutiliza el formulario transaccional y refresca el tablero al cerrar
    def _abrir_registro_transaccional(self):
        dialogo = ProductoFormDialog(self)
        dialogo.exec()
        self._cargar_combo_categorias()
        self._actualizar_tablero()
