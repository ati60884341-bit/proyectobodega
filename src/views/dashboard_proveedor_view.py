from PySide6.QtWidgets import QWidget, QVBoxLayout, QMessageBox
from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter, QColor
from PySide6.QtCharts import (
    QChart, QChartView, QPieSeries,
    QBarSeries, QBarSet, QBarCategoryAxis, QValueAxis
)
from views.frm_dashboard_proveedor_ui import Ui_Form
from controllers.proveedor_controller import ProveedorController
from exceptions.bodega_exceptions import BodegaException
from views.proveedor_form_dialog import ProveedorFormDialog


# [Semana 27] Tablero Gerencial de Proveedores (Neyra): KPIs + gráficos dinámicos (QtCharts) + integración TX
# POO: herencia múltiple (QWidget + Ui_Form), encapsulamiento (atributos con _) y
# composición (reutiliza ProveedorFormDialog, el formulario transaccional de la Semana 21).
class DashboardProveedorView(QWidget, Ui_Form):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)

        # [Semana 27] La Vista nunca llama al Modelo: siempre pasa por el Controlador
        self._controlador = ProveedorController()

        # [Semana 27] Visores donde Python dibuja los gráficos dentro de los QGroupBox vacíos
        self._vista_pastel = self._crear_visor_grafico(self.frame_grafico_estado)
        self._vista_barras = self._crear_visor_grafico(self.frame_grafico_barras)

        # [Semana 27] Cada cambio de filtro recalcula tarjetas y gráficos al instante
        self.cbo_tipo.currentIndexChanged.connect(self._actualizar_tablero)
        self.cbo_telefono.currentIndexChanged.connect(self._actualizar_tablero)
        self.chk_con_compras.stateChanged.connect(self._actualizar_tablero)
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

    # [Semana 27] Lee los filtros, pide la fila de totales y refresca KPIs y gráficos
    def _actualizar_tablero(self):
        try:
            tipo = self.cbo_tipo.currentText()
            telefono = self.cbo_telefono.currentText()
            con_compras = self.chk_con_compras.isChecked()
            datos = self._controlador.obtener_estadisticas_dashboard(tipo, telefono, con_compras)

            # [Semana 27] Tarjetas KPI
            self.lbl_kpi_total.setText(str(int(datos.get('total_proveedores', 0))))
            self.lbl_kpi_total.setStyleSheet("color: #333333;")
            self.lbl_kpi_con_compras.setText(str(int(datos.get('total_con_compras', 0))))
            self.lbl_kpi_con_compras.setStyleSheet("color: #2E7D32;")
            self.lbl_kpi_sin_compras.setText(str(int(datos.get('total_sin_compras', 0))))
            self.lbl_kpi_sin_compras.setStyleSheet("color: #9E9E9E;")

            self._dibujar_grafico_pastel(datos)
            self._dibujar_grafico_barras(datos)
        except BodegaException as error:
            QMessageBox.critical(self, "Error en Tablero", str(error))

    # [Semana 27] Gráfico circular con porcentajes
    def _dibujar_grafico_pastel(self, datos: dict):
        serie = QPieSeries()
        total = int(datos.get('total_proveedores', 0))
        divisor = total if total > 0 else 1

        valor = int(datos.get('total_con_compras', 0))
        if valor > 0:
            porcion = serie.append(f"Con compras: {valor} ({round(valor / divisor * 100, 1)}%)", valor)
            porcion.setBrush(QColor("#2E7D32"))
            porcion.setLabelVisible(True)
        valor = int(datos.get('total_sin_compras', 0))
        if valor > 0:
            porcion = serie.append(f"Sin compras: {valor} ({round(valor / divisor * 100, 1)}%)", valor)
            porcion.setBrush(QColor("#9E9E9E"))
            porcion.setLabelVisible(True)

        if total == 0:
            porcion_vacia = serie.append("Sin datos (0%)", 1)
            porcion_vacia.setBrush(QColor("#E0E0E0"))
            porcion_vacia.setLabelVisible(True)

        grafico = QChart()
        grafico.addSeries(serie)
        grafico.setTitle("Proveedores con Compras (%)")
        grafico.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)
        grafico.legend().setAlignment(Qt.AlignmentFlag.AlignBottom)
        self._vista_pastel.setChart(grafico)

    # [Semana 27] Gráfico de barras con categorías fijas (igual a la separata)
    def _dibujar_grafico_barras(self, datos: dict):
        valores = [int(datos.get('tipo_empresa', 0)), int(datos.get('tipo_persona', 0))]
        conjunto = QBarSet("Proveedores por Tipo")
        conjunto.setColor(QColor("#1565C0"))
        conjunto.append(valores)

        serie = QBarSeries()
        serie.append(conjunto)
        serie.setLabelsVisible(True)

        grafico = QChart()
        grafico.addSeries(serie)
        grafico.setTitle("Proveedores por Tipo")
        grafico.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)

        eje_x = QBarCategoryAxis()
        eje_x.append(["Empresa (RUC 20)", "Persona natural (RUC 10)"])
        grafico.addAxis(eje_x, Qt.AlignmentFlag.AlignBottom)
        serie.attachAxis(eje_x)

        maximo = max(valores + [1])
        eje_y = QValueAxis()
        eje_y.setLabelFormat("%d")
        eje_y.setRange(0, maximo + 1)
        eje_y.setTickCount(maximo + 2)        # una marca por cada número entero
        grafico.addAxis(eje_y, Qt.AlignmentFlag.AlignLeft)
        serie.attachAxis(eje_y)

        grafico.legend().setVisible(False)
        self._vista_barras.setChart(grafico)

    # [Semana 27] Composición: reutiliza el formulario transaccional y refresca el tablero al cerrar
    def _abrir_registro_transaccional(self):
        dialogo = ProveedorFormDialog(self)
        dialogo.exec()
        self._actualizar_tablero()
