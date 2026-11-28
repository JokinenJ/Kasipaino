# Käsipainon lukkotarkistus

Kuvantunnistussovellus, joka tarkistaa, ovatko käsipainon lukot paikallaan. Sovelluksen käyttöliittymä on toteutettu Pythonin Flet-kirjastolla, ja kuvantunnistuksessa hyödynnetään Microsoft Azure Custom Vision -palvelun API-rajapintaa.

## Ominaisuudet

- Kuvan valinta tietokoneelta.
- Valitun kuvan esikatselu sovelluksessa.
- Kuvan lähettäminen Azure Custom Vision -palveluun tunnistettavaksi.
- Tunnistustulosten näyttäminen todennäköisyyksineen.
- Lopullinen arvio siitä, ovatko käsipainon lukot paikallaan.
- Virhetilanteiden käsittely ja latausilmaisin tunnistuksen aikana.

## Käytetyt teknologiat

- Python
- Flet – käyttöliittymän toteutus
- Microsoft Azure Custom Vision – kuvantunnistus
- Requests – API-pyynnöt
- python-dotenv – ympäristömuuttujien lataaminen
- asyncio – API-kutsun suorittaminen erillisessä säikeessä
- pathlib – tiedostopolkujen käsittely

## Projektin rakenne

```text
.
├── main.py
├── azure_api.py
├── requirements.txt
├── .env.example
├── .gitignore
├── app_icon.ico
└── app_icon.png
```

## Käyttöönotto

### 1. Kloonaa repositorio

```bash
git clone https://github.com/JokinenJ/Kasipaino.git
cd Kasipaino
```

### 2. Luo virtuaaliympäristö

```bash
python -m venv .venv
```

Aktivoi virtuaaliympäristö:

Windows:
```bash
.venv\Scripts\activate
```

### 3. Asenna riippuvuudet

```bash
pip install -r requirements.txt
```

### 4. Määritä Azure-asetukset

Sovelluksen käyttö edellyttää Azure Custom Vision -palvelussa luotua ja julkaistua kuvantunnistusmallia. Tarvitset mallin Prediction URL:n ja Prediction Keyn, jotka saat Azure Custom Vision -palvelussa julkaistun mallin asetuksista.

Luo projektin juurikansioon `.env`-tiedosto `.env.example`-tiedoston pohjalta.

Lisää tiedostoon Azure Custom Vision -palvelusta saamasi Prediction URL sekä Prediction Key:

```env
AZURE_PREDICTION_URL=oma_prediction_url
AZURE_PREDICTION_KEY=oma_prediction_key
```

Huomio: `.env`-tiedosto sisältää salaisia tunnistetietoja, eikä sitä tule julkaista GitHubissa.

### 5. Käynnistä sovellus

```bash
python main.py
```

## Azure Custom Vision

Sovellus käyttää Azure Custom Vision -palvelussa koulutettua kuvantunnistusmallia. Malli luokittelee kuvat kahteen luokkaan:

- `locks` – käsipainossa on lukot.
- `no_locks` – käsipainossa ei ole lukkoja.

Tunnistuksen tulokset palautetaan JSON-muodossa, jonka sovellus käsittelee Pythonin sanakirjana.

