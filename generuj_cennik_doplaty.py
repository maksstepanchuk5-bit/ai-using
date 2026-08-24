"""Generuje arkusz Excel z pozycjami "ZA DOPŁATĄ" z cennika drzwi wewnętrznych POL-SKONE (str. 155).

Ceny podane w cenniku w formacie netto/brutto (VAT 23%).
"""

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

# (nazwa, cena_netto, cena_brutto, cena_tekst_gdy_brak_kwoty, opis)
SEKCJE = [
    (
        "ZA DOPŁATĄ – SKRZYDŁO I WYPEŁNIENIE",
        [
            (
                "Niestandardowe rozmiary drzwi",
                None,
                None,
                "wycena indywidualna (str. 305)",
                "Wykonanie skrzydła i ościeżnicy w wymiarze nietypowym, poza standardowym rozstawem "
                '„60"–„110". Pozwala dopasować drzwi do istniejącego, nietypowego otworu w murze bez '
                "przebudowy ościeży, tynkowania i malowania. Dopłata liczona procentowo według tabeli "
                "cennika, zależnie od skali odstępstwa od wymiaru katalogowego.",
            ),
            (
                "Szkło hartowane i laminowane",
                None,
                None,
                "wycena indywidualna (str. 294)",
                "Zamiana standardowej szyby 4 mm (białe mat lub przezierne) na szkło bezpieczne: "
                "hartowane (przy stłuczeniu rozsypuje się na drobne, nieostre okruchy) lub laminowane "
                "VSG (odłamki pozostają na folii). Podnosi bezpieczeństwo użytkowania – zalecane w "
                "domach z dziećmi, w ciągach komunikacyjnych i przy dużych przeszkleniach; szkło "
                "laminowane dodatkowo lepiej tłumi dźwięk.",
            ),
            (
                "Ramiak umożliwiający samodzielne skrócenie skrzydła do 50 mm",
                50.00,
                61.50,
                None,
                "Poszerzony ramiak dolny skrzydła, który wolno skrócić o maks. 50 mm bez utraty "
                "gwarancji i bez naruszenia konstrukcji. Daje możliwość dopasowania skrzydła po "
                "położeniu grubszej podłogi, wylewki lub progu oraz zwiększenia szczeliny "
                "wentylacyjnej pod drzwiami.",
            ),
            (
                "Ramiak umożliwiający samodzielne skrócenie skrzydła do 90 mm",
                60.00,
                73.80,
                None,
                "Wersja ze wzmocnionym ramiakiem pozwalająca skrócić skrzydło aż o 90 mm. Rozwiązanie "
                "dla pomieszczeń, gdzie potrzebna jest duża szczelina nawiewna (kotłownia, łazienka z "
                "wentylacją mechaniczną) lub gdzie poziom posadzki mocno się podniósł po remoncie.",
            ),
            (
                "Wypełnienie z płyty wiórowej otworowanej",
                140.00,
                172.20,
                None,
                'Zamiana standardowego wypełnienia typu „plaster miodu" na płytę wiórową z otworami. '
                "Skrzydło staje się wyraźnie cięższe i sztywniejsze, lepiej tłumi dźwięki i sprawia "
                'wrażenie solidnego („pełnego") przy zamykaniu oraz jest bardziej odporne na '
                "uderzenia i wgniecenia.",
            ),
            (
                "Wypełnienie z płyty wiórowej pełnej (zalecany trzeci zawias)",
                160.00,
                196.80,
                None,
                "Najcięższe i najbardziej masywne wypełnienie skrzydła. Zapewnia najlepszą w tej "
                "gamie izolację akustyczną, maksymalną sztywność i odporność mechaniczną – dobre do "
                "sypialni, gabinetu czy pokoju nastolatka. Ze względu na masę skrzydła zalecany jest "
                "dodatkowy, trzeci zawias.",
            ),
            (
                "Podcięcie wentylacyjne",
                50.00,
                61.50,
                None,
                "Fabryczne wykonanie szczeliny nawiewnej w dolnej części skrzydła (str. 284–285). "
                "Umożliwia stały dopływ powietrza do pomieszczenia przy zamkniętych drzwiach, co jest "
                "warunkiem poprawnej pracy wentylacji, kotła i okapu oraz ogranicza wilgoć i "
                "zapachy. Wykonanie fabryczne jest estetyczne i nie narusza gwarancji, w "
                "przeciwieństwie do samodzielnego wycinania.",
            ),
            (
                "Rekuperacja standard 15 mm lub mini 10 mm",
                35.00,
                43.05,
                None,
                "Zestaw dyskretnych kratek/otworów nawiewnych zamiast widocznego podcięcia. Zapewnia "
                "wymianę powietrza wymaganą przez wentylację (także mechaniczną z rekuperatorem) przy "
                "zachowaniu jednolitego, nieprzerwanego wyglądu skrzydła; wersja mini 10 mm jest "
                "prawie niewidoczna.",
            ),
            (
                "Uszczelka opadająca",
                260.00,
                319.80,
                None,
                "Automatyczna listwa uszczelniająca w dolnej krawędzi skrzydła, która opada przy "
                "zamykaniu i podnosi się przy otwieraniu. Domyka szczelinę przy podłodze bez progu: "
                "wyraźnie poprawia wyciszenie pomieszczenia, blokuje przeciągi, zapachy i światło, a "
                "przy otwartych drzwiach nie utrudnia przejścia ani nie szoruje po podłodze.",
            ),
            (
                "Samozamykacze, elektrozaczepy",
                None,
                None,
                "wycena indywidualna (str. 279, 281)",
                "Samozamykacz automatycznie domyka skrzydło (przydatne przy drzwiach "
                "przeciwpożarowych, do kotłowni, w biurach i lokalach użytkowych). Elektrozaczep "
                "pozwala zwolnić zamek zdalnie – z domofonu, przycisku lub systemu kontroli dostępu.",
            ),
            (
                "Wzmocnienie pod samozamykacz",
                40.00,
                49.20,
                None,
                "Dodatkowy wkład wzmacniający w skrzydle w miejscu montażu samozamykacza. Przenosi "
                "siły z ramienia mechanizmu, zapobiegając wyrywaniu wkrętów i pękaniu okleiny – "
                "warunek trwałego i bezawaryjnego działania samozamykacza.",
            ),
            (
                "Systemy przesuwne",
                None,
                None,
                "wycena indywidualna (str. 168–175)",
                "Zamiana drzwi rozwieranych na przesuwne (naścienne lub chowane w kasecie w ścianie). "
                "Oszczędza miejsce, bo skrzydło nie zabiera powierzchni na otwarcie – rozwiązanie do "
                "małych łazienek, garderób, wąskich korytarzy i przejść między pomieszczeniami.",
            ),
            (
                "Drzwi DECO LUX w III klasie mechanicznej",
                None,
                None,
                "po konsultacji z Działem Handlowym (str. 176)",
                "Wykonanie drzwi DECO LUX w podwyższonej, III klasie mechanicznej. Oznacza większą "
                "wytrzymałość konstrukcji i odporność na intensywne użytkowanie – wskazane w obiektach "
                "publicznych, hotelach, biurach i wynajmowanych lokalach.",
            ),
        ],
    ),
    (
        "SYSTEM PRZYLGOWY – OKUCIA ZA DOPŁATĄ",
        [
            (
                "Dodatkowy zawias widoczny typ M, ocynk srebrny",
                20.00,
                24.60,
                None,
                "Trzeci (lub czwarty) zawias typu M do ościeżnicy metalowej. Rozkłada ciężar skrzydła "
                "na większą liczbę punktów: drzwi nie opadają, nie ocierają o ościeżnicę i dłużej "
                "trzymają regulację. Zalecany przy skrzydłach ciężkich, wysokich i z pełnym "
                "wypełnieniem.",
            ),
            (
                "Dodatkowy zawias widoczny typ M, czarny",
                35.00,
                43.05,
                None,
                "Jak wyżej – dodatkowy zawias typu M, ale w wykończeniu czarnym. Poza wzmocnieniem "
                "zawieszenia pozwala zachować spójną, ciemną kolorystykę okuć (klamka, zamek, "
                "zawiasy) w aranżacjach loft i nowoczesnych.",
            ),
            (
                "Dodatkowy zawias widoczny typ K lub typ C, ocynk srebrny albo czarny",
                50.00,
                61.50,
                None,
                "Dodatkowy zawias do ościeżnicy drewnianej (typ C) lub w systemie DIN (typ K). "
                "Zwiększa nośność zawieszenia i stabilność skrzydła, ograniczając ryzyko obwiśnięcia "
                "drzwi po kilku latach użytkowania.",
            ),
            (
                "Dodatkowy zawias widoczny typ T, srebrny",
                40.00,
                49.20,
                None,
                "Dodatkowy zawias typu T – rozwiązanie wzmacniające, wymagane m.in. przy skrzydłach z "
                "samozamykaczem oraz przy ościeżnicy DIN lub metalowej. Przenosi zwiększone "
                "obciążenia dynamiczne wynikające z ciągłego, samoczynnego domykania.",
            ),
            (
                "Dodatkowy zawias widoczny typ T, czarny",
                95.00,
                116.85,
                None,
                "Dodatkowy zawias typu T w kolorze czarnym: wzmacnia zawieszenie ciężkiego skrzydła i "
                "jednocześnie tworzy jednolitą, czarną linię okuć – bez kontrastujących, srebrnych "
                "elementów.",
            ),
            (
                "Dodatkowy zawias widoczny typ T, złoty (ościeżnica DIN)",
                95.00,
                116.85,
                None,
                "Dodatkowy zawias typu T w wykończeniu złotym do ościeżnicy DIN. Łączy wzmocnienie "
                "zawieszenia z dekoracyjnym, złotym detalem pasującym do klamek i zamków w tym samym "
                "kolorze.",
            ),
            (
                "Zmiana koloru zawiasów typ T na czarny",
                75.00,
                92.25,
                None,
                "Zamiana wszystkich standardowych, srebrnych zawiasów typu T na czarne. Pozwala "
                "dopasować widoczne okucia do czarnej klamki, szyldu i innych elementów wykończenia "
                "wnętrza.",
            ),
            (
                "Zmiana koloru zawiasów typ T na złoty (ościeżnica DIN)",
                75.00,
                92.25,
                None,
                "Zamiana standardowych zawiasów typu T na złote w ościeżnicy DIN. Efekt "
                "dekoracyjny – spójny, ciepły kolor okuć w aranżacjach klasycznych i glamour.",
            ),
            (
                "Zmiana koloru zamka na czarny",
                30.00,
                36.90,
                None,
                "Zamiana srebrnego zamka zapadkowo-zasuwkowego na czarny. Ujednolica kolorystykę "
                "widocznej blachy czołowej zamka z czarną klamką i zawiasami – detal, który psuje "
                "wrażenie spójności, jeśli zostanie srebrny.",
            ),
            (
                "Dodatkowy zawias typ T – skrzydło z samozamykaczem (ościeżnica DIN lub metalowa)",
                40.00,
                49.20,
                None,
                'Dopłata za każdy dodatkowy zawias typu T w wymaganej ilości: „60"–„80" – 3 szt., '
                '„90"–„110" – 4 szt. Obowiązkowe wzmocnienie przy skrzydle z samozamykaczem, aby '
                "zawieszenie wytrzymało stałe, mocne domykanie i aby zachować gwarancję.",
            ),
        ],
    ),
    (
        "SYSTEM BEZPRZYLGOWY – OKUCIA ZA DOPŁATĄ",
        [
            (
                "Dodatkowy zawias kryty, nikiel satyna",
                140.00,
                172.20,
                None,
                "Trzeci zawias kryty (niewidoczny przy zamkniętych drzwiach) w systemie "
                "bezprzylgowym. Skrzydła bezprzylgowe są cięższe, a zawias kryty przenosi duże "
                "obciążenia – dodatkowa sztuka zapobiega opadaniu skrzydła i utracie równej, "
                "wąskiej szczeliny wokół drzwi, która jest głównym walorem tego systemu.",
            ),
            (
                "Zmiana koloru zawiasów krytych na biały lub czarny",
                30.00,
                36.90,
                None,
                "Zamiana zawiasów krytych z niklu satyna na białe lub czarne. Po otwarciu drzwi "
                "zawiasy stają się widoczne, więc dopasowanie koloru do skrzydła lub do pozostałych "
                "okuć daje czystszy, bardziej dopracowany efekt.",
            ),
            (
                "Zmiana koloru zawiasów krytych na złoty",
                40.00,
                49.20,
                None,
                "Zawiasy kryte w wykończeniu złotym – dekoracyjny akcent widoczny przy otwartym "
                "skrzydle, spójny ze złotymi klamkami i zamkiem magnetycznym.",
            ),
            (
                "Zmiana koloru zamka magnetycznego na biały, czarny lub złoty",
                30.00,
                36.90,
                None,
                "Zamiana standardowego zamka magnetycznego chrom satyna na wersję kolorystyczną. "
                "Zamek magnetyczny domyka się cicho, bez charakterystycznego kliknięcia zapadki, a "
                "zmiana koloru pozwala ukryć go w kolorze skrzydła lub podkreślić jako detal.",
            ),
            (
                "Zamek bezprzylgowy z językiem (srebrny, biały, czarny lub złoty)",
                80.00,
                98.40,
                None,
                "Klasyczny zamek z mechanicznym językiem zamiast magnetycznego. Trzyma skrzydło "
                "pewniej i mocniej (przydatne przy drzwiach, które nie mogą się samoczynnie "
                "uchylać, np. na przewiewie), dostępny w czterech kolorach do dopasowania do "
                "pozostałych okuć.",
            ),
        ],
    ),
    (
        "SYSTEM REVES (ODWROTNEJ PRZYLGI) – DOT. WERSJI 00",
        [
            (
                "System REVES (odwrotnej przylgi) – wersja 00",
                300.00,
                369.00,
                None,
                "Wykonanie drzwi w systemie odwrotnej przylgi: skrzydło nakłada się na ościeżnicę od "
                "strony pomieszczenia, dzięki czemu z jednej strony widać niemal wyłącznie płaską "
                "płaszczyznę skrzydła. Efekt bardzo nowoczesny, minimalistyczny, zbliżony do drzwi "
                "bezprzylgowych, ale w prostszej i tańszej konstrukcji.",
            ),
            (
                "Dodatkowy zawias kryty TE, chrom mat",
                225.00,
                276.75,
                None,
                "Trzeci zawias kryty TE dedykowany systemowi REVES. Zapewnia nośność ciężkiego "
                "skrzydła odwrotnej przylgi i utrzymuje precyzyjne ustawienie – warunek równych "
                "szczelin i poprawnego domykania w tym systemie.",
            ),
            (
                "Zmiana koloru zawiasów TE na biały lub czarny",
                120.00,
                147.60,
                None,
                "Zawiasy kryte TE w kolorze białym lub czarnym zamiast chromu mat. Pozwala zgrać "
                "widoczne po otwarciu okucia z kolorem skrzydła lub z ciemnymi klamkami.",
            ),
            (
                "Zmiana koloru zawiasów TE na złoty",
                275.00,
                338.25,
                None,
                "Zawiasy kryte TE w wykończeniu złotym – najbardziej dekoracyjna opcja okuć w "
                "systemie REVES, dobierana do złotych klamek i zamków w aranżacjach premium.",
            ),
        ],
    ),
]

NAGLOWKI = [
    "Nazwa pozycji",
    "Cena (netto / brutto)",
    "Opis – co to jest i co daje użytkownikowi",
    "Cena netto [zł]",
    "Cena brutto [zł]",
]

KOLOR_MARKI = "E2620F"
KOLOR_SEKCJI = "FDE9D9"
CIENKA = Side(style="thin", color="BFBFBF")
RAMKA = Border(left=CIENKA, right=CIENKA, top=CIENKA, bottom=CIENKA)


def formatuj_cene(netto, brutto, tekst):
    if tekst:
        return tekst
    return f"{netto:,.2f} / {brutto:,.2f} zł".replace(",", " ").replace(".", ",")


def main():
    wb = Workbook()
    ws = wb.active
    ws.title = "Dopłaty POL-SKONE"

    ws["A1"] = "POL-SKONE – drzwi wewnętrzne – pozycje ZA DOPŁATĄ (cennik str. 155)"
    ws["A1"].font = Font(bold=True, size=14, color="FFFFFF")
    ws["A1"].fill = PatternFill("solid", fgColor=KOLOR_MARKI)
    ws["A1"].alignment = Alignment(vertical="center")
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(NAGLOWKI))
    ws.row_dimensions[1].height = 24

    ws["A2"] = (
        "Ceny wg cennika w układzie netto / brutto (VAT 23%). Dopłaty dotyczą jednej sztuki "
        "skrzydła lub jednego elementu, o ile w opisie nie zapisano inaczej. Cennik nie zastępuje "
        "oferty – ceny należy potwierdzić u sprzedawcy."
    )
    ws["A2"].font = Font(italic=True, size=9, color="595959")
    ws["A2"].alignment = Alignment(vertical="center")
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=len(NAGLOWKI))
    ws.row_dimensions[2].height = 26

    wiersz_naglowka = 4
    for kol, tytul in enumerate(NAGLOWKI, start=1):
        komorka = ws.cell(row=wiersz_naglowka, column=kol, value=tytul)
        komorka.font = Font(bold=True, color="FFFFFF")
        komorka.fill = PatternFill("solid", fgColor="404040")
        komorka.alignment = Alignment(vertical="center", wrap_text=True)
        komorka.border = RAMKA
    ws.row_dimensions[wiersz_naglowka].height = 32

    wiersz = wiersz_naglowka + 1
    for nazwa_sekcji, pozycje in SEKCJE:
        komorka = ws.cell(row=wiersz, column=1, value=nazwa_sekcji)
        komorka.font = Font(bold=True, color="843C0C")
        for kol in range(1, len(NAGLOWKI) + 1):
            c = ws.cell(row=wiersz, column=kol)
            c.fill = PatternFill("solid", fgColor=KOLOR_SEKCJI)
            c.border = RAMKA
        wiersz += 1

        for nazwa, netto, brutto, tekst, opis in pozycje:
            ws.cell(row=wiersz, column=1, value=nazwa).alignment = Alignment(
                vertical="top", wrap_text=True
            )
            komorka_ceny = ws.cell(row=wiersz, column=2, value=formatuj_cene(netto, brutto, tekst))
            komorka_ceny.alignment = Alignment(vertical="top", horizontal="right", wrap_text=True)
            if netto is None:
                komorka_ceny.font = Font(italic=True, color="7F7F7F")
            else:
                komorka_ceny.font = Font(bold=True)

            ws.cell(row=wiersz, column=3, value=opis).alignment = Alignment(
                vertical="top", wrap_text=True
            )

            for kol, wartosc in ((4, netto), (5, brutto)):
                c = ws.cell(row=wiersz, column=kol, value=wartosc)
                c.number_format = '#,##0.00" zł"'
                c.alignment = Alignment(vertical="top", horizontal="right")

            for kol in range(1, len(NAGLOWKI) + 1):
                ws.cell(row=wiersz, column=kol).border = RAMKA
            wiersz += 1

    ostatni = wiersz - 1
    szerokosci = {"A": 62, "B": 20, "C": 95, "D": 15, "E": 15}
    for kolumna, szerokosc in szerokosci.items():
        ws.column_dimensions[kolumna].width = szerokosc

    tabela = Table(
        displayName="DoplatyPolSkone",
        ref=f"A{wiersz_naglowka}:{get_column_letter(len(NAGLOWKI))}{ostatni}",
    )
    tabela.tableStyleInfo = TableStyleInfo(
        name="TableStyleLight1", showRowStripes=True, showColumnStripes=False
    )
    ws.add_table(tabela)

    ws.freeze_panes = f"A{wiersz_naglowka + 1}"
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = f"{wiersz_naglowka}:{wiersz_naglowka}"

    sciezka = "POL-SKONE_drzwi_wewnetrzne_doplaty.xlsx"
    wb.save(sciezka)
    print(f"Zapisano: {sciezka}")
    print(f"Pozycji: {sum(len(p) for _, p in SEKCJE)} w {len(SEKCJE)} sekcjach")


if __name__ == "__main__":
    main()
