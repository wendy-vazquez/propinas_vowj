import flet as ft


def main(page: ft.Page):
    page.title = "Contador de Propina 💵"
    page.window_width = 400
    page.window_height = 600
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    porcentajes = [5, 8, 10, 12, 15, 18, 20, 25]

    txt_monto = ft.TextField(label="Monto de cuenta ($)", width=250)

    slider_propina = ft.Slider(
        min=0,
        max=7,
        divisions=7,
        value=0,  # 5% por defecto
        width=250,
    )

    txt_porcentaje = ft.Text("Propina: 5%", size=16)
    txt_propina = ft.Text("Propina: $0.00", size=18, weight=ft.FontWeight.BOLD)
    txt_total = ft.Text("Total a pagar: $0.00", size=18, weight=ft.FontWeight.BOLD)


    def calcular(e):
        try:
            monto = float(txt_monto.value)
            indice = int(slider_propina.value)
            porcentaje = porcentajes[indice]

            propina = monto * (porcentaje / 100)
            total = monto + propina

            txt_porcentaje.value = f"Propina: {porcentaje}%"
            txt_propina.value = f"Propina: ${propina:.2f}"
            txt_total.value = f"Total a pagar: ${total:.2f}"

        except:
            txt_propina.value = "⚠️ Ingresa un monto válido"
            txt_total.value = ""

        page.update()

    txt_monto.on_change = calcular
    slider_propina.on_change = calcular

    card = ft.Container(
        bgcolor="white",
        padding=20,
        border_radius=20,
        content=ft.Column(
            [
                ft.Text("🧾 Contador de Propina", size=24, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                txt_monto,
                txt_porcentaje,
                slider_propina,
                ft.Divider(),
                txt_propina,
                txt_total,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )

    page.add(card)


ft.app(target=main)