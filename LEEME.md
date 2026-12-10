# Bodega D&T — Sistema de Gestión Comercial y Control de Abastecimiento
PySide6 + MySQL · MVC + DAO · modelo `rioja-biblioteca`. Cada bloque lleva su comentario `# [Semana N]`.

## Cómo ejecutar
1. MySQL Workbench: abra `sql/procedimientos_bodega.sql` y ejecútelo completo (rayo ⚡). Es un solo script con la base, los procedimientos y los datos de prueba, cada parte marcada con su `[Semana N]`.
2. `python -m venv .venv` → `.venv\Scripts\Activate.ps1` → `pip install -r requirements.txt`
3. Copia `config.example.ini` como `config.ini` y pon tu contraseña de MySQL
4. `python src/main.py` → DNI **12345678** / **admin123** (ADMINISTRADOR) · 87654321 / caja123 (CAJERO: no ve Empleados)

## Quién presenta qué
| Integrante | S18–S23 (CRUD) | S25–S26 (Reporte) | S27 (Tablero) |
|---|---|---|---|
| Tejeda | `main_empleados.py` + login | `main_reporte_empleados.py` | `main_dashboard_empleado.py` |
| Rioja | `main_productos.py` | `main_reporte_productos.py` | `main_dashboard.py` (Inventario) |
| Soto | `main_categorias.py` | `main_reporte_categorias.py` | combo de categorías y barras del Tablero de Inventario |
| Neyra | `main_proveedores.py` | `main_reporte_proveedores.py` | `main_dashboard_proveedor.py` |
| Caicay | `main_clientes.py` | `main_reporte_clientes.py` | `main_dashboard_cliente.py` |
| Rioja + Tejeda | Módulo 5: ventas y transacciones (en proceso) | | |

## Semanas
| Semana | Qué se implementó |
|---|---|
| 18 | BCrypt (`gensalt(rounds=12)` y `checkpw`) |
| 19 | Conexión, excepciones, entidades, DAO, login modal, ventana principal con menús |
| 20 | Listar / buscar (Top 20), ID oculto `setData(99, id)` |
| 21 | Registrar en transacción con `OUT p_id_generado`, formulario modal (Nuevo) |
| 22 | `obtener_por_id`, actualizar en transacción ACID, formulario (Editar) |
| 23 | Eliminar físico → baja lógica si hay historial (1451), confirmación con "No" por defecto |
| 25 | Reportes con filtros multinivel (`sp_*_filtrar_multinivel`) — menú **Reportes** |
| 26 | Debounce 450 ms, botón Limpiar (`blockSignals`), ordenamiento seguro, semáforo, contador y ficha rápida |
| 27 | Tableros gerenciales: KPIs, pastel y barras (QtCharts) + botón TX — menú **Tableros** |
| 29 | Exportar a Excel: botón `btn_exportar` (icono `src/assets/icons/excel.png`, ToolTip) en los reportes de Empleados, Productos, Categorías, Proveedores y Clientes; `QFileDialog` + CSV `utf-8-sig` con `;`; valida tabla vacía y `PermissionError` |
| 30 | Imprimir / Guardar PDF: botón `btn_imprimir` (icono `src/assets/icons/impresora.png`, ToolTip) en los 5 reportes; documento ejecutivo HTML con `html.escape`, fecha y filtros aplicados; `QPrinter` horizontal + `QTextDocument` + `QPrintPreviewDialog`; valida grilla vacía |
| 31 | Empaquetado: `config.ini` externo, icono de la aplicación, `.\empaquetar.ps1` genera `dist\SistemaGestion\SistemaGestion.exe`; `sql/02_usuario_remoto.sql` para cliente-servidor |

Si cambias un `.ui` en Qt Designer: `pyside6-uic src/views/ui/frm_X.ui -o src/views/frm_X_ui.py`
