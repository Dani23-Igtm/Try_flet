import flet as ft
from datetime import datetime


def home_view(page: ft.Page):
    
    # Estados simples
    datos_codigo = {"data": None}
    ubicacion = {"data": None}
    imagen1 = {"file": None}
    imagen2 = {"file": None}
    
    def logout(e):
        page.session.set("auth", False)
        page.go("/")
    
    def buscar_codigo(e):
        codigo = codigo_input.value
        if not codigo:
            msg_busqueda.value = "Ingrese un código"
            msg_busqueda.color = ft.Colors.RED
        else:
            # Simulación de búsqueda
            datos_codigo["data"] = {
                "codigo": codigo,
                "nombre": "Producto Ejemplo",
                "precio": "S/ 150.00",
                "stock": "25 unidades"
            }
            msg_busqueda.value = f"✓ Código encontrado: {codigo}"
            msg_busqueda.color = ft.Colors.GREEN
            tabla_container.visible = True
        page.update()
    
    def obtener_gps(e):
        # Simulación de GPS
        ubicacion["data"] = {
            'lat': -12.0464,
            'lon': -77.0428,
            'timestamp': datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        }
        lat_field.value = f"{ubicacion['data']['lat']:.6f}"
        lon_field.value = f"{ubicacion['data']['lon']:.6f}"
        time_field.value = ubicacion['data']['timestamp']
        gps_status.value = "✓ Ubicación GPS capturada"
        gps_status.color = ft.Colors.GREEN
        page.update()
    
    def cargar_img1(e: ft.FilePickerResultEvent):
        if e.files:
            imagen1["file"] = e.files[0]
            img1_status.value = "✓ Imagen 1 cargada"
            img1_status.color = ft.Colors.GREEN
            page.update()
    
    def cargar_img2(e: ft.FilePickerResultEvent):
        if e.files:
            imagen2["file"] = e.files[0]
            img2_status.value = "✓ Imagen 2 cargada"
            img2_status.color = ft.Colors.GREEN
            page.update()
    
    def enviar_datos(e):
        errores = []
        if not datos_codigo["data"]:
            errores.append("Busque un código")
        if not ubicacion["data"]:
            errores.append("Capture ubicación GPS")
        if not imagen1["file"] or not imagen2["file"]:
            errores.append("Cargue ambas imágenes")
        
        if errores:
            dlg = ft.AlertDialog(
                title=ft.Text("Errores"),
                content=ft.Column([ft.Text(f"• {e}") for e in errores], tight=True),
                actions=[ft.TextButton("OK", on_click=lambda _: page.close(dlg))],
            )
            page.open(dlg)
        else:
            dlg = ft.AlertDialog(
                title=ft.Text("Éxito", color=ft.Colors.GREEN),
                content=ft.Text("Datos enviados correctamente"),
                actions=[ft.TextButton("OK", on_click=lambda _: page.close(dlg))],
            )
            page.open(dlg)
    
    # FilePickers
    picker1 = ft.FilePicker(on_result=cargar_img1)
    picker2 = ft.FilePicker(on_result=cargar_img2)
    page.overlay.extend([picker1, picker2])
    
    # Componentes
    codigo_input = ft.TextField(hint_text="P-ABC", border_radius=8)
    msg_busqueda = ft.Text()
    
    tabla_container = ft.Container(
        visible=False,
        content=ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("Detalle")),
                ft.DataColumn(ft.Text("Valor")),
            ],
            rows=[
                ft.DataRow(cells=[ft.DataCell(ft.Text("Precio")), ft.DataCell(ft.Text("S/ 150.00"))]),
                ft.DataRow(cells=[ft.DataCell(ft.Text("Stock")), ft.DataCell(ft.Text("25 unidades"))]),
            ],
        ),
    )
    
    gps_status = ft.Text("Ubicación no capturada", color=ft.Colors.GREY)
    lat_field = ft.TextField(label="Latitud", read_only=True, border_radius=8)
    lon_field = ft.TextField(label="Longitud", read_only=True, border_radius=8)
    time_field = ft.TextField(label="Fecha/Hora", read_only=True, border_radius=8)
    
    img1_status = ft.Text("No cargada", color=ft.Colors.GREY)
    img2_status = ft.Text("No cargada", color=ft.Colors.GREY)
    
    comentarios = ft.TextField(
        hint_text="Observaciones...",
        multiline=True,
        min_lines=3,
        border_radius=8,
    )
    
    # Layout
    return ft.Container(
        expand=True,
        bgcolor="#f8f9fa",
        padding=20,
        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=20,
            controls=[
                # Header
                ft.Row(
                    controls=[
                        ft.Text("Sistema de Registro Osinergmin", size=28, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                        ft.ElevatedButton("Cerrar Sesión", icon=ft.Icons.LOGOUT, on_click=logout, bgcolor=ft.Colors.RED_400, color=ft.Colors.WHITE),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                
                ft.Divider(),
                
                # Búsqueda
                ft.Container(
                    bgcolor=ft.Colors.WHITE,
                    padding=20,
                    border_radius=12,
                    content=ft.Column([
                        ft.Text("Buscar Código", size=18, weight=ft.FontWeight.BOLD),
                        codigo_input,
                        ft.ElevatedButton("BUSCAR", icon=ft.Icons.SEARCH, on_click=buscar_codigo, bgcolor="#1f3aa3", color=ft.Colors.WHITE),
                        msg_busqueda,
                        tabla_container,
                    ]),
                ),
                
                # GPS
                ft.Container(
                    bgcolor=ft.Colors.WHITE,
                    padding=20,
                    border_radius=12,
                    content=ft.Column([
                        ft.Text("Ubicación GPS", size=18, weight=ft.FontWeight.BOLD),
                        ft.ElevatedButton("Obtener GPS", icon=ft.Icons.MY_LOCATION, on_click=obtener_gps, bgcolor=ft.Colors.GREEN, color=ft.Colors.WHITE),
                        gps_status,
                        ft.Row([lat_field, lon_field]),
                        time_field,
                    ]),
                ),
                
                # Evidencias
                ft.Container(
                    bgcolor=ft.Colors.WHITE,
                    padding=20,
                    border_radius=12,
                    content=ft.Column([
                        ft.Text("Evidencias Fotográficas", size=18, weight=ft.FontWeight.BOLD),
                        ft.Row([
                            ft.Column([
                                ft.Text("Evidencia 1:"),
                                ft.ElevatedButton("Cargar Imagen 1", icon=ft.Icons.UPLOAD, on_click=lambda _: picker1.pick_files(allowed_extensions=["png","jpg","jpeg"])),
                                img1_status,
                            ], expand=True),
                            ft.Column([
                                ft.Text("Evidencia 2:"),
                                ft.ElevatedButton("Cargar Imagen 2", icon=ft.Icons.UPLOAD, on_click=lambda _: picker2.pick_files(allowed_extensions=["png","jpg","jpeg"])),
                                img2_status,
                            ], expand=True),
                        ]),
                    ]),
                ),
                
                # Comentarios
                ft.Container(
                    bgcolor=ft.Colors.WHITE,
                    padding=20,
                    border_radius=12,
                    content=ft.Column([
                        ft.Text("Comentarios", size=18, weight=ft.FontWeight.BOLD),
                        comentarios,
                    ]),
                ),
                
                # Enviar
                ft.ElevatedButton(
                    "ENVIAR DATOS",
                    icon=ft.Icons.SEND,
                    on_click=enviar_datos,
                    bgcolor=ft.Colors.GREEN,
                    color=ft.Colors.WHITE,
                    expand=True,
                ),
            ],
        ),
    )