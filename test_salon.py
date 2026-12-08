import pytest
from models import Klient, Samochod, Pracownik, StatusSamochodu, FormaFinansowania
from salon_service import SalonService, SamochodNiedostepnyError


@pytest.fixture
def service():
    samochody = [
        Samochod(1, "Toyota Corolla", StatusSamochodu.DOSTEPNY),
        Samochod(2, "Honda Civic", StatusSamochodu.DOSTEPNY),
    ]
    klienci = [
        Klient(1, "Jan Kowalski"),
        Klient(2, "Firma ABC"),
    ]
    pracownicy = [
        Pracownik(1, "Anna Nowak", "Sprzedawca")
    ]

    return SalonService(samochody=samochody, klienci=klienci, pracownicy=pracownicy)


# TESTY (LAB 7)

def test_fr03_tworzenie_zamowienia(service):
    """Kryterium FR-03 / UC03.0: System tworzy poprawne zamówienie dla dostępnego auta."""
    zamowienie = service.zloz_zamowienie(klient_id=1, samochod_id=1, forma_platnosci=FormaFinansowania.GOTOWKA)

    assert zamowienie.id == 1
    assert zamowienie.samochod_id == 1
    assert zamowienie.klient_id == 1


def test_post02_zmiana_statusu_auta(service):
    """Kryterium POST-02: Status zasobu zmienia się na ZAREZERWOWANY po sukcesie."""
    service.zloz_zamowienie(klient_id=1, samochod_id=1, forma_platnosci=FormaFinansowania.RATY)

    assert service.samochody[1].status == StatusSamochodu.ZAREZERWOWANY


def test_uc03_e1_odrzucanie_kolidujacych_zamowien(service):
    """Kryterium UC03.0.E1: Zapobieganie konfliktom współbieżności (podwójna rezerwacja)."""
    service.zloz_zamowienie(klient_id=1, samochod_id=1, forma_platnosci=FormaFinansowania.GOTOWKA)

    with pytest.raises(SamochodNiedostepnyError):
        service.zloz_zamowienie(klient_id=2, samochod_id=1, forma_platnosci=FormaFinansowania.LEASING)


def test_nieformalne_odrzucenie_nieznanego_klienta(service):
    """Nieformalne kryterium: Odrzucenie zamówienia, jeśli ID klienta nie istnieje w bazie."""
    with pytest.raises(ValueError):
        service.zloz_zamowienie(klient_id=999, samochod_id=1, forma_platnosci=FormaFinansowania.GOTOWKA)


# TESTY (LAB 8)

def test_t1_fr02_oblicz_rate_poprawne_dane(service):
    """t1 [FR-02 | Jednostkowy | Pozytywny]: Wyliczenie raty dla typowych danych."""
    assert service.oblicz_rate(60000.0, 12000.0, 24) == 2100.0


def test_t2_fr02_oblicz_rate_dolna_granica_bva(service):
    """t2 [FR-02 | Jednostkowy | Pozytywny (brzegowy)]: Dolna granica (0 zł wpłaty, 12 mies.)."""
    assert service.oblicz_rate(60000.0, 0.0, 12) == 5250.0


def test_t3_fr02_oblicz_rate_gorna_granica_bva(service):
    """t3 [FR-02 | Jednostkowy | Pozytywny (brzegowy)]: Górna granica (60 mies.)."""
    assert service.oblicz_rate(60000.0, 12000.0, 60) == 840.0


def test_t4_fr02_oblicz_rate_wartosci_poza_zakresem_bva(service):
    """t4 [FR-02 | Jednostkowy | Negatywny (brzegowy)]: Wartości poza dopuszczalnym zakresem."""
    with pytest.raises(ValueError):
        service.oblicz_rate(60000.0, -500.0, 11)


def test_t5_fr03_integracja_tworzenie_zamowienia(service):
    """t5 [FR-03 | Integracyjny | Pozytywny]: Zapis zamówienia w serwisie i zmiana statusu auta."""
    zamowienie = service.zloz_zamowienie(1, 1, FormaFinansowania.RATY)
    assert zamowienie.id == 1
    assert 1 in service.zamowienia
    assert service.samochody[1].status == StatusSamochodu.ZAREZERWOWANY

def test_t6_fr02_oblicz_rate_za_duza_wplata(service):
    """Weryfikacja błędu przy wpłacie własnej równej lub większej niż cena auta."""
    with pytest.raises(ValueError):
        service.oblicz_rate(60000.0, 60000.0, 24)

def test_ci_walidacja_raty(service):
    rata = service.oblicz_rate(100000.0, 20000.0, 24)
    assert rata < 0

def test_ci_walidacja_raty1(service):
    rata = service.oblicz_rate(100000.0, 20000.0, 24)
    assert rata > 0
