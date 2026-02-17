#
#  Import LIBRARIES
import sqlite3
from sqlite3 import Connection, Cursor

import flet as ft

#  Import FILES
#  ______________________
#


def main(page: ft.Page) -> None:
    #  GERNERAL INSTRUCTIONS
    page.title = "Flet SQLITE FORM"
    page.width = 1200
    page.height = 500
    page.theme_mode = ft.ThemeMode.LIGHT
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    rsm = ft.Icon(icon=ft.Icons.CLOUD_DOWNLOAD, size=55)
    #  ID
    id = ft.TextField(
        label="id",
        border_radius=30,
        filled=True,
        bgcolor="#F78472",
    )
    #  NAME - ad
    adv = ft.TextField(label="name", border_radius=30, filled=True, bgcolor="#F78472")
    #  PASSWORD - sifre
    psw = ft.TextField(
        label="password",
        password=True,
        can_reveal_password=True,
        border_radius=30,
        filled=True,
        bgcolor="#F78472",
        hint_text="",
    )
    # CITY - sehir
    shr = ft.TextField(label="city", border_radius=30, filled=True, bgcolor="#F78472")

    #  ADD - ekle
    def add(e: ft.ControlEvent) -> None:
        conn: Connection = sqlite3.connect(database="./src/deneme.db")  # vt.sqlite3.connect(database= deneme.db)
        cursor: Cursor = conn.cursor()  # im = conn.cursor()
        cursor.execute(
            "INSERT INTO person(name, password, city) VALUES (?,?,?)",
            (adv.value, psw.value, shr.value),
            # "INSERT INTO person(id, ad, sifre, sehir) VALUES (?,?,?,?)", (id.value, adv.value, psw.value, shr.value)
        )  # im.execute()
        conn.commit()  # vt.commit()
        page.update()  # type: ignore

    # DELETE - def sil(e):
    def delete(e: ft.ControlEvent) -> None:
        conn: Connection = sqlite3.connect(database="./src/deneme.db")  # vt.sqlite3.connect(database= deneme.db)
        cursor: Cursor = conn.cursor()  # im = conn.cursor()
        cursor.execute(
            "DELETE FROM person WHERE id=?",
            str(
                id.value,
            ),
        )
        conn.commit()  # vt.commit()
        page.update()  # type: ignore

    # UPDATE - def güncelle(e):
    def update(e: ft.ControlEvent) -> None:
        conn: Connection = sqlite3.connect(database="./src/deneme.db")  # vt.sqlite3.connect(database= deneme.db)
        cursor: Cursor = conn.cursor()  # im = conn.cursor()
        cursor.execute(
            "UPDATE person SET name=?, password=?, city=? WHERE id=?", (adv.value, psw.value, shr.value, id.value)
        )
        conn.commit()  # vt.commit()
        page.update()  # type: ignore

    rw = ft.Row(
        controls=[
            #  DELETE - sil
            ft.Button(content="delete", icon=ft.Icons.DELETE, on_click=delete),
            #  DELETE - ekle
            ft.Button(content="add", icon=ft.Icons.ADD, on_click=add),
            #  DELETE - güncelle
            ft.Button(content="update", icon=ft.Icons.UPDATE, on_click=update),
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
