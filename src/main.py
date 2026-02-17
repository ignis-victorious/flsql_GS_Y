#
#  Import LIBRARIES
import flet as ft

#  Import FILES
#  ______________________
#


def main(page: ft.Page):
    #  GERNERAL INSTRUCTIONS
    page.title = "Flet SQLITE FORM"
    page.width = 1200
    page.height = 500
    page.theme_mode = ft.ThemeMode.LIGHT
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    rsm = ft.Icon(icon=ft.Icons.CLOUD_DOWNLOAD, size=55)
    #  ID
    id = ft.TextField(label="id", border_radius=ft.border_radius.all(30), filled=True, bgcolor="#F78472", icon="")
    #  NAME - ad
    adv = ft.TextField(label="name", border_radius=ft.border_radius.all(30), filled=True, bgcolor="#F78472", icon="")
    #  PASSWORD - sifre
    psw = ft.TextField(
        label="password",
        password=True,
        can_reveal_password=True,
        border_radius=ft.border_radius.all(30),
        filled=True,
        bgcolor="#F78472",
        hint_text="",
    )
    #
    shr = ft.TextField(label="sehir", border_radius=ft.border_radius.all(30), filled=True, bgcolor="#F78472", icon="")

    rw = ft.Row(
        controls=[
            #  DELETE - sil
            ft.ElevatedButton(content="delete", icon=ft.Icons.DELETE_FOREVER),
            #  DELETE - ekle
            ft.ElevatedButton(content="forword", icon=ft.Icons.ARROW_FORWARD),
            #  DELETE - güncelle
            ft.ElevatedButton(content="edit", icon=ft.Icons.DELETE),
        ],
        spacing=15,
        alignment=ft.MainAxisAlignment.CENTER,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    col = ft.Column(
        controls=[rsm, id, adv, psw, shr, rw],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20,
    )

    form = ft.Container(content=col, expand=1, bgcolor="#84E8E3")

    page.add(form)

    ft.Text(value="Hello World!", size=22, weight=ft.FontWeight.BOLD)
    page.update()  # type: ignore


ft.run(main=main)  # type: ignore
