import flet as ft
import base64
import os


def login_view(page: ft.Page):

    def cargar_imagen(path):
        if not os.path.exists(path):
            return None
        try:
            with open(path, "rb") as f:
                return base64.b64encode(f.read()).decode()
        except Exception:
            return None

    img_b64 = cargar_imagen("assets/imagenes/mascota.png")

    

    mensaje = ft.Text()

    def login(e):
        if usuario.value == "admin" and contrasena.value == "123":
            page.session.set("auth", True)
            page.go("/home")
        else:
            mensaje.value = "Credenciales incorrectas"
            mensaje.color = ft.Colors.RED
            page.update()

    col_izq = ft.Column(
    alignment=ft.MainAxisAlignment.CENTER,
    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    spacing=20,
    controls=[
        ft.Image(
            src_base64=img_b64,
            width=280,
        ) if img_b64 else ft.Text("No se encontró imagen"),

        ft.Container(
            margin=ft.margin.only(top=20),
            content=ft.Column(
                spacing=12,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text(
                        "OSINERGMIN APP",
                        size=36,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.BLUE_900,
                        font_family="Alexandria"
                    ),
                    ft.Text(
                        "Sistema de registro y seguimiento de inspecciones en campo. "
                        "Capture ubicación, evidencias fotográficas y observaciones en tiempo real.",
                        size=16,
                        color=ft.Colors.GREY_700,
                        text_align=ft.TextAlign.JUSTIFY,
                        width=450,
                    ),
                ],
            )
        ),
    ],
)
    usuario = ft.TextField(
        hint_text="Usuario",
        expand=True,
        bgcolor="#f2f3f2",
        border_color=ft.Colors.TRANSPARENT,
        border_radius=15,
    )

    contrasena = ft.TextField(
        hint_text="Contraseña",
        password=True,
        can_reveal_password=True,
        expand=True,
        bgcolor="#f2f3f2",
        border_color=ft.Colors.TRANSPARENT,
        border_radius=15,
    )

    login_form = ft.Column(
        spacing=15,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            usuario,
            contrasena,
            ft.Container(
                width=float("inf"),
                border_radius=12,
                content=ft.ElevatedButton(
                    "Ingresar",
                    on_click=login,
                    bgcolor="#1f3aa3",
                    style=ft.ButtonStyle(color=ft.Colors.WHITE),
                ),
            ),
            mensaje,
        ],
    )

    login_card = ft.Container(
        width=float("inf"),
        padding=25,
        border_radius=12,
        bgcolor=ft.Colors.WHITE,
        content=login_form,
    )

    login_wrapper = ft.Container(
        width=550,
        content=login_card,
    )

    col_der = ft.Column(
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20,
        controls=[
            ft.Text(
                "Iniciar Sesión",
                size=30,
                weight=ft.FontWeight.BOLD,
                color=ft.Colors.BLUE_900,
                text_align=ft.TextAlign.CENTER,
            ),
            login_wrapper,
        ],
    )

    return ft.Container(
        expand=True,
        content=ft.ResponsiveRow(
            controls=[
                ft.Container(
                    content=col_izq,
                    col={"xs": 12, "md": 6},
                    expand=True,
                    padding=ft.Padding(left=0, top=30, right=0, bottom=30),
                ),
                ft.Container(
                    content=col_der,
                    col={"xs": 12, "md": 6},
                    expand=True,
                    padding=ft.Padding(left=0, top=40, right=0, bottom=0),
                ),
            ],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
            run_spacing=20,
        ),
    )
