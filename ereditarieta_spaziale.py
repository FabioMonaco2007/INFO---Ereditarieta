from typing import final

class NavicellaSpaziale:
    """
    Classe base per tutte le navicelle spaziali.
    """
    def __init__(self, nome: str):
        #Nome della navicella
        self.nome = nome
        #Il carburante parte sempre da 100
        self.carburante = 100

    def vola(self, distanza: int):
        """
        Simula un viaggio nello spazio.
        Consuma 1 unità di carburante ogni 10 anni luce.
        """
        #Calcolo del consumo (divisione intera)
        consumo = distanza // 10

        #Controllo se il carburante è sufficiente
        if self.carburante < consumo:
            print(f"Errore: carburante insufficiente per {self.nome}.")
            return False

        #Se il carburante basta, effettuiamo il viaggio
        print(f"{self.nome} percorre {distanza} anni luce.")
        self.carburante -= consumo
        return True

    @final
    #"@final" serve a impedire l'override di un metodo o l'ereditarietà di una classe  
    def attracca(self):
        """
        Procedura di attracco standard (non sovrascrivibile).
        """
        print(f"{self.nome} esegue la procedura di attracco standard.")


class NaveCargo(NavicellaSpaziale):
    """
    Nave cargo: lenta e con consumi elevati.
    """
    def __init__(self, nome: str, carico_massimo: int):
        #Chiamiamo il costruttore della classe base
        super().__init__(nome)
        #Carico massimo trasportabile
        self.carico_massimo = carico_massimo
        #Carico attuale (parte da 0)
        self.carico_attuale = 0

    def carica(self, quantita: int):
        """
        Aggiunge carico alla nave.
        """
        if self.carico_attuale + quantita > self.carico_massimo:
            print("Errore: carico massimo superato.")
            return

        self.carico_attuale += quantita
        print(f"Carico attuale: {self.carico_attuale} tonnellate.")

    def vola(self, distanza: int):
        """
        Override del metodo vola.
        Le navi cargo consumano il doppio.
        """
        #Proviamo a volare usando la logica standard
        volo_riuscito = super().vola(distanza)

        #Se il volo è riuscito, applichiamo il consumo extra
        if volo_riuscito:
            consumo_extra = distanza // 10
            self.carburante -= consumo_extra


@final
#"@final" serve a impedire l'override di un metodo o l'ereditarietà di una classe 
class SondaEsplorativa(NavicellaSpaziale):
    """
    Sonda di esplorazione: classe finale, non ereditabile.
    """
    def __init__(self, nome: str):
        #Chiamiamo il costruttore della classe base
        super().__init__(nome)

    def vola(self, distanza: int):
        """
        Override del metodo vola.
        Viaggi sotto i 100 anni luce non consumano carburante.
        """
        if distanza < 100:
            print(f"{self.nome} percorre {distanza} anni luce.")
            return

        #Per distanze maggiori usiamo la logica standard
        super().vola(distanza)

    def scansiona(self):
        """
        Metodo esclusivo della sonda.
        """
        print(f"{self.nome} scansiona l'area.")


if __name__ == "__main__":

    print("--- 1. TEST CARGO ---")
    cargo = NaveCargo("Nostromo", 1000)
    cargo.carica(500)
    cargo.vola(100)
    print(f"Carburante residuo cargo: {cargo.carburante} (Atteso: 80)")

    print("\n--- 2. TEST SONDA ---")
    sonda = SondaEsplorativa("Wall-E")
    sonda.vola(80)
    print(f"Carburante residuo sonda: {sonda.carburante} (Atteso: 100)")
    sonda.scansiona()

#Test Sicurezza (Decommenta per vedere l'errore se hai usato @final correttamente)

#class HackProbe(ExplorationProbe):
    #pass