import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

import flet as ft
from views.login import login_view
from views.home import home_view


def main(page: ft.Page):
    page.title = "Osinergmin"
    page.theme_mode = ft.ThemeMode.LIGHT

    page.theme = ft.Theme(
        scrollbar_theme=ft.ScrollbarTheme(
            thickness=0,
            radius=0,
            thumb_visibility=False,
            track_visibility=False,
        )
    )

    page.fonts = {
        "Alexandria": "fonts/Alexandria-Bold-BF6690948c16117.ttf"
    }


    def route_change(route):
        page.views.clear()

        if page.route == "/login":
            page.views.append(
                ft.View(
                    "/login",
                    controls=[
                        login_view(page)
                    ],
                    bgcolor=ft.Colors.WHITE,
                    scroll=ft.ScrollMode.HIDDEN,
                    padding=20,
                )
            )

        elif page.route == "/home":
            page.views.append(
                ft.View(
                    "/home",
                    controls=[
                        home_view(page)
                    ],
                    bgcolor=ft.Colors.WHITE,
                    scroll=ft.ScrollMode.HIDDEN,
                    padding=20,
                )
            )

        page.update()

    page.on_route_change = route_change

    # ruta inicial
    page.go("/login")


ft.app(
    target=main,
    assets_dir="assets"
)