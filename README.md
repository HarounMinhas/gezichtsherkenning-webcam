# Gezichtsherkenning Webcam

Python applicatie voor real-time gezichtsherkenning en tracking via webcam met behulp van OpenCV.

## Functionaliteit

Deze applicatie detecteert gezichten via de webcam en markeert deze met een gele vierkante omlijning. De tracker volgt het gezicht in real-time en probeert ook de volgende gezichtskenmerken te detecteren:

- Ogen
- Neus
- Mond

De status van de detectie wordt onderaan het videobeeld weergegeven.

## Vereisten

- Python 3.8 of hoger
- Werkende webcam
- Besturingssysteem: Windows, macOS of Linux

## Installatie

### Stap 1: Repository klonen

```bash
git clone https://github.com/HarounMinhas/gezichtsherkenning-webcam.git
cd gezichtsherkenning-webcam
```

### Stap 2: Virtuele omgeving aanmaken (optioneel maar aanbevolen)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Stap 3: Afhankelijkheden installeren

```bash
pip install -r requirements.txt
```

## Gebruik

### Applicatie starten

```bash
python gezichtsherkenning.py
```

### Bediening

- De applicatie opent automatisch een venster met de webcam feed
- Gezichten worden automatisch gedetecteerd en gevolgd
- De gele vierkante omlijning markeert het gedetecteerde gezicht
- Kleine gele stippen markeren de ogen, neus en mond indien gedetecteerd
- Onderaan het scherm wordt de detectiestatus weergegeven
- Druk op de **Q** toets om de applicatie af te sluiten

## Technische Details

### Architectuur

De applicatie is gestructureerd volgens object-georienteerde principes:

- **GezichtsTracker klasse**: Hoofdklasse die alle functionaliteit bevat
- **Modulariteit**: Elk aspect van de detectie is onderverdeeld in aparte methodes
- **Foutafhandeling**: Robuuste error handling voor webcam en detectie problemen

### Detectiemethode

De applicatie gebruikt Haar Cascade Classifiers van OpenCV:

- **Gezichtsdetectie**: haarcascade_frontalface_default.xml
- **Oogdetectie**: haarcascade_eye.xml
- **Monddetectie**: haarcascade_smile.xml

Deze voorgetrainde modellen zijn geoptimaliseerd voor real-time detectie en worden meegeleverd met OpenCV.

### Belangrijke Methodes

**`__init__()`**
Initialiseert de Haar Cascade modellen en definieert kleuren en status variabelen.

**`teken_vierkant_omlijning(frame, x, y, breedte, hoogte, kleur)`**
Tekent enkel de hoeklijnen van een vierkant voor een minimalistisch tracker effect.

**`detecteer_gezichtsdetails(frame, gezicht_gebied)`**
Probeert ogen, neus en mond te detecteren binnen een gedetecteerd gezicht. Gebruikt een heuristische benadering voor neusdetectie.

**`teken_status(frame, hoogte, breedte)`**
Toont de detectiestatus onderaan het videobeeld.

**`verwerk_frame(frame)`**
Verwerkt een individueel frame door gezichtsdetectie uit te voeren en visualisaties toe te voegen.

**`start()`**
Opent de webcam en start de hoofdloop voor continue detectie.

### Programmeerpricipes

De code volgt deze principes:

- **Encapsulatie**: Alle functionaliteit zit in de GezichtsTracker klasse
- **Single Responsibility**: Elke methode heeft een duidelijke, specifieke taak
- **DRY (Don't Repeat Yourself)**: Herbruikbare code in aparte methodes
- **Error Handling**: Try-except blokken voor robuuste foutafhandeling
- **Documentatie**: Elke klasse en methode heeft duidelijke docstrings
- **Code Leesbaarheid**: Nederlandse variabelen en commentaar voor helderheid

## Probleemoplossing

### Webcam wordt niet gevonden

- Controleer of de webcam correct is aangesloten
- Zorg dat geen andere applicatie de webcam gebruikt
- Probeer de webcam index te wijzigen in de code (regel met `cv2.VideoCapture(0)`) naar bijvoorbeeld 1 of 2

### Slechte detectie prestaties

- Zorg voor goede verlichting
- Kijk recht in de camera
- Verwijder obstakels tussen gezicht en camera
- Pas de `scaleFactor` en `minNeighbors` parameters aan in de detectie methodes

### ImportError voor OpenCV

Zorg ervoor dat opencv-python correct is geinstalleerd:
```bash
pip install --upgrade opencv-python
```

## Licentie

MIT License

## Auteur

HarounMinhas

## Bijdragen

Bijdragen zijn welkom. Open een issue of pull request voor verbeteringen of bugfixes.
