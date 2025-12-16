import flet as ft
from datetime import datetime

def home_view(page: ft.Page):
    """Vista principal del sistema de registro."""
    
    # Referencias para controlar visibilidad
    codigo_input = ft.Ref[ft.TextField]()
    alert_success = ft.Ref[ft.Container]()
    alert_error = ft.Ref[ft.Container]()
    alert_found = ft.Ref[ft.Container]()
    detalle_container = ft.Ref[ft.Container]()
    registro_container = ft.Ref[ft.Container]()
    
    # Función de búsqueda
    def buscar_codigo(e):
        code = codigo_input.current.value.strip().upper()
        alert_success.current.visible = False
        
        if code and code.startswith('P-'):
            alert_error.current.visible = False
            alert_found.current.visible = True
            detalle_container.current.visible = True
            registro_container.current.visible = True
        elif code:
            alert_error.current.visible = True
            alert_found.current.visible = False
            detalle_container.current.visible = False
            registro_container.current.visible = False
        else:
            alert_error.current.visible = True
            alert_found.current.visible = False
            detalle_container.current.visible = False
            registro_container.current.visible = False
        
        page.update()
    
    # Función enviar datos
    def enviar_datos(e):
        if detalle_container.current.visible:
            alert_success.current.visible = True
        page.update()
    
    # --- HEADER ---
    header = ft.Container(
        bgcolor="#0056b3",
        content=ft.Row([
            ft.Text("Sistema de Registro Osinergmin",
                     bgcolor="#0056b3",
                     color=ft.Colors.WHITE,
                     size=28, 
                     weight=ft.FontWeight.BOLD,
                     font_family = "Segoe"),
            ft.ElevatedButton(
                "Cerrar Sesión",
                on_click=lambda _: page.go("/login")
            ),
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        padding=15,
        border=ft.border.only(bottom=ft.border.BorderSide(2)),
    )
    
    # --- ALERTA DE ÉXITO GLOBAL ---
    alerta_exito = ft.Container(
        ref=alert_success,
        content=ft.Text("Registro completado. ¡Datos enviados correctamente!", weight=ft.FontWeight.BOLD),
        padding=10,
        border=ft.border.all(2),
        border_radius=4,
        margin=ft.margin.only(bottom=20),
        visible=False,
    )
    
    # --- SECCIÓN BÚSQUEDA ---
    titulo_busqueda = ft.Container(
        content=ft.Column([
            ft.Text(
                "Búsqueda y Detalle del Código",
                size=18,
                weight=ft.FontWeight.BOLD,
                color="#0056b3"
            ),
            ft.Divider(thickness=2, color="#dee2e6", height=1),
        ]),
        padding=ft.padding.only(bottom=5),
        margin=ft.margin.only(bottom=20, top=10),
    )

    
    seccion_busqueda = ft.ResponsiveRow([
        # Columna búsqueda
        ft.Container(
            content=ft.Column([
                ft.Text("Código", weight=ft.FontWeight.BOLD, size=14),
                ft.TextField(
                ref=codigo_input,
                hint_text="Ej: P-ABC-123",
                height=40,
                text_size=14,
                border_radius=2,
                border_color="#dee2e6",
                focused_border_color="#007bff",
                content_padding=ft.padding.symmetric(horizontal=10, vertical=10),
            ),

                ft.ElevatedButton(
                    "BUSCAR",
                    width=float('inf'),
                    style=ft.ButtonStyle(
                        bgcolor={
                            ft.ControlState.DEFAULT: "#007bff",
                            ft.ControlState.HOVERED: "#0056b3",
                        },
                        color="white",
                        padding=ft.padding.symmetric(horizontal=20, vertical=10),
                        shape=ft.RoundedRectangleBorder(radius=4),
                        text_style=ft.TextStyle(
                            weight=ft.FontWeight.BOLD,
                            size=14,
                        ),
                        elevation=0,
                    ),
                    on_click=buscar_codigo
                ),
                ft.Container(
                    ref=alert_error,
                    content=ft.Text("No se encontró el código"),
                    padding=10,
                    border=ft.border.all(1),
                    border_radius=4,
                    visible=False,
                    margin=ft.margin.only(top=10),
                ),
            ], spacing=10),
            col={"xs": 12, "md": 3},
        ),
        
        # Columna detalle
        ft.Container(
            ref=detalle_container,
            visible=False,
            content=ft.Column([
                ft.Container(
                    ref=alert_found,
                    visible=False,
                    padding=10,
                    margin=ft.margin.only(bottom=15),
                    bgcolor="#d4edda", 
                    border=ft.border.all(1, "#c3e6cb"),
                    border_radius=4,
                    content=ft.Row(
                        spacing=8,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(
                                ft.Icons.CHECK_CIRCLE,
                                color="#28a745",
                                size=20,
                            ),
                            ft.Text(
                                "Código encontrado: P-ABC-123 - Válvula de Seguridad",
                                color="#28a745",
                                weight=ft.FontWeight.BOLD,
                            ),
                        ],
                    ),
                ),
                ft.DataTable(
                    columns=[
                        ft.DataColumn(ft.Text("Detalle", weight=ft.FontWeight.BOLD)),
                        ft.DataColumn(ft.Text("Valor", weight=ft.FontWeight.BOLD)),
                    ],
                    rows=[
                        ft.DataRow(cells=[ft.DataCell(ft.Text("Precio")), ft.DataCell(ft.Text("S/ 150.00"))]),
                        ft.DataRow(cells=[ft.DataCell(ft.Text("Stock")), ft.DataCell(ft.Text("45 unidades"))]),
                        ft.DataRow(cells=[ft.DataCell(ft.Text("Categoría")), ft.DataCell(ft.Text("Equipos de Control"))]),
                        ft.DataRow(cells=[ft.DataCell(ft.Text("Proveedor")), ft.DataCell(ft.Text("Tech Solutions S.A."))]),
                    ],
                    border=ft.border.all(1),
                ),
            ]),
            col={"xs": 12, "md": 9},
        ),
    ], spacing=30)
    
    # --- SECCIÓN REGISTRO ---
    now = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    
    titulo_gps = ft.Container(
        content=ft.Text("Captura de Ubicación GPS en Tiempo Real", size=18, weight=ft.FontWeight.BOLD, color="#0056b3"),
        padding=ft.padding.only(bottom=5),
        border=ft.border.only(bottom=ft.border.BorderSide(2)),
        margin=ft.margin.only(bottom=20, top=20),
    )
    
    seccion_gps = ft.Column([
        ft.Container(
            padding=10,
            margin=ft.margin.only(bottom=15),
            bgcolor="#d4edda",
            border=ft.border.all(1, "#c3e6cb"),
            border_radius=4,
            content=ft.Text(
                "Ubicación GPS confirmada y registrada automáticamente",
                color="#28a745",
                weight=ft.FontWeight.BOLD,
            ),
        ),
        ft.ResponsiveRow([
            ft.Container(
                ft.Column([
                    ft.Text("Latitud", weight=ft.FontWeight.BOLD, size=14),
                    ft.TextField(value="-14.180000", read_only=True, height=40),
                ], spacing=5),
                col={"xs": 12, "md": 6}
            ),
            ft.Container(
                ft.Column([
                    ft.Text("Longitud", weight=ft.FontWeight.BOLD, size=14),
                    ft.TextField(value="-75.760000", read_only=True, height=40),
                ], spacing=5),
                col={"xs": 12, "md": 6}
            ),
        ]),
        ft.ResponsiveRow([
            ft.Container(
                ft.Column([
                    ft.Text("Departamento", weight=ft.FontWeight.BOLD, size=14),
                    ft.TextField(value="Ica", read_only=True, height=40),
                ], spacing=5),
                col={"xs": 12, "md": 4}
            ),
            ft.Container(
                ft.Column([
                    ft.Text("Provincia", weight=ft.FontWeight.BOLD, size=14),
                    ft.TextField(value="Ica", read_only=True, height=40),
                ], spacing=5),
                col={"xs": 12, "md": 4}
            ),
            ft.Container(
                ft.Column([
                    ft.Text("Distrito", weight=ft.FontWeight.BOLD, size=14),
                    ft.TextField(value="Sunampe", read_only=True, height=40),
                ], spacing=5),
                col={"xs": 12, "md": 4}
            ),
        ]),
        ft.ResponsiveRow([
            ft.Container(
                ft.Column([
                    ft.Text("Precisión (m)", weight=ft.FontWeight.BOLD, size=14),
                    ft.TextField(value="5.2", read_only=True, height=40),
                ], spacing=5),
                col={"xs": 12, "md": 6}
            ),
            ft.Container(
                ft.Column([
                    ft.Text("Fecha/Hora", weight=ft.FontWeight.BOLD, size=14),
                    ft.TextField(value=now, read_only=True, height=40),
                ], spacing=5),
                col={"xs": 12, "md": 6}
            ),
        ]),
        ft.ElevatedButton("Cambiar Ubicación"),
    ], spacing=15)
    
    # --- MAPA Y EVIDENCIAS ---
    titulo_mapa = ft.Container(
        content=ft.Text("Visualización en Mapa", size=18, weight=ft.FontWeight.BOLD),
        padding=ft.padding.only(bottom=5),
        border=ft.border.only(bottom=ft.border.BorderSide(2)),
        margin=ft.margin.only(bottom=20, top=20),
    )
    
    titulo_evidencias = ft.Container(
        content=ft.Text("Evidencias Fotográficas", size=18, weight=ft.FontWeight.BOLD),
        padding=ft.padding.only(bottom=5),
        border=ft.border.only(bottom=ft.border.BorderSide(2)),
        margin=ft.margin.only(bottom=20, top=20),
    )
    
    seccion_mapa_evidencias = ft.ResponsiveRow([
        # Mapa
        ft.Container(
            content=ft.Column([
                titulo_mapa,
                ft.Column([
                    ft.Text("Tipo de mapa:", weight=ft.FontWeight.BOLD, size=14),
                    ft.Dropdown(
                        options=[
                            ft.dropdown.Option("OpenStreetMap"),
                            ft.dropdown.Option("Google Maps")
                        ],
                        value="OpenStreetMap",
                        width=float('inf'),
                    )
                ], spacing=5),
                ft.Container(
                    content=ft.Column([
                        ft.Text("🗺️", size=60),
                        ft.Text("Mapa Placeholder", size=16),
                        ft.Text("Marcador en Ubicación Actual", size=12),
                        ft.Text("(Sunampe, Ica)", size=12),
                    ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                    width=float('inf'),
                    height=400,
                    border=ft.border.all(1),
                    border_radius=6,
                    alignment=ft.alignment.center,
                    margin=ft.margin.only(top=10, bottom=10),
                ),
                ft.Text("Ubicación aproximada: Sunampe, Chincha, Ica", size=12),
            ], spacing=10),
            col={"xs": 12, "md": 8},
        ),
        
        # Evidencias
        ft.Container(
            content=ft.Column([
                titulo_evidencias,
                # Evidencia 1
                ft.Column([
                    ft.Text("Evidencia Inicial:", weight=ft.FontWeight.BOLD, size=14),
                    ft.Container(
                        content=ft.Column([
                            ft.Text("📁", size=40),
                            ft.Text("Arrastra o haz click"),
                            ft.Text("para subir", size=12),
                        ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        padding=20,
                        border=ft.border.all(2),
                        border_radius=4,
                    ),
                    ft.Container(
                        content=ft.Text("Imagen 1 Cargada"),
                        padding=10,
                        border=ft.border.all(1),
                        border_radius=4,
                        margin=ft.margin.only(top=5),
                    ),
                ], spacing=5),
                
                # Evidencia 2
                ft.Column([
                    ft.Text("Evidencia Final:", weight=ft.FontWeight.BOLD, size=14),
                    ft.Container(
                        content=ft.Column([
                            ft.Text("📁", size=40),
                            ft.Text("Arrastra o haz click"),
                            ft.Text("para subir", size=12),
                        ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        padding=20,
                        border=ft.border.all(2),
                        border_radius=4,
                    ),
                    ft.Container(
                        content=ft.Text("Imagen 2 Cargada"),
                        padding=10,
                        border=ft.border.all(1),
                        border_radius=4,
                        margin=ft.margin.only(top=5),
                    ),
                ], spacing=5),
            ], spacing=20),
            col={"xs": 12, "md": 4},
        ),
    ], spacing=30)
    
    # --- COMENTARIOS ---
    titulo_comentarios = ft.Container(
        content=ft.Text("Comentarios Adicionales", size=18, weight=ft.FontWeight.BOLD),
        padding=ft.padding.only(bottom=5),
        border=ft.border.only(bottom=ft.border.BorderSide(2)),
        margin=ft.margin.only(bottom=20, top=20),
    )
    
    seccion_comentarios = ft.Column([
        ft.Text("Observaciones:", weight=ft.FontWeight.BOLD, size=14),
        ft.TextField(
            hint_text="Observaciones del registro...",
            multiline=True,
            min_lines=4,
            max_lines=4,
        ),
    ], spacing=5)
    
    # --- ACCIONES FINALES ---
    titulo_reporte = ft.Container(
        content=ft.Text("Generación de Reporte", size=18, weight=ft.FontWeight.BOLD),
        padding=ft.padding.only(bottom=5),
        border=ft.border.only(bottom=ft.border.BorderSide(2)),
        margin=ft.margin.only(bottom=20, top=20),
    )
    
    titulo_envio = ft.Container(
        content=ft.Text("Envío Final", size=18, weight=ft.FontWeight.BOLD),
        padding=ft.padding.only(bottom=5),
        border=ft.border.only(bottom=ft.border.BorderSide(2)),
        margin=ft.margin.only(bottom=20, top=20),
    )
    
    seccion_acciones = ft.Row([
        ft.Container(
            content=ft.Column([
                titulo_reporte,
                ft.ElevatedButton("GENERAR PDF", width=float('inf')),
                ft.ElevatedButton("DESCARGAR PDF", width=float('inf')),
                
                titulo_envio,
                ft.ElevatedButton(
                    "ENVIAR DATOS",
                    width=float('inf'),
                    on_click=enviar_datos
                ),
            ], spacing=15),
            width=400,
        )
    ], alignment=ft.MainAxisAlignment.CENTER)
    
    # --- CONTENEDOR REGISTRO (inicialmente oculto) ---
    seccion_registro = ft.Container(
        ref=registro_container,
        visible=False,
        content=ft.Column([
            ft.Divider(height=30),
            titulo_gps,
            seccion_gps,
            ft.Divider(height=30),
            seccion_mapa_evidencias,
            ft.Divider(height=30),
            titulo_comentarios,
            seccion_comentarios,
            ft.Divider(height=30),
            seccion_acciones,
        ], spacing=0),
    )
    
    # --- CONTENIDO PRINCIPAL ---
    contenido = ft.Column([
        alerta_exito,
        titulo_busqueda,
        seccion_busqueda,
        seccion_registro,
    ], spacing=0, scroll=ft.ScrollMode.AUTO)
    
    # --- RETORNO ---
    return ft.Container(
        bgcolor="#f8f9fa",
        content=ft.Column([
            header,
            ft.Container(
                content=contenido,
                expand=True,
                padding=ft.padding.only(top=10, bottom=10, left=15, right=15),
                border_radius=8,
                bgcolor = ft.Colors.WHITE,
                margin=ft.margin.only(top=30, bottom=30, left=30, right=30),
            ),
        ], spacing=0, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
        expand=True,
    )