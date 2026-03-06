import flet as ft

def main(page:ft.Page):
    page.title="Prueba1"
    page.window.min_width=900
    page.window.min_height=600

    page.window.maximized=True

    #Manejo de estilos
    estilo_texto1=ft.TextStyle(
        bgcolor="#f6e9af", #Color de fondo
        color="#a728b3",
        weight=ft.FontWeight.BOLD,
        font_family="Stencill",
        size=28
    )

    estilo_texto2=ft.TextStyle(
        bgcolor="#f6e9af", #Color de fondo
        color="#4d28b3",
        weight=ft.FontWeight.NORMAL,
        font_family="Montserrat",
        size=28
    )

    estilo_texto3=ft.TextStyle(
        bgcolor="#f6e9af", #Color de fondo
        color="#150316",
        weight=ft.FontWeight.NORMAL,
        font_family="Arial",
        size=28
    )

    #Se crean los componentes
    #Texo con aplicación de estilos
    texto1=ft.Text("Arriba", style=estilo_texto1)
    texto2=ft.Text("Medio", style=estilo_texto2)
    texto3=ft.Text("Abajo", style=estilo_texto3)
    page.add(texto1,texto2,texto3)

if __name__=="__main__":
    ft.run(main)