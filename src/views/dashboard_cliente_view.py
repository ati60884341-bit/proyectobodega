from PySide6.QtWidgets import QWidget, QVBoxLayout, QMessageBox
from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter, QColor
from PySide6.QtCharts import (
    QChart, QChartView, QPieSeries,
    QBarSeries, QBarSet, QBarCategoryAxis, QValueAxis
)
from views.frm_dashboard_cliente_ui import Ui_Form
from controllers.cliente_controller import ClienteController
from exceptions.bodega_exceptions import BodegaException
from views.cliente_form_dialog import ClienteFormDialog


# [Semana 27] Tablero Gerencial de Clientes (Caicay): KPIs + gráficos dinámicos (QtCharts) + integración TX
# POO: herencia múltiple (QWidget + Ui_Form), encapsulamiento (atributos con _) y
# composición (reutiliza ClienteFormDialog, el formulario transaccional de la Semana 21).
class DashboardClienteView(QWidget, Ui_Form):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)

        # [Semana 27] La Vista nunca llama al Modelo: siempre pasa por el Controlador
        self._controlador = ClienteController()

        # [Semana 27] Visores donde Python dibuja los gráficos dentro de los QGroupBox vacíos
        self._vista_pastel = self._crear_visor_grafico(self.frame_grafico_estado)
        self._vista_barras = self._crear_visor_grafico(self.frame_grafico_barras)

        # [Semana 27] Cada cambio de filtro recalcula tarjetas y gráficos al instante
        self.cbo_tipo_documento.currentIndexChanged.connect(self._actualizar_tablero)
        self.chk_activos.stateChanged.connect(self._actualizar_tablero)
        self.chk_con_deuda.stateChanged.connect(self._actualizar_tablero)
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
            tipo_documento = self.cbo_tipo_documento.currentText()
            activos = self.chk_activos.isChecked()
            con_deuda = self.chk_con_deuda.isChecked()
            datos = self._controlador.obtener_estadisticas_dashboard(tipo_documento, activos, con_deuda)

            # [Semana 27] Tarjetas KPI
            self.lbl_kpi_total.setText(str(int(datos.get('total_clientes', 0))))
            self.lbl_kpi_total.setStyleSheet("color: #333333;")
            self.lbl_kpi_activos.setText(str(int(datos.get('total_activos', 0))))
            self.lbl_kpi_activos.setStyleSheet("color: #2E7D32;")
            self.lbl_kpi_inactivos.setText(str(int(datos.get('total_inactivos', 0))))
            self.lbl_kpi_inactivos.setStyleSheet("color: #9E9E9E;")
            self.lbl_kpi_deuda.setText(f"{float(datos.get('deuda_total', 0)):,.2f}")
            self.lbl_kpi_deuda.setStyleSheet("color: #E67800;")

            self._dibujar_grafico_pastel(datos)
            self._dibujar_grafico_barras(datos)
        except BodegaException as error:
            QMessageBox.critical(self, "Error en Tablero", str(error))

    # [Semana 27] Gráfico circular con porcentajes
    def _dibujar_grafico_pastel(self, datos: dict):
        serie = QPieSeries()
        total = int(datos.get('total_clientes', 0))
        divisor = total if total > 0 else 1

        valor = int(datos.get('total_activos', 0))
        if valor > 0:
            porcion = serie.append(f"Activos: {valor} ({round(valor / divisor * 100, 1)}%)", valor)
            porcion.setBrush(QColor("#2E7D32"))
            porcion.setLabelVisible(True)
        valor = int(datos.get('total_inactivos', 0))
        if valor > 0:
            porcion = serie.append(f"Inactivos: {valor} ({round(valor / divisor * 100, 1)}%)", valor)
            porcion.setBrush(QColor("#9E9E9E"))
            porcion.setLabelVisible(True)

        if total == 0:
            porcion_vacia = serie.append("Sin datos (0%)", 1)
            porcion_vacia.setBrush(QColor("#E0E0E0"))
            porcion_vacia.setLabelVisible(True)

        grafico = QChart()
        grafico.addSeries(serie)
        grafico.setTitle("Clientes Activos (%)")
        grafico.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)
        grafico.legend().setAlignment(Qt.AlignmentFlag.AlignBottom)
        self._vista_pastel.setChart(grafico)

    # [Semana 27] Gráfico de barras con categorías fijas (igual a la separata)
    def _dibujar_grafico_barras(self, datos: dict):
        valores = [int(datos.get('tipo_dni', 0)), int(datos.get('tipo_ruc', 0)), int(datos.get('tipo_ce', 0))]
        conjunto = QBarSet("Clientes por Tipo de Documento")
        conjunto.setColor(QColor("#1565C0"))
        conjunto.append(valores)

        serie = QBarSeries()
        serie.append(conjunto)
        serie.setLabelsVisible(True)

        grafico = QChart()
        grafico.addSeries(serie)
        grafico.setTitle("Clientes por Tipo de Documento")
        grafico.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)

        eje_x = QBarCategoryAxis()
        eje_x.append(["DNI", "RUC", "CE"])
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
        dialogo = ClienteFormDialog(self)
        dialogo.exec()
        self._actualizar_tablero()
