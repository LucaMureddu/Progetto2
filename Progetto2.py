import numpy as np

# --- Parte 1 – Variabili e Tipi di Dati ---

print("--- Esecuzione Parte 1 ---")

# Paziente 1
nome1 = "Mario"
cognome1 = "Rossi"
codice_fiscale1 = "MRORSS80A01H501U"
eta1 = 45
peso1 = 78.5
analisi1 = ["emocromo", "glicemia", "colesterolo"]

print(f"Paziente 1: {nome1} {cognome1}, Età: {eta1}")

# Paziente 2
nome2 = "Anna"
cognome2 = "Verdi"
codice_fiscale2 = "VRDNNA85B41H501Z"
eta2 = 40
peso2 = 62.0
analisi2 = ["glicemia", "TSH"]

print(f"Paziente 2: {nome2} {cognome2}, Età: {eta2}")

# Paziente 3
nome3 = "Luca"
cognome3 = "Bianchi"
codice_fiscale3 = "BNCLCU75C02H501X"
eta3 = 50
peso3 = 82.3
analisi3 = ["emocromo", "pressione"]

print(f"Paziente 3: {nome3} {cognome3}, Età: {eta3}")
print("-" * 30)

# --- Parte 3 – Uso di NumPy ---

print("\n--- Esecuzione Parte 3 ---")

risultati_10_pazienti = np.array([95, 110, 88, 105, 99, 140, 92, 101, 108, 85])

media = np.mean(risultati_10_pazienti)
valore_max = np.max(risultati_10_pazienti)
valore_min = np.min(risultati_10_pazienti)
dev_std = np.std(risultati_10_pazienti)

print(f"Risultati (10 pazienti): {risultati_10_pazienti}")
print(f"Media: {media:.2f}")
print(f"Valore Massimo: {valore_max}")
print(f"Valore Minimo: {valore_min}")
print(f"Deviazione Standard: {dev_std:.2f}")
print("-" * 30)

# --- Parte 2 & 4 – Classi (OOP) e Integrazione NumPy ---

class Analisi:
    """Rappresenta un singolo referto di analisi."""
    
    def __init__(self, tipo, risultato_numerico):
        self.tipo = str(tipo)
        self.risultato_numerico = float(risultato_numerico)

    def valuta(self):
        """Valuta il risultato numerico (criteri inventati)."""
        tipo_analisi = self.tipo.lower()
        
        if tipo_analisi == "glicemia":
            if 70 <= self.risultato_numerico <= 110:
                return "Normale"
            elif self.risultato_numerico > 110:
                return "Alta"
            else:
                return "Bassa"
        
        elif tipo_analisi == "colesterolo":
            if self.risultato_numerico < 200:
                return "Normale"
            else:
                return "Alto"
        
        elif tipo_analisi == "tsh":
            if 0.4 <= self.risultato_numerico <= 4.0:
                return "Normale"
            else:
                return "Fuori norma"
        else:
            return "Valutazione non disponibile"

    def __str__(self):
        """Rappresentazione testuale dell'analisi."""
        return f"  - Tipo: {self.tipo}, Valore: {self.risultato_numerico} ({self.valuta()})"


class Paziente:
    """Rappresenta un paziente del centro analisi."""
    
    def __init__(self, nome, cognome, codice_fiscale, eta, peso):
        self.nome = str(nome)
        self.cognome = str(cognome)
        self.codice_fiscale = str(codice_fiscale)
        self.eta = int(eta)
        self.peso = float(peso)
        self.analisi_effettuate = [] 
        self.risultati_analisi = np.array([], dtype=float)

    def aggiungi_analisi(self, analisi_obj):
        """Metodo per aggiungere un'analisi al paziente."""
        if isinstance(analisi_obj, Analisi):
            self.analisi_effettuate.append(analisi_obj)
            self.risultati_analisi = np.append(self.risultati_analisi, analisi_obj.risultato_numerico)
        else:
            print(f"Errore: {analisi_obj} non è un oggetto di tipo Analisi.")

    def scheda_personale(self):
        """Restituisce una stringa con i dati principali del paziente."""
        scheda = f"\n--- SCHEDA PAZIENTE ---\n"
        scheda += f"Nome: {self.nome}\n"
        scheda += f"Cognome: {self.cognome}\n"
        scheda += f"CF: {self.codice_fiscale}\n"
        scheda += f"Età: {self.eta}, Peso: {self.peso} kg\n"
        scheda += "Analisi Svolte:\n"
        
        if not self.analisi_effettuate:
            scheda += "  Nessuna analisi registrata."
        else:
            for analisi in self.analisi_effettuate:
                scheda += f"{analisi}\n" 
        return scheda

    def statistiche_analisi(self):
        """Calcola e restituisce le statistiche sui valori numerici."""
        intestazione = f"--- Statistiche per {self.nome} {self.cognome} ---"
        
        if self.risultati_analisi.size == 0:
            return f"{intestazione}\nNessun valore numerico da analizzare."
        
        try:
            media = np.mean(self.risultati_analisi)
            val_min = np.min(self.risultati_analisi)
            val_max = np.max(self.risultati_analisi)
            dev_std = np.std(self.risultati_analisi)
            
            statistiche = (
                f"{intestazione}\n"
                f"Valori: {self.risultati_analisi}\n"
                f"Media: {media:.2f}\n"
                f"Minimo: {val_min}\n"
                f"Massimo: {val_max}\n"
                f"Dev. Standard: {dev_std:.2f}"
            )
            return statistiche
        
        except Exception as e:
            return f"{intestazione}\nErrore nel calcolo statistiche: {e}"


class Medico:
    """Rappresenta un medico del centro."""

    def __init__(self, nome, cognome, specializzazione):
        self.nome = str(nome)
        self.cognome = str(cognome)
        self.specializzazione = str(specializzazione)

    def visita_paziente(self, paziente):
        """Stampa quale medico sta visitando quale paziente."""
        print(f"INFO: Il Dott. {self.cognome} ({self.specializzazione}) sta visitando {paziente.nome} {paziente.cognome}.")

# --- Parte 5 – Applicazione completa ---

if __name__ == "__main__":
    
    print("\n--- Esecuzione Parte 5: Applicazione Completa ---")

    dott_verdi = Medico("Anna", "Verdi", "Cardiologia")
    dott_rossi = Medico("Marco", "Rossi", "Medicina Interna")
    dott_bianchi = Medico("Luca", "Bianchi", "Endocrinologia")

    paz_mario = Paziente("Mario", "Gialli", "GLLMRA70A01H501U", 55, 80.5)
    paz_lucia = Paziente("Lucia", "Neri", "NRELCA80B41H501Z", 45, 62.0)
    paz_paolo = Paziente("Paolo", "Azzurri", "AZZPLA90C02H501X", 35, 75.0)
    paz_elena = Paziente("Elena", "Marroni", "MRRLNE75D43H501Y", 50, 68.0)
    paz_franco = Paziente("Franco", "Viola", "VLAFRN65E04H501W", 60, 90.0)
    
    paz_mario.aggiungi_analisi(Analisi("glicemia", 130))
    paz_mario.aggiungi_analisi(Analisi("colesterolo", 220))
    paz_mario.aggiungi_analisi(Analisi("tsh", 3.5))

    paz_lucia.aggiungi_analisi(Analisi("glicemia", 90))
    paz_lucia.aggiungi_analisi(Analisi("colesterolo", 180))
    paz_lucia.aggiungi_analisi(Analisi("tsh", 5.1)) 

    paz_paolo.aggiungi_analisi(Analisi("glicemia", 105))
    paz_paolo.aggiungi_analisi(Analisi("colesterolo", 195))
    paz_paolo.aggiungi_analisi(Analisi("tsh", 2.0))

    paz_elena.aggiungi_analisi(Analisi("glicemia", 88))
    paz_elena.aggiungi_analisi(Analisi("colesterolo", 210))
    paz_elena.aggiungi_analisi(Analisi("tsh", 1.5))

    paz_franco.aggiungi_analisi(Analisi("glicemia", 115))
    paz_franco.aggiungi_analisi(Analisi("colesterolo", 240))
    paz_franco.aggiungi_analisi(Analisi("tsh", 0.3)) 
    paz_franco.aggiungi_analisi(Analisi("glicemia", 118)) 

    print("\n--- Registro Visite ---")
    dott_verdi.visita_paziente(paz_mario)
    dott_rossi.visita_paziente(paz_lucia)
    dott_bianchi.visita_paziente(paz_paolo)
    dott_rossi.visita_paziente(paz_elena)
    dott_bianchi.visita_paziente(paz_franco)
    dott_verdi.visita_paziente(paz_franco) 

    print("\n--- Riepilogo Pazienti e Statistiche ---")
    
    lista_pazienti = [paz_mario, paz_lucia, paz_paolo, paz_elena, paz_franco]
    
    for paziente in lista_pazienti:
        print(paziente.scheda_personale())
        print(paziente.statistiche_analisi())
        print("=" * 40)