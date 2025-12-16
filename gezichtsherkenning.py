"""Gezichtsherkenning applicatie met webcam tracking.

Deze module implementeert real-time gezichtsherkenning via de webcam.
Het detecteert gezichten en markeert deze met een gele vierkante omlijning.
Optioneel worden ook ogen, neus en mond gedetecteerd.
"""

import cv2
import sys


class GezichtsTracker:
    """Klasse voor het detecteren en volgen van gezichten via webcam."""

    def __init__(self):
        """Initialiseer de gezichtsherkenning met Haar Cascade classifiers."""
        # Laad de voorgetrainde Haar Cascade modellen
        self.gezicht_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        self.oog_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_eye.xml'
        )
        self.mond_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_smile.xml'
        )
        
        # Kleur definitie voor de tracker (geel in BGR formaat)
        self.tracker_kleur = (0, 255, 255)
        self.detail_kleur = (0, 200, 200)
        self.lijn_dikte = 2
        
        # Status variabelen
        self.gezicht_gevonden = False
        self.ogen_gevonden = 0
        self.neus_gevonden = False
        self.mond_gevonden = False

    def teken_vierkant_omlijning(self, frame, x, y, breedte, hoogte, kleur):
        """Teken enkel de hoeklijnen van een vierkant.
        
        Args:
            frame: Het video frame waarop getekend wordt
            x: X-coordinaat linksboven
            y: Y-coordinaat linksboven
            breedte: Breedte van het vierkant
            hoogte: Hoogte van het vierkant
            kleur: BGR kleur van de lijnen
        """
        lijn_lengte = min(breedte, hoogte) // 5
        
        # Linksboven
        cv2.line(frame, (x, y), (x + lijn_lengte, y), kleur, self.lijn_dikte)
        cv2.line(frame, (x, y), (x, y + lijn_lengte), kleur, self.lijn_dikte)
        
        # Rechtsboven
        cv2.line(frame, (x + breedte, y), (x + breedte - lijn_lengte, y), kleur, self.lijn_dikte)
        cv2.line(frame, (x + breedte, y), (x + breedte, y + lijn_lengte), kleur, self.lijn_dikte)
        
        # Linksonder
        cv2.line(frame, (x, y + hoogte), (x + lijn_lengte, y + hoogte), kleur, self.lijn_dikte)
        cv2.line(frame, (x, y + hoogte), (x, y + hoogte - lijn_lengte), kleur, self.lijn_dikte)
        
        # Rechtsonder
        cv2.line(frame, (x + breedte, y + hoogte), (x + breedte - lijn_lengte, y + hoogte), kleur, self.lijn_dikte)
        cv2.line(frame, (x + breedte, y + hoogte), (x + breedte, y + hoogte - lijn_lengte), kleur, self.lijn_dikte)

    def detecteer_gezichtsdetails(self, frame, gezicht_gebied):
        """Detecteer ogen, neus en mond binnen een gezicht.
        
        Args:
            frame: Het volledige video frame
            gezicht_gebied: Het gebied waarin het gezicht zich bevindt (x, y, w, h)
            
        Returns:
            Tuple met (aantal_ogen, neus_gevonden, mond_gevonden)
        """
        x, y, w, h = gezicht_gebied
        gezicht_roi = frame[y:y+h, x:x+w]
        gezicht_grijs = cv2.cvtColor(gezicht_roi, cv2.COLOR_BGR2GRAY)
        
        # Detecteer ogen
        ogen = self.oog_cascade.detectMultiScale(
            gezicht_grijs, 
            scaleFactor=1.1, 
            minNeighbors=5,
            minSize=(20, 20)
        )
        
        # Detecteer mond (in onderste helft van gezicht)
        mond_roi = gezicht_grijs[h//2:h, 0:w]
        monden = self.mond_cascade.detectMultiScale(
            mond_roi,
            scaleFactor=1.7,
            minNeighbors=22,
            minSize=(25, 25)
        )
        
        # Detecteer neus (middengebied van gezicht)
        # We gebruiken een eenvoudige heuristiek: als er 2 ogen zijn,
        # gaan we ervan uit dat de neus tussen de ogen zit
        neus_gevonden = len(ogen) >= 2
        
        # Teken details indien gevonden
        if len(ogen) > 0:
            for (ex, ey, ew, eh) in ogen:
                cv2.circle(frame, (x + ex + ew//2, y + ey + eh//2), 3, self.detail_kleur, -1)
        
        if len(monden) > 0:
            for (mx, my, mw, mh) in monden:
                cv2.circle(frame, (x + mx + mw//2, y + h//2 + my + mh//2), 3, self.detail_kleur, -1)
        
        if neus_gevonden:
            # Teken neus indicator tussen de ogen
            neus_x = x + w // 2
            neus_y = y + h // 2
            cv2.circle(frame, (neus_x, neus_y), 3, self.detail_kleur, -1)
        
        return len(ogen), neus_gevonden, len(monden) > 0

    def teken_status(self, frame, hoogte, breedte):
        """Teken de status informatie onderaan het frame.
        
        Args:
            frame: Het video frame
            hoogte: Hoogte van het frame
            breedte: Breedte van het frame
        """
        # Achtergrond voor status tekst
        status_hoogte = 120
        cv2.rectangle(frame, (0, hoogte - status_hoogte), (breedte, hoogte), (50, 50, 50), -1)
        
        # Status teksten
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_schaal = 0.6
        tekst_kleur = (255, 255, 255)
        lijn_hoogte = 25
        start_y = hoogte - status_hoogte + 25
        
        # Gezicht status
        gezicht_status = "gevonden" if self.gezicht_gevonden else "niet gevonden"
        cv2.putText(frame, f"Gezicht: {gezicht_status}", (10, start_y), 
                    font, font_schaal, tekst_kleur, 1, cv2.LINE_AA)
        
        # Ogen status
        if self.gezicht_gevonden:
            ogen_status = f"{self.ogen_gevonden} gevonden" if self.ogen_gevonden > 0 else "niet gevonden"
            cv2.putText(frame, f"Ogen: {ogen_status}", (10, start_y + lijn_hoogte), 
                        font, font_schaal, tekst_kleur, 1, cv2.LINE_AA)
            
            # Neus status
            neus_status = "gevonden" if self.neus_gevonden else "niet gevonden"
            cv2.putText(frame, f"Neus: {neus_status}", (10, start_y + 2 * lijn_hoogte), 
                        font, font_schaal, tekst_kleur, 1, cv2.LINE_AA)
            
            # Mond status
            mond_status = "gevonden" if self.mond_gevonden else "niet gevonden"
            cv2.putText(frame, f"Mond: {mond_status}", (10, start_y + 3 * lijn_hoogte), 
                        font, font_schaal, tekst_kleur, 1, cv2.LINE_AA)

    def verwerk_frame(self, frame):
        """Verwerk een enkel video frame voor gezichtsherkenning.
        
        Args:
            frame: Het te verwerken video frame
            
        Returns:
            Het verwerkte frame met visualisaties
        """
        # Converteer naar grijswaarden voor betere detectie
        grijs = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detecteer gezichten
        gezichten = self.gezicht_cascade.detectMultiScale(
            grijs,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(50, 50),
            flags=cv2.CASCADE_SCALE_IMAGE
        )
        
        # Update status
        self.gezicht_gevonden = len(gezichten) > 0
        
        # Verwerk elk gedetecteerd gezicht
        for (x, y, w, h) in gezichten:
            # Teken de hoofdtracker (gele vierkant omlijning)
            self.teken_vierkant_omlijning(frame, x, y, w, h, self.tracker_kleur)
            
            # Probeer gezichtsdetails te detecteren
            try:
                self.ogen_gevonden, self.neus_gevonden, self.mond_gevonden = \
                    self.detecteer_gezichtsdetails(frame, (x, y, w, h))
            except Exception:
                # Als detectie faalt, reset de status
                self.ogen_gevonden = 0
                self.neus_gevonden = False
                self.mond_gevonden = False
        
        # Als geen gezicht gevonden, reset detail status
        if not self.gezicht_gevonden:
            self.ogen_gevonden = 0
            self.neus_gevonden = False
            self.mond_gevonden = False
        
        # Teken status informatie
        hoogte, breedte = frame.shape[:2]
        self.teken_status(frame, hoogte, breedte)
        
        return frame

    def start(self):
        """Start de webcam en begin met gezichtsherkenning."""
        # Open de webcam
        webcam = cv2.VideoCapture(0)
        
        if not webcam.isOpened():
            print("Fout: Kan webcam niet openen")
            print("Zorg ervoor dat de webcam correct is aangesloten en niet door een andere applicatie wordt gebruikt.")
            sys.exit(1)
        
        print("Gezichtsherkenning gestart. Druk op 'q' om af te sluiten.")
        
        try:
            while True:
                # Lees frame van webcam
                succesvol, frame = webcam.read()
                
                if not succesvol:
                    print("Fout: Kan frame niet lezen van webcam")
                    break
                
                # Verwerk het frame
                frame = self.verwerk_frame(frame)
                
                # Toon het resultaat
                cv2.imshow('Gezichtsherkenning - Druk op Q om af te sluiten', frame)
                
                # Controleer of gebruiker wil stoppen
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
        
        finally:
            # Ruim resources op
            webcam.release()
            cv2.destroyAllWindows()
            print("Gezichtsherkenning afgesloten.")


def main():
    """Hoofdfunctie om de applicatie te starten."""
    tracker = GezichtsTracker()
    tracker.start()


if __name__ == "__main__":
    main()
