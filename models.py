from enum import Enum
from datetime import date


class StatusSamochodu(Enum):
    DOSTEPNY = 1
    ZAREZERWOWANY = 2
    SPRZEDANY = 3


class FormaFinansowania(Enum):
    GOTOWKA = 1
    RATY = 2
    LEASING = 3


class Klient:
    def __init__(self, id_klienta: int, imieNazwisko: str):
        self.id = id_klienta
        self.imieNazwisko = imieNazwisko


class Pracownik:
    def __init__(self, id_pracownika: int, imieNazwisko: str, stanowisko: str):
        self.id = id_pracownika
        self.imieNazwisko = imieNazwisko
        self.stanowisko = stanowisko


class Samochod:
    def __init__(self, id_auta: int, marka: str, status: StatusSamochodu = StatusSamochodu.DOSTEPNY):
        self.id = id_auta
        self.marka = marka
        self.status = status


class Zamowienie:
    def __init__(self, id_zamowienia: int, klient_id: int, samochod_id: int, forma_platnosci: FormaFinansowania):
        self.id = id_zamowienia
        self.klient_id = klient_id
        self.samochod_id = samochod_id
        self.forma_platnosci = forma_platnosci
        self.status = "AKTYWNE"
        self.data_zlozenia = date.today()