from typing import Iterable
from models import (
    StatusSamochodu,
    FormaFinansowania,
    Klient,
    Pracownik,
    Samochod,
    Zamowienie,
)


class SamochodNiedostepnyError(Exception):
    """Zgłaszane, gdy auto ma status ZAREZERWOWANY lub SPRZEDANY."""

class SalonService:
    def __init__(self, samochody: Iterable[Samochod] = (), klienci: Iterable[Klient] = (),
                 pracownicy: Iterable[Pracownik] = ()):
        self.samochody = {s.id: s for s in samochody}
        self.klienci = {k.id: k for k in klienci}
        self.pracownicy = {p.id: p for p in pracownicy}
        self.zamowienia = {}
        self._next_zamowienie_id = 1

    def is_available(self, samochod_id: int) -> bool:
        if samochod_id not in self.samochody:
            raise ValueError(f"Nieznane ID samochodu: {samochod_id}")
        return self.samochody[samochod_id].status == StatusSamochodu.DOSTEPNY

    def zloz_zamowienie(self, klient_id: int, samochod_id: int, forma_platnosci: FormaFinansowania) -> Zamowienie:
        if klient_id not in self.klienci:
            raise ValueError(f"Nieznane ID klienta: {klient_id}")

        if not self.is_available(samochod_id):
            raise SamochodNiedostepnyError(f"Samochód {samochod_id} jest już zajęty!")

        nowe_zamowienie = Zamowienie(
            id_zamowienia=self._next_zamowienie_id,
            klient_id=klient_id,
            samochod_id=samochod_id,
            forma_platnosci=forma_platnosci
        )

        self.zamowienia[nowe_zamowienie.id] = nowe_zamowienie
        self.samochody[samochod_id].status = StatusSamochodu.ZAREZERWOWANY

        self._next_zamowienie_id += 1
        return nowe_zamowienie

    def oblicz_rate(self, cena: float, wplata_wlasna: float, liczba_miesiecy: int) -> float:
        """FR-02: Wylicza miesięczną ratę dla pojazdu (okres 12-60 mies., marża 5%)."""
        if cena <= 0:
            raise ValueError("Cena pojazdu musi być większa od 0.")
        if wplata_wlasna < 0 or wplata_wlasna >= cena:
            raise ValueError("Wpłata własna musi być nieujemna i mniejsza niż cena auta.")
        if liczba_miesiecy < 12 or liczba_miesiecy > 60:
            raise ValueError("Okres finansowania musi mieścić się w przedziale 12-60 miesięcy.")

        kwota_finansowania = cena - wplata_wlasna
        return round((kwota_finansowania * 1.05) / liczba_miesiecy, 2)