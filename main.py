import asyncio
import flet as ft
from azure_api import classify_image
from pathlib import Path

# Sivun asetukset
def main(page: ft.Page):
    page.title = "Käsipainon lukkotarkistus"
    page.bgcolor = "#000000"
    page.window.width = 600
    page.window.height = 750
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 25
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window.icon = str(
        Path(__file__).resolve().parent / "app_icon.ico"
    )

    # Tiedostonvalitsin
    file_picker = ft.FilePicker()

    # Kuvan valinta ja tunnistus   
    async def select_image(e):
        files = await file_picker.pick_files(
            allow_multiple=False,
            file_type=ft.FilePickerFileType.IMAGE
        )

        if files:
            selected_path = files[0].path

            preview_container.bgcolor = None
            preview_container.content = ft.Image(
                src=selected_path,
                width=350,
                height=300,
                fit=ft.BoxFit.CONTAIN
            )

            progress_ring.visible = True
            result.value = "Kuvaa tunnistetaan..."
            page.update()

            try:
                # API-kutsu suoritetaan erillisessä säikeessä,
                # jotta sovellus ei jäädy tulosten odottelun ajaksi. 
                predictions = await asyncio.to_thread(
                    classify_image,
                    selected_path
                )

                # Tuloksien järjestys todennäköisyyksien mukaan
                prediction_list = predictions["predictions"]
                prediction_list.sort(
                    key=lambda x: x["probability"],
                    reverse=True
                )

                # Tulokset tekstiksi
                output = "Tunnistuksen tulokset:\n"
                best_prediction = prediction_list[0]

                for prediction in prediction_list:
                    if prediction["tagName"] == "locks":
                        name = "Lukot"
                    else:
                        name = "Ei lukkoja"

                    probability = prediction["probability"] * 100
                    output += f"{name}: {probability:.2f} %\n"
                
                # Lopullisen arvion muodostus todennäköisimmän tuloksen perusteella
                if best_prediction["tagName"] == "locks":
                    output += (
                        f"\nArvio: Käsipainossa on lukot paikallaan "
                        f"{best_prediction['probability'] * 100:.2f} % todennäköisyydellä."
                    )
                else:
                    output += (
                        f"\nArvio: Käsipainossa ei ole lukkoja "
                        f"{best_prediction['probability'] * 100:.2f} % todennäköisyydellä."
                    )

                result.value = output

            # Virheen nosto tarvittaessa
            except Exception as error:
                result.value = f"Tunnistuksessa tapahtui virhe:\n{error}"

            finally:
                progress_ring.visible = False

        else:
            result.value = "Kuvan valinta peruutettiin."

        page.update()
    

    # Otsikko
    title = ft.Text(
        "Käsipainon lukkotarkistus",
        size=32,
        weight=ft.FontWeight.BOLD,
        color="#00E9DD"
    )

    # Ohje
    description = ft.Text(
        "Valitse käsipainon kuva ja tarkista, onko siinä lukot paikallaan.",
        size=16,
    )

    # Jakoviiva
    divider = ft.Divider(
        color="#00C1B7"   
    )

    # Kuvakontti
    preview_container = ft.Container(
        width=300,
        height=300,
        bgcolor="#343434",
        border_radius=12,
        alignment=ft.Alignment.CENTER,
        content=ft.Image(
            src=str(Path(__file__).resolve().parent / "app_icon.png"),
            width=300,
            height=300,
            fit=ft.BoxFit.CONTAIN
        )
    )

    # Valitse kuva -nappi
    select_button = ft.Button(
        "Valitse kuva",
        icon=ft.Icons.IMAGE,
        on_click=select_image,
        style=ft.ButtonStyle(
            text_style=ft.TextStyle(size=18),
            padding=20
        )
    )

    # Latausympyrä
    progress_ring = ft.ProgressRing(
        visible=False,
        color="#00E9DD",
        margin=ft.Margin(top=12)
    )

    # Tulokset
    result = ft.Text(
        "",
        size=18,
        text_align=ft.TextAlign.CENTER,
        color="#A3FFFA"
    )

    # Sivun asettelu
    page.add(
        title,
        description,
        divider,
        preview_container,
        divider,
        select_button,
        progress_ring,
        result
    )

# Käynnistys
ft.run(main)
