# -*- coding: utf-8 -*-
"""Master list of BESS calculator positions - data module."""

CATEGORIES = [
    ("01", "PARAMETRY PROJEKTU", "Parametry wejściowe do skalowania wyceny"),
    ("02", "DOKUMENTACJA PROJEKTOWA", "Projekty, uzgodnienia, dokumentacja powykonawcza"),
    ("03", "POZWOLENIA, UZGODNIENIA I OPINIE", "Pozwolenia, WZ, ppoż, środowisko, OSD"),
    ("04", "BADANIA, ANALIZY I DORADZTWO", "Geologia, analizy, studia przyłączeniowe"),
    ("05", "SPRZĘT GŁÓWNY - MAGAZYN ENERGII (BESS)", "Kontenery/racki, ogniwa, BMS, chłodzenie, gaszenie"),
    ("06", "PCS / INWERTERY / PRZEMIENNIKI MOCY", "PCS, wsparcie PCS, falowniki hybrydowe"),
    ("07", "STACJA TRANSFORMATOROWA / SKID / MVS", "Trafo SN/nN, misa olejowa, stacja skid"),
    ("08", "ROZDZIELNICE I APARATURA ELEKTRYCZNA", "Rozdzielnice AC/DC, aparatura, zabezpieczenia"),
    ("09", "SYSTEMY STEROWANIA I AUTOMATYKI", "EMS, SCADA, BMS, SACU, Smart Logger"),
    ("10", "TELEMECHANIKA I PRZYŁĄCZE DO OSD", "Sterowniki pola, EAZ, strażnik mocy, GPRS"),
    ("11", "OKABLOWANIE DC", "Kable DC, złącza MC4, trasy DC"),
    ("12", "OKABLOWANIE AC nN (0,4 kV)", "Kable AC niskiego napięcia, trasy, koryta"),
    ("13", "OKABLOWANIE SN / MV (średnie napięcie)", "Kable SN, linie kablowe, GPZ"),
    ("14", "TELEKOMUNIKACJA I ŚWIATŁOWÓD", "Światłowód, rury osłonowe, łączność"),
    ("15", "UZIOMIENIE I OCHRONA OD PORAŻENIA", "Uziom kratowy, otokowy, pomiary"),
    ("16", "OCHRONA ODGROMOWA I PRZEPiĘCIOWA", "Iglic, SPD, maszty odgromowe"),
    ("17", "ROBOTY ZIEMNE I FUNDAMENTY", "Wykopy, fundamenty, wymiana gruntu, poduszki"),
    ("18", "INSTALACJE PPOŻ I BEZPIECZEŃSTWO POŻAROWE", "Detekcja, gaszenie, wentylacja pożarowa"),
    ("19", "INFRASTRUKTURA BUDOWLANA I DROGOWA", "Drogi, place, ogrodzenia, bramy"),
    ("20", "MONTAŻ, ROBOCIZNA I LOGISTYKA", "Montaż, dźwig, transport, BHP"),
    ("21", "ROZRUCH, TESTY I KOMISJONING", "FAT, SAT, uruchomienie, szkolenia"),
    ("22", "ZAPLECZE BUDOWY", "Kontenery biurowe, toalety, monitoring"),
    ("23", "PRZYŁĄCZE DO SIECI I MODERNIZACJE OSD", "ZK-SN, modernizacja GPZ, parametryzacja liczników"),
    ("24", "INTEGRACJA Z PV / HYBRYDA / DUB", "Integracja z farmą PV, DUB, ograniczenie eksportu"),
    ("25", "KOSZTY MIĘKKIE I FINANSOWE", "Ubezpieczenia, gwarancje, CAR, rezerwy"),
    ("26", "SERWIS, O&M I OPEX (roczne)", "Przeglądy, monitoring, augmentacja"),
    ("27", "OPCJONALNE / WARUNKOWE", "Pozycje zależne od warunków lokalizacji"),
]

# Each item: (lp_in_category, code, name, unit, qty_formula, unit_price_ref, cost_type, scaling_rule, notes, source, optional)
# scaling_rule: FIXED, PER_MWH, PER_MW, PER_CONTAINER, PER_METER, PER_M2, PER_MONTH, PERCENT_CAPEX, MANUAL
# optional: N=standard, Y=conditional, O=optional add-on

ITEMS = [
    # 01 PARAMETRY
    ("01", 1, "01.01", "Moc zainstalowana BESS", "MW", "MANUAL", 0, "parametr", "MANUAL", "Moc AC systemu", "Wszystkie wyceny", "N"),
    ("01", 2, "01.02", "Pojemność zainstalowana BESS", "MWh", "MANUAL", 0, "parametr", "MANUAL", "Pojemność nominalna", "Wszystkie wyceny", "N"),
    ("01", 3, "01.03", "Czas pracy (duration)", "h", "MANUAL", 0, "parametr", "MANUAL", "MWh/MW", "Branża", "N"),
    ("01", 4, "01.04", "Liczba kontenerów BESS", "szt.", "MANUAL", 0, "parametr", "PER_MWH", "np. 2x5MWh=2 kontenery", "Herby/Huawei", "N"),
    ("01", 5, "01.05", "Liczba PCS / inwerterów", "szt.", "MANUAL", 0, "parametr", "PER_MW", "np. 36 szt. dla 5MW", "Herby", "N"),
    ("01", 6, "01.06", "Napięcie przyłączenia", "kV", "MANUAL", 0, "parametr", "MANUAL", "SN lub nN", "Projekty", "N"),
    ("01", 7, "01.07", "Długość linii SN do ZK/GPZ", "mb", "MANUAL", 0, "parametr", "MANUAL", "Herby: 1735m światłowód", "Herby E3", "N"),
    ("01", 8, "01.08", "Długość kabli AC nN (PCS-trafo)", "mb", "MANUAL", 0, "parametr", "MANUAL", "350m/kontener typ.", "Wycena 1", "N"),
    ("01", 9, "01.09", "Długość ogrodzenia", "mb", "MANUAL", 0, "parametr", "MANUAL", "", "Wyceny", "N"),
    ("01", 10, "01.10", "Powierzchnia placu/manewrowego", "m2", "MANUAL", 0, "parametr", "MANUAL", "", "Wyceny", "N"),
    ("01", 11, "01.11", "Czas realizacji budowy", "mies.", "MANUAL", 6, "parametr", "MANUAL", "Standard 6 mies.", "Wyceny", "N"),
    ("01", 12, "01.12", "Integracja z istniejącą farmą PV", "tak/nie", "MANUAL", 0, "parametr", "MANUAL", "", "Krotoszyn/ZWKiEC", "N"),

    # 02 DOKUMENTACJA
    ("02", 1, "02.01", "MDCP (miejsce dostawy i montażu)", "szt.", 1, 4000, "usługa", "FIXED", "", "Wszystkie wyceny", "N"),
    ("02", 2, "02.02", "Projekt budowlany (PZT/PB)", "szt.", 1, 10000, "usługa", "FIXED", "Brak w wycenie 1 - uzupełnić", "Krotoszyn", "N"),
    ("02", 3, "02.03", "Projekt wykonawczy - branża elektryczna E1", "szt.", 1, 6000, "usługa", "FIXED", "Instalacje BESS, DC/AC", "Herby E1", "N"),
    ("02", 4, "02.04", "Projekt wykonawczy - uziemienie E2", "szt.", 1, 5000, "usługa", "FIXED", "", "Herby E2", "N"),
    ("02", 5, "02.05", "Projekt wykonawczy - telemechanika E3", "szt.", 1, 8000, "usługa", "FIXED", "", "Herby E3", "N"),
    ("02", 6, "02.06", "Projekt wykonawczy - konstrukcja K1 (posadowienie)", "szt.", 1, 5000, "usługa", "FIXED", "", "Herby K1", "N"),
    ("02", 7, "02.07", "Projekt powykonawczy", "szt.", 1, 6000, "usługa", "FIXED", "", "Wszystkie wyceny", "N"),
    ("02", 8, "02.08", "Projekt do OSD / przyłączeniowy", "szt.", 1, 17000, "usługa", "FIXED", "", "Wszystkie wyceny", "N"),
    ("02", 9, "02.09", "Projekt konstrukcyjny (fundamenty, konstrukcje)", "szt.", 1, 5000, "usługa", "FIXED", "", "Wszystkie wyceny", "N"),
    ("02", 10, "02.10", "Projekt ppoż / opinia rzeczoznawcy ppoż", "szt.", 1, 4000, "usługa", "FIXED", "Brak w wycenach 1,2,4", "ZWKiEC", "N"),
    ("02", 11, "02.11", "Projekt CCTV / monitoringu obiektu", "szt.", 1, 53000, "usługa", "FIXED", "Skalowanie wg MW", "Wszystkie wyceny", "O"),
    ("02", 12, "02.12", "HPiT (harmonogram prac i technologii)", "szt.", 1, 1500, "usługa", "FIXED", "", "Wszystkie wyceny", "N"),
    ("02", 13, "02.13", "IWR (instrukcja utrzymania i remontów)", "szt.", 1, 2500, "usługa", "FIXED", "", "Wszystkie wyceny", "N"),
    ("02", 14, "02.14", "Dokumentacja AKPiA / odbiorowa", "szt.", 1, 8000, "usługa", "FIXED", "Brak jako osobna pozycja", "Branża", "N"),
    ("02", 15, "02.15", "Praca biura / wydruki / koordynacja projektowa", "kpl.", 1, 10000, "usługa", "FIXED", "", "Wycena 1", "N"),
    ("02", 16, "02.16", "Projekt EAZ (elektroenergetyczna automatyka zabezpieczeniowa)", "szt.", 1, 15000, "usługa", "FIXED", "Wymagane przez OSD - brak w wycenach", "Herby E3/WP OSD", "N"),
    ("02", 17, "02.17", "Studium przyłączeniowe / analiza kodu sieci (EN 50549)", "szt.", 1, 12000, "usługa", "FIXED", "Brak w wycenach", "Konsolid IPB", "N"),
    ("02", 18, "02.18", "Analiza propagacji pożaru UL 9540A / NFPA 855", "szt.", 1, 25000, "usługa", "FIXED", "Brak w wycenach", "Scope Book Entergy", "Y"),
    ("02", 19, "02.19", "Plan BIM / koordynacja międzybranżowa", "szt.", 1, 8000, "usługa", "FIXED", "Brak w wycenach", "EPC best practice", "O"),

    # 03 POZWOLENIA
    ("03", 1, "03.01", "Zamienne pozwolenia na budowę / aktualizacja PB", "szt.", 1, 12000, "usługa", "FIXED", "", "Wyceny 1,4", "N"),
    ("03", 2, "03.02", "Aktualizacja warunków przyłączenia (WP)", "szt.", 1, 8000, "usługa", "FIXED", "Jeśli zmiana sprzętu", "Wycena 1", "Y"),
    ("03", 3, "03.03", "Uzgodnienie ppoż z rzeczoznawcą", "szt.", 1, 3000, "usługa", "FIXED", "", "Wycena 1", "N"),
    ("03", 4, "03.04", "Decyzja środowiskowa / raport oddziaływania", "szt.", 1, 25000, "usługa", "FIXED", "Brak - duże projekty", "Branża", "Y"),
    ("03", 5, "03.05", "Wpis do rejestru magazynów energii (URE)", "szt.", 1, 5000, "usługa", "FIXED", "Brak w wycenach", "Prawo energetyczne", "N"),
    ("03", 6, "03.06", "Koncesja na wytwarzanie / magazynowanie (URE)", "szt.", 1, 15000, "usługa", "FIXED", "Jeśli wymagana", "Umowa PPA", "Y"),
    ("03", 7, "03.07", "Zgłoszenie robót budowlanych", "szt.", 1, 2000, "usługa", "FIXED", "Drobne instalacje", "Prawo budowlane", "Y"),
    ("03", 8, "03.08", "Uzgodnienia z gestorami sieci (PSE, OSD, gaz, telco)", "szt.", 1, 5000, "usługa", "FIXED", "Brak jako osobna poz.", "Branża", "N"),

    # 04 BADANIA
    ("04", 1, "04.01", "Badanie geotechniczne i opinia geotechniczna", "szt.", 1, 4000, "usługa", "FIXED", "", "Wszystkie wyceny", "N"),
    ("04", 2, "04.02", "Geolog / dodatkowe rozpoznanie gruntu", "kpl.", 1, 5000, "usługa", "FIXED", "", "Wycena 1", "N"),
    ("04", 3, "04.03", "Próby wyrywania / badania nośności gruntu", "szt.", 1, 8000, "usługa", "FIXED", "", "ZWKiEC", "Y"),
    ("04", 4, "04.04", "Pomiar rezystancji uziemienia (odbiór)", "szt.", 1, 3000, "usługa", "FIXED", "Wymagane wg Herby E2", "Herby E2", "N"),
    ("04", 5, "04.05", "Analiza strefy ochrony odgromowej", "szt.", 1, 2500, "usługa", "FIXED", "", "Herby E2", "N"),
    ("04", 6, "04.06", "Studium wykonalności / due diligence techniczne", "szt.", 1, 20000, "usługa", "FIXED", "Opcjonalne na etapie oferty", "Branża", "O"),
    ("04", 7, "04.07", "Audyt energetyczny (hybryda PV+BESS)", "szt.", 1, 8000, "usługa", "FIXED", "", "ZWKiEC", "Y"),

    # 05 SPRZĘT GŁÓWNY BESS
    ("05", 1, "05.01", "Kontener BESS kompletny (ogniwa+BMS+chłodzenie+gaszenie)", "szt.", 1, 0, "materiał", "PER_CONTAINER", "Cena od OEM - np. Huawei LUNA2000-5015", "Wycena 1/Herby", "N"),
    ("05", 2, "05.02", "Moduły bateryjne LiFePO4 / LFP (rack)", "kWh", 1, 0, "materiał", "PER_MWH", "40-55% CAPEX", "Branża", "N"),
    ("05", 3, "05.03", "BMS - Battery Management System", "kpl.", 1, 0, "materiał", "PER_MWH", "W kontenerze lub osobno", "Branża", "N"),
    ("05", 4, "05.04", "RMS - Rack Management System", "kpl.", 1, 0, "materiał", "PER_MWH", "Brak w wycenach", "Scope Book", "N"),
    ("05", 5, "05.05", "System chłodzenia HVAC / thermal management", "kpl.", 1, 0, "materiał", "PER_CONTAINER", "W kontenerze - weryfikować zakres", "Scope Book", "N"),
    ("05", 6, "05.06", "System detekcji i gaszenia pożaru w kontenerze", "kpl.", 1, 0, "materiał", "PER_CONTAINER", "Aerosol/CO/HFC - w Livoltec ujęte", "Scope Book/Herby", "N"),
    ("05", 7, "05.07", "System wentylacji pożarowej / deflagration venting", "kpl.", 1, 0, "materiał", "PER_CONTAINER", "Brak w wycenach", "AES Indiana", "Y"),
    ("05", 8, "05.08", "Remote Shutdown Panel (RSP)", "szt.", 1, 0, "materiał", "PER_CONTAINER", "Brak w wycenach", "Entergy Scope", "N"),
    ("05", 9, "05.09", "Szafa zasilania potrzeb własnych BESS", "szt.", 1, 0, "materiał", "PER_CONTAINER", "W wycenie 1 = 0", "Wycena 1", "N"),
    ("05", 10, "05.10", "Osprzęt kontenera (okablowanie wewn., SPD, drzwi, HVAC aux)", "kpl.", 1, 12000, "materiał", "PER_CONTAINER", "", "ZWKiEC", "N"),
    ("05", 11, "05.11", "Kontener magazynowy / osłonowy pod BESS (jeśli nie integralny)", "kpl.", 1, 13000, "materiał", "PER_CONTAINER", "", "Wyceny", "Y"),
    ("05", 12, "05.12", "Materiały montażowe BESS (śruby, podkładki, trzpienie)", "kpl.", 1, 8000, "materiał", "PER_CONTAINER", "", "ZWKiEC", "N"),
    ("05", 13, "05.13", "Części zamienne OEM (moduły, BMS, wentylatory)", "kpl.", 1, 0, "materiał", "PERCENT_CAPEX", "2-5% CAPEX sprzętu", "EPC best practice", "O"),
    ("05", 14, "05.14", "Gwarancja rozszerzona BESS (ponad standard)", "lata", 0, 0, "usługa", "PER_MWH", "Opcjonalne", "Branża", "O"),

    # 06 PCS
    ("06", 1, "06.01", "PCS / przemiennik mocy dwukierunkowy", "szt.", 1, 0, "materiał", "PER_MW", "np. LUNA2000-213KTL-H0", "Herby/Wycena 1", "N"),
    ("06", 2, "06.02", "PCS Support / stojak / obudowa PCS", "szt.", 1, 0, "materiał", "PER_MW", "6 szt./kontener Huawei", "Herby", "N"),
    ("06", 3, "06.03", "Smart ACU / jednostka sterująca AC", "szt.", 1, 0, "materiał", "FIXED", "1 szt. na instalację", "Herby", "N"),
    ("06", 4, "06.04", "DTS (Distribution Transfer Switch) / przełącznik", "szt.", 1, 0, "materiał", "FIXED", "", "Herby", "Y"),
    ("06", 5, "06.05", "Kompletna oferta PCS+BESS (pakiet OEM)", "kpl.", 1, 0, "materiał", "PER_MWH", "Beein offer Krotoszyn", "Krotoszyn", "N"),
    ("06", 6, "06.06", "Falownik hybrydowy PV+BESS (jeśli hybryda)", "szt.", 1, 10625, "materiał", "MANUAL", "", "ZWKiEC", "Y"),

    # 07 STACJA TRAFO
    ("07", 1, "07.01", "Stacja transformatorowa SN/nN kompletna (MVS/SKID)", "szt.", 1, 636000, "materiał", "FIXED", "MVS5140-LS Herby", "Herby/Wyceny", "N"),
    ("07", 2, "07.02", "Transformator SN/nN", "szt.", 1, 0, "materiał", "FIXED", "W stacji lub osobno", "Krotoszyn", "N"),
    ("07", 3, "07.03", "Misa olejowa / zbiornik wychwytu oleju trafo", "szt.", 1, 13000, "materiał", "FIXED", "Wymagana wg K1 Herby", "Herby K1", "N"),
    ("07", 4, "07.04", "Stacja SKID z rozdzielnią SN", "szt.", 1, 0, "materiał", "FIXED", "", "Wycena 1", "N"),
    ("07", 5, "07.05", "Rozdzielnia SN (pola, wyłączniki, separatory)", "szt.", 1, 6695, "materiał", "FIXED", "", "Krotoszyn", "N"),
    ("07", 6, "07.06", "Rozdzielnica potrzeb własnych 230VAC w ZK-SN", "szt.", 1, 15000, "materiał", "FIXED", "Brak w wycenach", "Herby E3", "N"),
    ("07", 7, "07.07", "Rozdzielnica potrzeb własnych 24VDC w ZK-SN", "szt.", 1, 12000, "materiał", "FIXED", "Brak w wycenach", "Herby E3", "N"),
    ("07", 8, "07.08", "CPT / transformator zasilania obwodów pomocniczych", "szt.", 1, 8000, "materiał", "FIXED", "Brak w wycenach", "Scope Book", "N"),
    ("07", 9, "07.09", "Modernizacja istniejącej stacji trafo (hybryda PV)", "szt.", 1, 0, "materiał", "MANUAL", "Podłączenie do farmy PV", "Krotoszyn", "Y"),

    # 08 ROZDZIELNICE
    ("08", 1, "08.01", "Rozdzielnica AC nN główna", "szt.", 1, 15000, "materiał", "FIXED", "", "Wyceny", "N"),
    ("08", 2, "08.02", "Rozdzielnica AC przy PCS", "szt.", 1, 0, "materiał", "PER_MW", "Ujęte w pakiecie OEM", "Wyceny", "N"),
    ("08", 3, "08.03", "Rozdzielnica DC / string box", "szt.", 1, 0, "materiał", "PER_MW", "", "ZWKiEC", "Y"),
    ("08", 4, "08.04", "Szafa AC BESS / szafa przyłączeniowa", "szt.", 1, 0, "materiał", "FIXED", "", "Wycena 4", "N"),
    ("08", 5, "08.05", "Szafa transfer switch (ATS/transfer)", "szt.", 1, 44307, "materiał", "FIXED", "", "ZWKiEC", "Y"),
    ("08", 6, "08.06", "Aparatura zabezpieczeniowa (wyłączniki, wkładki, RCD)", "kpl.", 1, 0, "materiał", "PER_MW", "", "Branża", "N"),
    ("08", 7, "08.07", "Liczniki energii / pomiar rozliczeniowy", "szt.", 2, 15000, "materiał", "FIXED", "Przedlicznikowy + rozliczeniowy", "Herby E3/OSD", "N"),
    ("08", 8, "08.08", "Złącza kablowe, końcówki, tuleje", "kpl.", 1, 5000, "materiał", "PER_MW", "", "Herby E2", "N"),

    # 09 STEROWANIE
    ("09", 1, "09.01", "EMS - Energy Management System", "szt.", 1, 75000, "usługa", "FIXED", "Esmetric/Advant", "Wyceny", "N"),
    ("09", 2, "09.02", "SCADA / SACU - system nadzoru", "kpl.", 1, 30000, "usługa", "FIXED", "", "Wycena 1", "N"),
    ("09", 3, "09.03", "Szafa SCADA na terenie BESS", "szt.", 1, 25000, "materiał", "FIXED", "", "Herby E3", "N"),
    ("09", 4, "09.04", "Smart Logger / rejestrator danych", "szt.", 1, 1000, "materiał", "FIXED", "", "ZWKiEC", "O"),
    ("09", 5, "09.05", "Oprogramowanie SCADA obiektu / integracja DUB", "kpl.", 1, 173000, "usługa", "FIXED", "Elcont - duży obiekt przem.", "ZWKiEC", "Y"),
    ("09", 6, "09.06", "Konwerter protokołów komunikacyjnych (Modbus/IEC61850)", "szt.", 1, 30000, "materiał", "FIXED", "30-80k PLN wg branży C&I", "Enerad", "Y"),
    ("09", 7, "09.07", "Serwer / switch / router komunikacyjny", "kpl.", 1, 8000, "materiał", "FIXED", "Brak w wycenach", "Scope Book", "N"),
    ("09", 8, "09.08", "Panel HMI lokalny", "szt.", 1, 5000, "materiał", "FIXED", "Brak w wycenach", "Scope Book", "O"),
    ("09", 9, "09.09", "Licencje oprogramowania EMS/SCADA (roczne)", "rok", 1, 10000, "usługa", "FIXED", "OPEX - osobna kategoria też", "Branża", "N"),

    # 10 TELEMECHANIKA
    ("10", 1, "10.01", "Telemechanika komplet (sprzęt + montaż + konfiguracja)", "kpl.", 1, 75000, "usługa", "FIXED", "Apator/B2B", "Wyceny", "N"),
    ("10", 2, "10.02", "Sterownik pola e2TANGO-800 (zabezpieczenia SN)", "szt.", 1, 25000, "materiał", "FIXED", "", "Herby E3", "N"),
    ("10", 3, "10.03", "Sterownik komunikacyjny SO-54SR-901 (Mikronika)", "szt.", 1, 18000, "materiał", "FIXED", "GPRS do OSD", "Herby E3", "N"),
    ("10", 4, "10.04", "Moduł komunikacyjny GPRS/GSM + karta SIM", "szt.", 1, 3000, "materiał", "FIXED", "SIM dostarcza OSD", "Herby E3", "N"),
    ("10", 5, "10.05", "Strażnik mocy wyprodukowanej (AXC F 2152 Phoenix)", "szt.", 1, 12000, "materiał", "FIXED", "Wymagany przez OSD", "Herby E3", "N"),
    ("10", 6, "10.06", "Konfiguracja list sygnałów OSD (TD SA)", "szt.", 1, 8000, "usługa", "FIXED", "", "Herby E3", "N"),
    ("10", 7, "10.07", "Testy telemechaniki z OSD (EPNU, protokoły)", "kpl.", 1, 25000, "usługa", "FIXED", "", "Wyceny", "N"),
    ("10", 8, "10.08", "Szafa komunikacji DUB / PSE", "kpl.", 1, 100000, "materiał", "FIXED", "Rynek mocy / usługi bilansujące", "Wyceny 2,4", "Y"),
    ("10", 9, "10.09", "Kwalifikacja instalacji przed PSE (rynek mocy)", "szt.", 1, 50000, "usługa", "FIXED", "Poza zakresem wyceny 1", "Wycena 1", "Y"),
    ("10", 10, "10.10", "Rejestracja w systemie SOWE / CORE / OSP", "szt.", 1, 5000, "usługa", "FIXED", "Brak w wycenach", "PSE", "Y"),

    # 11 OKABLOWANIE DC
    ("11", 1, "11.01", "Kabel DC kontener-PCS (wewnętrzny i zewnętrzny)", "mb", 1, 0, "materiał", "PER_CONTAINER", "Ujęte w pakiecie OEM często", "Wyceny", "N"),
    ("11", 2, "11.02", "Kabel DC 6mm2 (instalacje rack)", "mb", 1, 3.85, "materiał", "MANUAL", "", "ZWKiEC", "Y"),
    ("11", 3, "11.03", "Złącza MC4 / konektory DC", "szt.", 1, 10, "materiał", "MANUAL", "", "ZWKiEC", "N"),
    ("11", 4, "11.04", "Trasy kablowe DC (koryta, drabinki, rury)", "mb", 1, 30, "materiał", "MANUAL", "", "Krotoszyn", "N"),
    ("11", 5, "11.05", "Oznakowanie i tabliczki tras DC", "kpl.", 1, 2000, "materiał", "FIXED", "Brak w wycenach", "Branża", "N"),

    # 12 OKABLOWANIE AC nN
    ("12", 1, "12.01", "Kabel AC YAKXS/YAKY 1x400/240 mm2 (PCS-trafo)", "mb", 1, 40, "materiał", "MANUAL", "350m/kontener", "Wycena 1", "N"),
    ("12", 2, "12.02", "Kabel AC YKY/YAKY mniejsze przekroje", "mb", 1, 6.5, "materiał", "MANUAL", "", "ZWKiEC", "N"),
    ("12", 3, "12.03", "Trasa kablowa AC (wykopy, koryta, rury, kanały)", "mb", 1, 20, "materiał", "MANUAL", "", "Wyceny", "N"),
    ("12", 4, "12.04", "Uchwyty i elementy montażowe tras kablowych", "kpl.", 1, 10000, "materiał", "PER_MW", "", "Wyceny", "N"),
    ("12", 5, "12.05", "Przekopy pod kable AC", "mb", 1, 50, "usługa", "MANUAL", "", "Wyceny", "N"),
    ("12", 6, "12.06", "Kanały kablowe betonowe / prefabrykowane", "mb", 1, 350, "materiał", "MANUAL", "Poza zakresem wyceny 1", "Wycena 1", "Y"),
    ("12", 7, "12.07", "Studzienki kablowe / SZK", "szt.", 1, 3500, "materiał", "MANUAL", "Brak w wycenach", "Branża", "Y"),
    ("12", 8, "12.08", "Przewody sterownicze (DY, YStY, HDGs, UTP)", "mb", 1, 3, "materiał", "MANUAL", "", "ZWKiEC", "N"),
    ("12", 9, "12.09", "Bednarka uziemiająca w trasach (FeZn 25x4)", "mb", 1, 6.5, "materiał", "MANUAL", "", "ZWKiEC", "N"),

    # 13 OKABLOWANIE SN
    ("13", 1, "13.01", "Kabel SN XRUHAKXS 1x240/120/70 mm2", "mb", 1, 52, "materiał", "MANUAL", "", "Wyceny", "N"),
    ("13", 2, "13.02", "Kabel SN YKXS alternatywny", "mb", 1, 127, "materiał", "MANUAL", "", "ZWKiEC", "N"),
    ("13", 3, "13.03", "Głowice kablowe SN", "kpl.", 2, 8000, "materiał", "FIXED", "Brak w wycenach", "Branża", "N"),
    ("13", 4, "13.04", "Oprawa kablowa / mufy SN", "szt.", 1, 5000, "materiał", "MANUAL", "Brak w wycenach", "Branża", "Y"),
    ("13", 5, "13.05", "Przekopy / roboty ziemne pod kabel SN", "mb", 1, 70, "usługa", "MANUAL", "", "Krotoszyn", "N"),
    ("13", 6, "13.06", "Modernizacja GPZ / dodatkowe pole SN w ZK", "szt.", 1, 500000, "materiał", "MANUAL", "0.3-1.0 mln PLN/MWh", "Umowa PPA", "Y"),
    ("13", 7, "13.07", "Złącze kablowe ZK-SN (kompletne)", "szt.", 1, 150000, "materiał", "FIXED", "Zakres inwestora/OSD", "Herby E3", "Y"),

    # 14 TELEKOMUNIKACJA
    ("14", 1, "14.01", "Światłowód jednomodowy 12J (SCADA-ZK-SN)", "mb", 1, 8, "materiał", "MANUAL", "Herby: 1735m", "Herby E3", "N"),
    ("14", 2, "14.02", "Rura osłonowa RHDPE 40/3,7 pod światłowód", "mb", 1, 15, "materiał", "MANUAL", "", "Herby E3", "N"),
    ("14", 3, "14.03", "Kabel FTP/UTP kat.5e/6 (komunikacja lokalna)", "mb", 1, 3, "materiał", "MANUAL", "", "Wyceny", "N"),
    ("14", 4, "14.04", "Przeciski sterowane / przewierty pod drogami", "mb", 1, 95, "materiał", "MANUAL", "", "ZWKiEC", "Y"),
    ("14", 5, "14.05", "Przewierty w ścianach fundamentów / stacji", "kpl.", 1, 650, "usługa", "MANUAL", "", "Krotoszyn", "N"),
    ("14", 6, "14.06", "Patch panel / przełączniki sieciowe w szafie SCADA", "kpl.", 1, 3000, "materiał", "FIXED", "Brak w wycenach", "Branża", "N"),

    # 15 UZIOMIENIE
    ("15", 1, "15.01", "Uziom kratowy FeZn 40x5 (poziomy)", "mb", 1, 12.46, "materiał", "MANUAL", "250m Herby", "Herby E2", "N"),
    ("15", 2, "15.02", "Uziom otokowy ogrodzenia FeZn 25x4", "mb", 1, 12, "materiał", "MANUAL", "200m Herby", "Herby E2", "N"),
    ("15", 3, "15.03", "Pręty uziomowe pionowe Fe/Zn fi16 L=1,5m", "szt.", 1, 39.79, "materiał", "MANUAL", "", "Wyceny", "N"),
    ("15", 4, "15.04", "Złączki, groty, pobijaki uziomowe", "kpl.", 1, 500, "materiał", "FIXED", "", "Wyceny", "N"),
    ("15", 5, "15.05", "Złącza do taśmy FeZn B=50mm", "szt.", 1, 12.93, "materiał", "MANUAL", "", "Wyceny", "N"),
    ("15", 6, "15.06", "Taśma FeZn 40x5 (połączenia wyrównawcze)", "mb", 1, 12.46, "materiał", "MANUAL", "", "Wyceny", "N"),
    ("15", 7, "15.07", "Uziom kompletny kuty Cu/St fi14,2 (iglice)", "szt.", 1, 0, "materiał", "MANUAL", "Przy iglicach - Herby", "Herby E2", "N"),
    ("15", 8, "15.08", "Płaskowniki połączeniowe FeZn (kontener-uziom)", "kpl.", 1, 3000, "materiał", "PER_CONTAINER", "", "Herby E2", "N"),
    ("15", 9, "15.09", "Pomiar rezystancji uziemienia (wykonanie + protokół)", "szt.", 1, 3000, "usługa", "FIXED", "", "Herby E2", "N"),
    ("15", 10, "15.10", "Odtworzenie powłoki cynkowej po wierceniu", "kpl.", 1, 2000, "usługa", "FIXED", "", "Herby E2", "N"),

    # 16 ODGROMOWA
    ("16", 1, "16.01", "Maszt odgromowy Al L=8-9m", "szt.", 1, 1804, "materiał", "MANUAL", "2 szt. Herby", "Herby E2", "N"),
    ("16", 2, "16.02", "Fundament pod maszt odgromowy fi400", "szt.", 1, 2205, "materiał", "MANUAL", "", "Wyceny", "N"),
    ("16", 3, "16.03", "Ograniczniki przepięć SPD (AC i DC)", "kpl.", 1, 8000, "materiał", "PER_MW", "Brak jako osobna poz.", "Branża", "N"),
    ("16", 4, "16.04", "Izolacja iglic odgromowych (4m)", "szt.", 1, 3000, "materiał", "MANUAL", "Wymóg Herby E2 rev02", "Herby E2", "N"),
    ("16", 5, "16.05", "Analiza stref ochrony LPS", "szt.", 1, 2500, "usługa", "FIXED", "W projekcie E2", "Herby E2", "N"),

    # 17 ROBOTY ZIEMNE
    ("17", 1, "17.01", "Stopa fundamentowa pod kontener BESS (SF.1-SF.4)", "szt.", 1, 1100, "materiał", "PER_CONTAINER", "24 stóp w wycenie 1", "Wycena 1/Herby", "N"),
    ("17", 2, "17.02", "Stopa fundamentowa pod SKID/PCS", "szt.", 1, 900, "materiał", "PER_MW", "8 szt. w wycenie 1", "Wycena 1", "N"),
    ("17", 3, "17.03", "Fundament pod PCS / DTS (komplet)", "szt.", 1, 2000, "usługa", "PER_MW", "", "Wycena 1", "N"),
    ("17", 4, "17.04", "Płyta fundamentowa pod stację MVS (żelbet)", "kpl.", 1, 80000, "materiał", "FIXED", "Z misą olejową", "Herby K1", "N"),
    ("17", 5, "17.05", "Misa prefabrykowana betonowa pod SKID", "szt.", 1, 13000, "materiał", "FIXED", "", "Wycena 1", "Y"),
    ("17", 6, "17.06", "Wymiana podłoża gruntowego (nasypy, poduszka kruszywowa)", "m3", 1, 180, "usługa", "MANUAL", "40cm kruszywo 0-31,5", "Herby K1", "Y"),
    ("17", 7, "17.07", "Podbudowa piaskowa pod kontener techniczny", "m3", 1, 120, "materiał", "FIXED", "40cm min.", "Herby K1", "N"),
    ("17", 8, "17.08", "Płyty drogowe pod kontener techniczny", "szt.", 4, 800, "materiał", "FIXED", "300x150x15cm", "Herby K1", "N"),
    ("17", 9, "17.09", "Koparka / roboty ziemne (wynajem)", "dzień", 1, 1800, "usługa", "MANUAL", "", "Wycena 1", "N"),
    ("17", 10, "17.10", "Usunięcie humusu i wywóz", "tona", 1, 55, "usługa", "MANUAL", "", "ZWKiEC", "Y"),
    ("17", 11, "17.11", "Wzmocnienie podłoża pod drogą (geokrata/geowłóknina)", "m2", 1, 15, "materiał", "MANUAL", "", "Krotoszyn", "Y"),
    ("17", 12, "17.12", "Odwodnienie wykopu / odwodnienie terenu", "kpl.", 1, 15000, "usługa", "FIXED", "Brak w wycenach", "Herby K1", "Y"),
    ("17", 13, "17.13", "Zasypka i zagęszczenie po fundamentach", "m3", 1, 80, "usługa", "MANUAL", "Is>=0.98", "Herby K1", "N"),
    ("17", 14, "17.14", "Geowłóknina separacyjna", "m2", 1, 2.6, "materiał", "MANUAL", "", "ZWKiEC", "Y"),
    ("17", 15, "17.15", "Transport fundamentów prefabrykowanych", "szt.", 1, 12000, "usługa", "FIXED", "", "Wycena 1", "Y"),

    # 18 PPOŻ
    ("18", 1, "18.01", "System ppoż komplet (detekcja+gaszenie+alarm)", "kpl.", 1, 230000, "materiał", "PER_MWH", "Ujęte w Livoltec", "Wycena 4", "N"),
    ("18", 2, "18.02", "Czujki dymu/ciepła/CO w pomieszczeniach technicznych", "szt.", 1, 800, "materiał", "FIXED", "Poza kontenerem OEM", "Scope Book", "Y"),
    ("18", 3, "18.03", "Instalacja hydrantowa / kolumna strażacka", "szt.", 1, 15000, "materiał", "FIXED", "Wymóg AHJ", "Scope Book", "Y"),
    ("18", 4, "18.04", "Plan awaryjny / procedury gaszenia (dokumentacja)", "szt.", 1, 5000, "usługa", "FIXED", "Brak w wycenach", "NFPA 855", "N"),
    ("18", 5, "18.05", "Zgłoszenie instalacji ppoż do PSP", "szt.", 1, 3000, "usługa", "FIXED", "", "Branża", "N"),

    # 19 INFRASTRUKTURA
    ("19", 1, "19.01", "Ogrodzenie docelowe (siatka/panel)", "mb", 1, 90, "materiał", "MANUAL", "90-150 PLN/mb", "Wyceny", "N"),
    ("19", 2, "19.02", "Brama wjazdowa z kontaktronem", "szt.", 1, 4000, "materiał", "FIXED", "", "Wyceny", "N"),
    ("19", 3, "19.03", "Furtka", "szt.", 1, 1500, "materiał", "FIXED", "", "Wyceny", "N"),
    ("19", 4, "19.04", "Plac manewrowy / utwardzenie (kruszywo)", "m2", 1, 110, "materiał", "MANUAL", "", "Wyceny", "N"),
    ("19", 5, "19.05", "Droga dojazdowa wewnętrzna", "mb", 1, 500, "materiał", "MANUAL", "Poza zakresem wyceny 1", "Krotoszyn", "Y"),
    ("19", 6, "19.06", "Zjazd z drogi publicznej z przepustem", "szt.", 1, 35000, "usługa", "FIXED", "Poza zakresem wyceny 1", "Wyceny", "Y"),
    ("19", 7, "19.07", "Kostka brukowa wokół stacji trafo", "m2", 1, 150, "materiał", "MANUAL", "", "Wycena 1", "O"),
    ("19", 8, "19.08", "Ogrodzenie tymczasowe + transport", "kpl.", 1, 0, "usługa", "MANUAL", "", "Wyceny", "O"),
    ("19", 9, "19.09", "Oświetlenie terenu (słupy + oprawy LED)", "szt.", 1, 5500, "materiał", "MANUAL", "4-6 słupów", "Wyceny", "N"),
    ("19", 10, "19.10", "Montaż oświetlenia (robocizna)", "kpl.", 1, 7000, "usługa", "FIXED", "", "Wycena 1", "N"),
    ("19", 11, "19.11", "Stacja pogodowa + pyranometr", "szt.", 1, 7220, "materiał", "FIXED", "Przy hybrydzie PV", "Wyceny", "Y"),
    ("19", 12, "19.12", "Wykonanie skarpy / niwelacja terenu", "m2", 1, 50, "usługa", "MANUAL", "", "Krotoszyn", "Y"),
    ("19", 13, "19.13", "Odwodnienie powierzchniowe (rowy, wpusty)", "mb", 1, 200, "materiał", "MANUAL", "Brak w wycenach", "Scope Book", "Y"),

    # 20 MONTAŻ
    ("20", 1, "20.01", "Robocizna główna montaż BESS (elektrycy)", "kpl.", 1, 280000, "usługa", "PER_MWH", "Skaluje się z pojemnością", "Wyceny", "N"),
    ("20", 2, "20.02", "Wynajem dźwigu z dojazdem", "szt.", 1, 20000, "usługa", "FIXED", "", "Wycena 1", "N"),
    ("20", 3, "20.03", "Transport urządzeń i materiałów (dodatkowy)", "kpl.", 1, 30000, "usługa", "PER_MWH", "", "Wyceny", "N"),
    ("20", 4, "20.04", "BHP + sprzęt ochronny", "kpl.", 1, 8000, "usługa", "FIXED", "", "Wyceny", "N"),
    ("20", 5, "20.05", "Kierownik budowy", "szt.", 1, 3000, "usługa", "PER_MONTH", "Skalowanie wg MW", "Wyceny", "N"),
    ("20", 6, "20.06", "Geodeta (tyczenie + inwentaryzacja powyk.)", "szt.", 1, 3800, "usługa", "PER_MW", "", "Wyceny", "N"),
    ("20", 7, "20.07", "Nadzór elektryczny / kierownik robót elektrycznych", "msc", 1, 8000, "usługa", "PER_MONTH", "Brak w wycenach", "Branża", "N"),
    ("20", 8, "20.08", "Nadzór konstrukcyjny", "msc", 1, 6000, "usługa", "PER_MONTH", "Opcjonalny", "Wycena 1", "O"),
    ("20", 9, "20.09", "Zabezpieczenie i regulacja wysokościowa infrastruktury podziemnej", "szt.", 1, 8000, "usługa", "FIXED", "", "Krotoszyn", "Y"),

    # 21 ROZRUCH
    ("21", 1, "21.01", "Uruchomienie BESS / commissioning OEM", "szt.", 1, 45000, "usługa", "FIXED", "Często w pakiecie OEM", "Krotoszyn", "N"),
    ("21", 2, "21.02", "Testy FAT (Factory Acceptance Test)", "szt.", 1, 6375, "usługa", "FIXED", "", "Wyceny", "N"),
    ("21", 3, "21.03", "Testy SAT (Site Acceptance Test)", "szt.", 1, 6375, "usługa", "FIXED", "", "Wyceny", "N"),
    ("21", 4, "21.04", "Uruchomienie: testy zakładu, EPNU, protokoły", "kpl.", 1, 25000, "usługa", "FIXED", "Paweł Turlej", "Wyceny", "N"),
    ("21", 5, "21.05", "Udział w odbiorach + szkolenie operatorów", "kpl.", 1, 4464, "usługa", "FIXED", "", "Krotoszyn", "N"),
    ("21", 6, "21.06", "Testy wydajnościowe / capacity test", "szt.", 1, 15000, "usługa", "FIXED", "Brak w wycenach", "Scope Book", "N"),
    ("21", 7, "21.07", "Testy kodu sieci (EN 50549) / anti-islanding", "szt.", 1, 20000, "usługa", "FIXED", "Brak w wycenach", "Branża", "N"),
    ("21", 8, "21.08", "Dokumentacja rozruchowa / protokoły pomiarowe", "kpl.", 1, 5000, "usługa", "FIXED", "", "Branża", "N"),

    # 22 ZAPLECZE
    ("22", 1, "22.01", "Kontener biurowy/magazynowy (wynajem)", "msc", 1, 700, "usługa", "PER_MONTH", "6 mies. standard", "Wyceny", "N"),
    ("22", 2, "22.02", "Transport kontenera biurowego", "szt.", 1, 800, "usługa", "FIXED", "", "Wyceny", "N"),
    ("22", 3, "22.03", "Toaleta przenośna (ToiToi)", "msc", 1, 500, "usługa", "PER_MONTH", "", "Wyceny", "N"),
    ("22", 4, "22.04", "Transport ToiToi", "szt.", 1, 300, "usługa", "FIXED", "", "Wyceny", "N"),
    ("22", 5, "22.05", "Kontener na śmieci (3 szt./1MW)", "szt.", 3, 1500, "usługa", "PER_MW", "", "Wyceny", "N"),
    ("22", 6, "22.06", "Kamera mobilna / monitoring budowy", "msc", 1, 1800, "usługa", "PER_MONTH", "", "Wyceny", "O"),
    ("22", 7, "22.07", "Kontener na części zamienne (magazyn)", "msc", 1, 500, "usługa", "PER_MONTH", "Brak w wycenach", "Herby K1", "O"),

    # 23 PRZYŁĄCZE
    ("23", 1, "23.01", "Podłączenie na ZK/SN (robocizna po stronie inwestora)", "kpl.", 1, 14000, "usługa", "FIXED", "", "Wyceny", "N"),
    ("23", 2, "23.02", "Parametryzacja liczników", "szt.", 1, 500, "usługa", "FIXED", "", "Wyceny", "N"),
    ("23", 3, "23.03", "Opłata przyłączeniowa OSD (jeśli po stronie inwestora)", "szt.", 1, 0, "usługa", "MANUAL", "Bardzo zmienna", "OSD", "Y"),
    ("23", 4, "23.04", "Modernizacja istniejącego ZK-SN", "szt.", 1, 0, "materiał", "MANUAL", "Zakres OSD", "Herby", "Y"),
    ("23", 5, "23.05", "Światłowód do GPZ (jeśli osobny od BESS)", "mb", 1, 8, "materiał", "MANUAL", "", "Krotoszyn", "Y"),

    # 24 INTEGRACJA PV
    ("24", 1, "24.01", "Integracja z istniejącą farmą PV (okablowanie, sterowanie)", "kpl.", 1, 50000, "usługa", "FIXED", "", "Krotoszyn", "Y"),
    ("24", 2, "24.02", "Ograniczenie mocy eksportu / curtailment", "kpl.", 1, 15000, "usługa", "FIXED", "", "Wycena 4", "Y"),
    ("24", 3, "24.03", "Sondy / czujniki integracji z DUB", "kpl.", 1, 68617, "materiał", "FIXED", "Duży obiekt przem.", "ZWKiEC", "Y"),
    ("24", 4, "24.04", "Arbitraż cenowy - konfiguracja EMS", "szt.", 1, 10000, "usługa", "FIXED", "W pakiecie EMS", "Krotoszyn", "O"),
    ("24", 5, "24.05", "Strażnik mocy pobieranej (peak shaving)", "szt.", 1, 12000, "materiał", "FIXED", "C&I", "Krotoszyn", "Y"),
    ("24", 6, "24.06", "UPS zasilanie rezerwowe SCADA (min. 100Ah, 4A)", "kpl.", 1, 2560, "usługa", "FIXED", "", "ZWKiEC", "N"),

    # 25 KOSZTY MIĘKKIE
    ("25", 1, "25.01", "Budżet na poprawki / nieprzewidziane (budowlane)", "szt.", 1, 40000, "usługa", "PER_MW", "Skalowanie wg MW", "Wyceny", "N"),
    ("25", 2, "25.02", "Ubezpieczenie CAR (all-risk budowy)", "kpl.", 1, 20000, "usługa", "PERCENT_CAPEX", "0.18% oferty", "Wycena 1", "N"),
    ("25", 3, "25.03", "Gwarancja należytego wykonania umowy (5%)", "kpl.", 1, 0, "usługa", "PERCENT_CAPEX", "Gwarancja ubezp. - koszt", "Wyceny", "Y"),
    ("25", 4, "25.04", "Koszty finansowania / odsetki budowy", "kpl.", 1, 0, "usługa", "PERCENT_CAPEX", "Opcjonalne", "Branża", "O"),
    ("25", 5, "25.05", "Rezerwa techniczna / contingency", "kpl.", 1, 0, "usługa", "PERCENT_CAPEX", "10-15% CAPEX", "GHD/Ember", "N"),
    ("25", 6, "25.06", "Doradztwo prawne (EPC, koncesja, umowy)", "kpl.", 1, 15000, "usługa", "FIXED", "Brak w wycenach", "Umowa PPA", "O"),
    ("25", 7, "25.07", "Doradztwo finansowe / model inwestycyjny", "kpl.", 1, 20000, "usługa", "FIXED", "Brak w wycenach", "Umowa PPA", "O"),
    ("25", 8, "25.08", "Materiał drobny start", "kpl.", 1, 20000, "materiał", "FIXED", "", "Wyceny", "N"),
    ("25", 9, "25.09", "Materiał drobny domówienia", "kpl.", 1, 6000, "materiał", "FIXED", "", "Wyceny", "N"),
    ("25", 10, "25.10", "Materiał sypki (piasek, cement)", "kpl.", 1, 10000, "materiał", "FIXED", "", "Wyceny", "N"),

    # 26 OPEX
    ("26", 1, "26.01", "Przeglądy gwarancyjne / serwis roczny BESS", "rok", 1, 0, "usługa", "PERCENT_CAPEX", "2% CAPEX/rok", "Ember/Branża", "N"),
    ("26", 2, "26.02", "Monitoring zdalny 24/7", "rok", 1, 12000, "usługa", "FIXED", "", "Branża", "N"),
    ("26", 3, "26.03", "Ubezpieczenie OC/majątkowe (roczne)", "rok", 1, 0, "usługa", "PERCENT_CAPEX", "0.5% wartości/rok", "Vexenergy", "N"),
    ("26", 4, "26.04", "Augmentacja baterii (rezerwa na lata 8-12)", "kpl.", 1, 0, "materiał", "PER_MWH", "4% ESS/rok rezerwy", "Umowa PPA", "N"),
    ("26", 5, "26.05", "Aktualizacje firmware BMS/EMS", "rok", 1, 7500, "usługa", "FIXED", "", "Vexenergy", "N"),
    ("26", 6, "26.06", "Koszt zużycia własnego (HVAC, aux)", "rok", 1, 5000, "usługa", "PER_MWH", "", "Branża", "N"),
    ("26", 7, "26.07", "Opłaty sieciowe związane z BESS", "rok", 1, 0, "usługa", "MANUAL", "Zależne od taryfy", "Branża", "N"),
    ("26", 8, "26.08", "Koszt tradingu / zarządzania energią", "rok", 1, 0, "usługa", "MANUAL", "Jeśli outsourcing", "Branża", "O"),

    # 27 OPCJONALNE
    ("27", 1, "27.01", "BESS + PV hybryda (moduły, konstrukcje, falowniki)", "kpl.", 1, 0, "materiał", "MANUAL", "Cały zakres PV", "ZWKiEC", "Y"),
    ("27", 2, "27.02", "Cyberbezpieczeństwo SCADA (IEC 62443)", "kpl.", 1, 30000, "usługa", "FIXED", "Brak w wycenach", "Entergy Scope", "O"),
    ("27", 3, "27.03", "Fizyczne zabezpieczenie (CCTV stałe, alarm, ochrona)", "kpl.", 1, 80000, "materiał", "FIXED", "", "Impel oferta", "O"),
    ("27", 4, "27.04", "Degradacja / plan wycofania (decommissioning)", "kpl.", 1, 50000, "usługa", "PER_MWH", "Brak w wycenach", "Scope Book", "O"),
    ("27", 5, "27.05", "System wczesnego wykrywania thermal runaway (czujniki gazów)", "kpl.", 1, 25000, "materiał", "PER_CONTAINER", "Brak w wycenach", "AES Indiana", "Y"),
    ("27", 6, "27.06", "Chłodzenie cieczowe zewnętrzne (duże systemy)", "kpl.", 1, 0, "materiał", "PER_MWH", ">20MWh", "Scope Book", "Y"),
    ("27", 7, "27.07", "Budowa GPZ / nowa stacja sieciowa PSE", "szt.", 1, 0, "materiał", "MANUAL", "Skrajnie drogie", "GHD", "Y"),
    ("27", 8, "27.08", "Magazyn części zamiennych (kontener + wyposażenie)", "kpl.", 1, 25000, "materiał", "FIXED", "", "Herby K1", "O"),
    ("27", 9, "27.09", "Testy wytrzymałościowe / seismic (strefy sejsmiczne)", "szt.", 1, 20000, "usługa", "FIXED", "Brak w wycenach", "Scope Book", "Y"),
    ("27", 10, "27.10", "Wymiana gruntu pod fundamentami (pełna wymiana)", "m3", 1, 250, "usługa", "MANUAL", "Poza zakresem wyceny 1", "Wycena 1", "Y"),
]

CONDITIONAL_ITEMS = [
    ("Przyłączenie SN > 1 km od ZK", "Dodać: kable SN, przekopy, studzienki, ewentualnie GPZ", "13.01-13.07, 23.03"),
    ("Grunty słabe / nasypy", "Dodać: wymiana podłoża, geowłóknina, wzmocnienie, odwodnienie", "17.06, 17.11, 17.12"),
    ("Rynek mocy / usługi bilansujące PSE", "Dodać: szafa DUB, kwalifikacja PSE, rejestracja SOWE", "10.08-10.10"),
    ("Hybryda z farmą PV", "Dodać: integracja PV, strażnik mocy, ograniczenie eksportu, falowniki", "24.01-24.05, 27.01"),
    ("Brak drogi dojazdowej", "Dodać: droga, zjazd, plac manewrowy", "19.04-19.06"),
    ("Wymogi PSP / duża pojemność (>10 MWh)", "Dodać: analiza UL9540A, hydranty, plan awaryjny", "02.18, 18.02-18.03"),
    ("OSD wymaga modernizacji ZK", "Dodać: modernizacja GPZ, nowe pole SN, ZK-SN", "13.06-13.07"),
    ("Odległość od OSD > 5 km", "Dodać: światłowód, GPRS backup, ewentualnie radiolink", "14.01-14.02"),
    ("Finansowanie bankowe", "Dodać: CAR, gwarancje, ubezpieczenie, doradztwo", "25.02-25.07"),
    ("C&I < 1 MWh (behind-the-meter)", "Wyższy koszt/kWh, więcej integracji z istniejącą instalacją", "24.01, 09.06"),
    ("Utility-scale > 50 MWh", "Dodać: GPZ, linie SN długie, cybersec, security, więcej kontenerów", "27.02-27.07"),
    ("Augmentacja w cyklu życia", "Rezerwa 15-25% CAPEX baterii na lata 8-15", "26.04"),
]

REFERENCE_PRICES = [
    ("2 MW / 4 MWh", "1.6-3.0 mln PLN", "800-750 tys PLN/MWh", "Umowa PPA / Ember"),
    ("5 MW / 10 MWh", "6-12 mln PLN", "600-1200 tys PLN/MWh", "Wycena Herby (Huawei)"),
    ("5 MW / 20 MWh", "10-12 mln PLN", "500-600 tys PLN/MWh", "Wycena 1 (ADATEX)"),
    ("5 MW / 20 MWh", "10-12 mln PLN", "500-600 tys PLN/MWh", "Krotoszyn (Beein)"),
    ("4 MW / 8.96 MWh", "8.9 mln PLN", "993 tys PLN/MWh", "Wycena 4 (Livoltec)"),
    ("0.5 MW / 0.75 MWh", "3.1 mln PLN", "4200 tys PLN/MWh", "ZWKiEC (PV+BESS)"),
    ("100 MW / 400 MWh", "920-1280 mln PLN", "2300-3200 tys PLN/MWh", "Umowa PPA H1 2026"),
]
