# -*- coding: utf-8 -*-
"""Generate BESS calculator Excel and Word files."""
import os
from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from bess_items_data import CATEGORIES, ITEMS, CONDITIONAL_ITEMS, REFERENCE_PRICES

OUT_DIR = "/workspace/output"
os.makedirs(OUT_DIR, exist_ok=True)

HEADER_FILL = PatternFill("solid", fgColor="1F4E79")
SUBHEADER_FILL = PatternFill("solid", fgColor="D6E4F0")
CAT_FILL = PatternFill("solid", fgColor="2E75B6")
INPUT_FILL = PatternFill("solid", fgColor="FFF2CC")
OPTIONAL_FILL = PatternFill("solid", fgColor="FCE4D6")
COND_FILL = PatternFill("solid", fgColor="E2EFDA")
THIN = Side(style="thin", color="AAAAAA")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def style_header_row(ws, row, ncol, fill=HEADER_FILL):
    for c in range(1, ncol + 1):
        cell = ws.cell(row=row, column=c)
        cell.fill = fill
        cell.font = Font(bold=True, color="FFFFFF", size=10)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = BORDER


def auto_width(ws, min_w=8, max_w=55):
    for col in ws.columns:
        letter = get_column_letter(col[0].column)
        length = max((len(str(c.value)) if c.value else 0) for c in col)
        ws.column_dimensions[letter].width = min(max(length + 2, min_w), max_w)


def build_excel():
    wb = Workbook()

    # --- Sheet 1: PARAMETRY ---
    ws_p = wb.active
    ws_p.title = "PARAMETRY"
    params = [
        ("Nazwa parametru", "Wartość", "J.m.", "Uwagi"),
        ("Moc BESS", 5.0, "MW", "Moc AC zainstalowana"),
        ("Pojemność BESS", 10.0, "MWh", "Pojemność nominalna"),
        ("Duration (czas pracy)", 2.0, "h", "Automatycznie: MWh/MW"),
        ("Liczba kontenerów BESS", 2, "szt.", "np. 2x 5MWh"),
        ("Liczba PCS", 10, "szt.", "Zależne od OEM"),
        ("Napięcie przyłączenia", "SN 15kV", "-", "SN lub nN"),
        ("Długość kabli AC nN", 700, "mb", "PCS do trafo"),
        ("Długość kabli SN", 90, "mb", "Trafo do ZK"),
        ("Długość światłowodu", 200, "mb", "SCADA do ZK"),
        ("Długość ogrodzenia", 240, "mb", ""),
        ("Powierzchnia placu", 400, "m2", ""),
        ("Czas budowy", 6, "mies.", ""),
        ("Integracja z PV", "NIE", "-", "TAK/NIE"),
        ("Rynek mocy / PSE", "NIE", "-", "TAK/NIE"),
        ("Modernizacja ZK wymagana", "NIE", "-", "TAK/NIE"),
        ("Słabe grunty / nasypy", "NIE", "-", "TAK/NIE"),
        ("Droga dojazdowa wymagana", "NIE", "-", "TAK/NIE"),
        ("Narzut usługi %", 25, "%", ""),
        ("Narzut materiał %", 11, "%", ""),
        ("Marża %", 0, "%", "Opcjonalnie"),
        ("Rezerwa techniczna %", 10, "%", "Contingency"),
        ("Stawka VAT %", 23, "%", ""),
    ]
    for r, row in enumerate(params, 1):
        for c, val in enumerate(row, 1):
            cell = ws_p.cell(row=r, column=c, value=val)
            cell.border = BORDER
            if r == 1:
                cell.fill = HEADER_FILL
                cell.font = Font(bold=True, color="FFFFFF")
            elif c == 2 and r > 1:
                cell.fill = INPUT_FILL
    ws_p["E1"] = "Komórki żółte = edytuj"
    ws_p["E1"].font = Font(italic=True, color="7F6000")
    auto_width(ws_p)

    # Named references for formulas (row positions)
    # B2=Moc, B3=Pojemnosc, B4=Duration, B5=Kontenery, B6=PCS, B13=Czas budowy
    # B19=Narzut usługi, B20=Narzut materiał, B22=Rezerwa, B23=VAT

    # --- Sheet 2: KALKULATOR ---
    ws = wb.create_sheet("KALKULATOR")
    headers = [
        "Lp", "Kod", "Kategoria", "Nazwa pozycji", "J.m.", "Ilość",
        "Cena jedn. [PLN]", "Wartość [PLN]", "Typ", "Reguła skalowania",
        "Opcjonalna", "Uwagi / źródło", "Status", "Notatki własne"
    ]
    for c, h in enumerate(headers, 1):
        ws.cell(row=1, column=c, value=h)
    style_header_row(ws, 1, len(headers))

    cat_map = {c[0]: c[1] for c in CATEGORIES}
    row = 2
    lp = 0
    for item in ITEMS:
        cat_code, seq, code, name, unit, qty, price, ctype, scaling, notes, source, optional = item
        lp += 1
        cat_name = cat_map.get(cat_code, "")
        fill = OPTIONAL_FILL if optional == "Y" else (COND_FILL if optional == "O" else None)

        # Quantity formula based on scaling rule
        if scaling == "FIXED":
            qty_formula = qty if isinstance(qty, (int, float)) else 1
        elif scaling == "PER_MWH":
            qty_formula = f"=PARAMETRY!$B$3*{qty if isinstance(qty,(int,float)) and qty else 1}"
        elif scaling == "PER_MW":
            qty_formula = f"=PARAMETRY!$B$2*{qty if isinstance(qty,(int,float)) and qty else 1}"
        elif scaling == "PER_CONTAINER":
            qty_formula = "=PARAMETRY!$B$5"
        elif scaling == "PER_MONTH":
            qty_formula = "=PARAMETRY!$B$13"
        elif scaling == "PERCENT_CAPEX":
            qty_formula = 1
        elif scaling == "MANUAL":
            qty_formula = qty if isinstance(qty, (int, float)) else 0
        else:
            qty_formula = qty

        values = [lp, code, cat_name, name, unit, qty_formula, price, None, ctype, scaling, optional, f"{notes} | {source}", "", ""]
        for c, val in enumerate(values, 1):
            cell = ws.cell(row=row, column=c, value=val)
            cell.border = BORDER
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            if fill:
                cell.fill = fill
            if c == 6 and isinstance(val, str) and val.startswith("="):
                cell.value = val
            elif c == 6:
                cell.value = val
        # Value formula = qty * price
        ws.cell(row=row, column=8, value=f"=IF(OR(F{row}=\"\",G{row}=\"\"),0,F{row}*G{row})")
        if cat_code in ("01",):
            ws.row_dimensions[row].hidden = False
        row += 1

    last_data_row = row - 1

    # Summary rows
    row += 1
    ws.cell(row=row, column=4, value="PODSUMOWANIE").font = Font(bold=True, size=12)
    row += 1

    def sum_row(label, type_filter, r):
        ws.cell(row=r, column=4, value=label).font = Font(bold=True)
        if type_filter:
            ws.cell(row=r, column=8, value=f'=SUMIF(I2:I{last_data_row},"{type_filter}",H2:H{last_data_row})')
        else:
            ws.cell(row=r, column=8, value=f"=SUM(H2:H{last_data_row})")
        return r

    r_usl = row; row += 1
    sum_row("Suma usług (bazowa)", "usługa", r_usl)
    r_mat = row; row += 1
    sum_row("Suma materiałów (bazowa)", "materiał", r_mat)
    r_total = row; row += 1
    sum_row("Suma bazowa CAPEX", None, r_total)

    row += 1
    ws.cell(row=row, column=4, value="Narzut usługi").font = Font(bold=True)
    ws.cell(row=row, column=8, value=f"=H{r_usl}*PARAMETRY!$B$19/100")
    r_usl_n = row; row += 1

    ws.cell(row=row, column=4, value="Narzut materiału").font = Font(bold=True)
    ws.cell(row=row, column=8, value=f"=H{r_mat}*PARAMETRY!$B$20/100")
    r_mat_n = row; row += 1

    ws.cell(row=row, column=4, value="Rezerwa techniczna").font = Font(bold=True)
    ws.cell(row=row, column=8, value=f"=H{r_total}*PARAMETRY!$B$22/100")
    r_rez = row; row += 1

    ws.cell(row=row, column=4, value="SUMA NETTO PLN").font = Font(bold=True, size=11, color="1F4E79")
    ws.cell(row=row, column=8, value=f"=H{r_usl}+H{r_usl_n}+H{r_mat}+H{r_mat_n}+H{r_rez}")
    ws.cell(row=row, column=8).font = Font(bold=True, size=11)
    r_netto = row; row += 1

    ws.cell(row=row, column=4, value="VAT").font = Font(bold=True)
    ws.cell(row=row, column=8, value=f"=H{r_netto}*PARAMETRY!$B$23/100")
    r_vat = row; row += 1

    ws.cell(row=row, column=4, value="SUMA BRUTTO PLN").font = Font(bold=True, size=12, color="C00000")
    ws.cell(row=row, column=8, value=f"=H{r_netto}+H{r_vat}")
    ws.cell(row=row, column=8).font = Font(bold=True, size=12, color="C00000")
    r_brutto = row; row += 1

    ws.cell(row=row, column=4, value="Koszt jednostkowy [PLN/kWh]").font = Font(bold=True)
    ws.cell(row=row, column=8, value=f"=IF(PARAMETRY!$B$3>0,H{r_netto}/(PARAMETRY!$B$3*1000),0)")
    ws.cell(row=row, column=8).number_format = '#,##0.00 "zł/kWh"'

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:N{last_data_row}"
    auto_width(ws)

    # --- Sheet 3: KATEGORIE ---
    ws_cat = wb.create_sheet("KATEGORIE")
    ws_cat.append(["Kod", "Nazwa kategorii", "Opis"])
    style_header_row(ws_cat, 1, 3)
    for cat in CATEGORIES:
        ws_cat.append(list(cat))
    auto_width(ws_cat)

    # --- Sheet 4: WARUNKOWE ---
    ws_cond = wb.create_sheet("POZYCJE WARUNKOWE")
    ws_cond.append(["Warunek / scenariusz", "Co dodać do wyceny", "Kody pozycji"])
    style_header_row(ws_cond, 1, 3)
    for ci in CONDITIONAL_ITEMS:
        ws_cond.append(list(ci))
    auto_width(ws_cond)

    # --- Sheet 5: REFERENCJE RYNKOWE ---
    ws_ref = wb.create_sheet("REFERENCJE RYNKOWE")
    ws_ref.append(["Konfiguracja", "CAPEX", "PLN/kWh", "Źródło"])
    style_header_row(ws_ref, 1, 4)
    for rp in REFERENCE_PRICES:
        ws_ref.append(list(rp))
    ws_ref.append([])
    ws_ref.append(["Wasne wyceny (z załączników)", "", "", ""])
    ws_ref.append(["ADATEX 10MW/20MWh (Huawei)", "12.1 mln netto", "607 zł/kWh", "1_bess"])
    ws_ref.append(["Krotoszyn 5MW/20MWh (Beein)", "12.0 mln netto", "600 zł/kWh", "2_bess"])
    ws_ref.append(["ZWKiEC 0.5MW/0.75MWh", "3.1 mln netto", "4200 zł/kWh", "3_bess"])
    ws_ref.append(["ZF Sława 4MW/8.96MWh (Livoltec)", "8.9 mln netto", "993 zł/kWh", "4_bess"])
    ws_ref.append(["ME Herby 5.14MW/10.03MWh", "projekt wykonawczy", "-", "PW Herby"])
    auto_width(ws_ref)

    # --- Sheet 6: INSTRUKCJA ---
    ws_inst = wb.create_sheet("INSTRUKCJA")
    instructions = [
        "INSTRUKCJA OBSŁUGI KALKULATORA BESS",
        "",
        "1. W arkuszu PARAMETRY uzupełnij żółte komórki (moc, pojemność, długości kabli, itp.)",
        "2. W arkuszu KALKULATOR uzupełnij ceny jednostkowe (kolumna G) dla pozycji aktywnych",
        "3. Ustaw ilości ręcznie (kolumna F) dla pozycji ze skalowaniem MANUAL",
        "4. Pozycje opcjonalne (pomarańczowe) = uwzględnij tylko gdy wymagane",
        "5. Pozycje warunkowe (zielone) = dodatkowe opcje",
        "6. Sprawdź arkusz POZYCJE WARUNKOWE - kiedy dodać pozycje poza bazą",
        "7. Porównaj koszt jednostkowy z arkuszem REFERENCJE RYNKOWE",
        "",
        "LEGENDA KOLORÓW:",
        "- Żółty (PARAMETRY): pola wejściowe",
        "- Pomarańczowy: pozycje warunkowe (Y) - dodaj jeśli dotyczy",
        "- Zielony: pozycje opcjonalne (O)",
        "",
        "SKALOWANIE:",
        "- FIXED: stała ilość niezależna od mocy",
        "- PER_MWH: mnożnik × pojemność [MWh]",
        "- PER_MW: mnożnik × moc [MW]",
        "- PER_CONTAINER: × liczba kontenerów",
        "- PER_MONTH: × czas budowy [mies.]",
        "- PERCENT_CAPEX: % od CAPEX (wpisz % w uwagach)",
        "- MANUAL: ręczne wprowadzenie ilości",
        "",
        f"Wygenerowano: {date.today().isoformat()}",
        "Na podstawie: 4 wycen wewnętrznych + projekt ME Herby + źródła branżowe",
    ]
    for i, line in enumerate(instructions, 1):
        cell = ws_inst.cell(row=i, column=1, value=line)
        if i == 1:
            cell.font = Font(bold=True, size=14, color="1F4E79")
    ws_inst.column_dimensions["A"].width = 100

    path = os.path.join(OUT_DIR, "Kalkulator_BESS_Master.xlsx")
    wb.save(path)
    return path


def build_word():
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(10)

    title = doc.add_heading("Kalkulator wyceny magazynów energii (BESS)", 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph(
        f"Dokument wygenerowany: {date.today().strftime('%d.%m.%Y')}. "
        "Kompletna lista pozycji do wyceny BESS od 2 MWh wzwyż, "
        "opracowana na podstawie 4 wewnętrznych wycen, projektu wykonawczego ME Herby "
        "(5,14 MW / 10,03 MWh) oraz źródeł branżowych (EPC Scope Books, Ember, Umowa PPA, GHD)."
    )

    doc.add_heading("1. Podsumowanie analizy załączników", 1)
    analysis = [
        ("1_bess – ADATEX 10MW/20MWh (Huawei LUNA2000)", "12,1 mln PLN netto (~607 zł/kWh). Najpełniejsza wycena. Brak: drogi, zjazdu, linii SN, kwalifikacji PSE."),
        ("2_bess – Krotoszyn 5MW/20MWh (Beein)", "12,0 mln PLN netto. Pakiet PCS+BESS. Dodano drogę, plac, ogrodzenie. Brak EMS osobno, FAT/SAT."),
        ("3_bess – ZWKiEC 500kWp+BESS 745kWh", "3,1 mln PLN netto (~4200 zł/kWh). Hybryda PV+BESS. Wysoki koszt jednostkowy (skala)."),
        ("4_bess – ZF Sława 4MW/8,96MWh (Livoltec)", "8,9 mln PLN netto (~993 zł/kWh). PCS wbudowany. PPOŻ w pakiecie OEM."),
        ("Projekt ME Herby (K1, E2, E3)", "5,14 MW / 10,03 MWh. Uzupełnia: fundamenty, uziom kratowy, telemechanika SO-54SR, strażnik mocy, światłowód 1735m."),
    ]
    t = doc.add_table(rows=1, cols=2)
    t.style = "Table Grid"
    hdr = t.rows[0].cells
    hdr[0].text = "Dokument"
    hdr[1].text = "Kluczowe ustalenia"
    for h in hdr:
        for p in h.paragraphs:
            for r in p.runs:
                r.bold = True
    for a in analysis:
        row = t.add_row().cells
        row[0].text = a[0]
        row[1].text = a[1]

    doc.add_heading("2. Luki zidentyfikowane w dotychczasowych wycenach", 1)
    gaps = [
        "Projekt EAZ (elektroenergetyczna automatyka zabezpieczeniowa) – wymagany przez OSD",
        "Analiza propagacji pożaru UL 9540A / NFPA 855 – dla dużych instalacji",
        "Studium przyłączeniowe / analiza kodu sieci EN 50549",
        "Rejestracja w rejestrze magazynów energii URE",
        "Kwalifikacja przed PSE (rynek mocy / usługi bilansujące)",
        "Szafa komunikacji DUB – przy udziale w rynku mocy",
        "Rozdzielnice potrzeb własnych 230VAC i 24VDC w ZK-SN",
        "Kanały kablowe betonowe i studzienki kablowe",
        "Odwodnienie wykopów i terenu (wymóg geotechniczny Herby)",
        "Wymiana podłoża gruntowego przy nasypach",
        "Modernizacja GPZ / dodatkowe pole SN (0,3–1,0 mln PLN)",
        "Testy kodu sieci / anti-islanding",
        "Cyberbezpieczeństwo SCADA (IEC 62443)",
        "Plan decommissioning / wycofania",
        "Rezerwa na augmentację baterii (lata 8–15)",
        "Konwerter protokołów SCADA (Modbus/IEC61850)",
        "System wczesnego wykrywania thermal runaway (czujniki CO/gazów)",
        "Nadzór elektryczny jako osobna pozycja",
    ]
    for g in gaps:
        doc.add_paragraph(g, style="List Bullet")

    doc.add_heading("3. Pozycje warunkowe – kiedy dodać", 1)
    tc = doc.add_table(rows=1, cols=3)
    tc.style = "Table Grid"
    for i, h in enumerate(["Warunek", "Co dodać", "Kody pozycji"]):
        tc.rows[0].cells[i].text = h
        for p in tc.rows[0].cells[i].paragraphs:
            for r in p.runs:
                r.bold = True
    for ci in CONDITIONAL_ITEMS:
        row = tc.add_row().cells
        for i, v in enumerate(ci):
            row[i].text = v

    doc.add_heading("4. Pełna lista pozycji kalkulatora", 1)
    cat_map = {c[0]: (c[1], c[2]) for c in CATEGORIES}
    current_cat = None
    table = None

    for item in ITEMS:
        cat_code = item[0]
        if cat_code != current_cat:
            if current_cat is not None:
                doc.add_paragraph("")
            cat_name, cat_desc = cat_map.get(cat_code, ("", ""))
            doc.add_heading(f"{cat_code}. {cat_name}", 2)
            doc.add_paragraph(cat_desc)
            table = doc.add_table(rows=1, cols=8)
            table.style = "Table Grid"
            headers = ["Kod", "Nazwa pozycji", "J.m.", "Typ", "Skalowanie", "Opcj.", "Cena ref. [PLN]", "Uwagi"]
            for i, h in enumerate(headers):
                table.rows[0].cells[i].text = h
                for p in table.rows[0].cells[i].paragraphs:
                    for r in p.runs:
                        r.bold = True
            current_cat = cat_code

        _, _, code, name, unit, qty, price, ctype, scaling, notes, source, optional = item
        opt_label = {"N": "—", "Y": "WARUNKOWA", "O": "OPCJONALNA"}.get(optional, optional)
        price_str = f"{price:,.0f}" if isinstance(price, (int, float)) and price else "wg oferty OEM"
        row = table.add_row().cells
        row[0].text = code
        row[1].text = name
        row[2].text = unit
        row[3].text = ctype
        row[4].text = scaling
        row[5].text = opt_label
        row[6].text = price_str
        row[7].text = f"{notes}. Źródło: {source}"

    doc.add_heading("5. Referencje cenowe rynkowe", 1)
    tr = doc.add_table(rows=1, cols=4)
    tr.style = "Table Grid"
    for i, h in enumerate(["Konfiguracja", "CAPEX", "PLN/kWh", "Źródło"]):
        tr.rows[0].cells[i].text = h
    for rp in REFERENCE_PRICES:
        row = tr.add_row().cells
        for i, v in enumerate(rp):
            row[i].text = v

    doc.add_heading("6. Zalecenia dotyczące szybkiej wyceny", 1)
    tips = [
        "Etap 1 (15 min): Uzupełnij PARAMETRY (moc, MWh, długości kabli, TAK/NIE dla warunków).",
        "Etap 2 (30 min): Wpisz ceny OEM dla BESS+PCS (największa pozycja – 85-92% CAPEX).",
        "Etap 3 (20 min): Uzupełnij stałe pozycje: dokumentacja, telemechanika, EMS, trafo, montaż.",
        "Etap 4 (15 min): Skaluj pozycje liniowe: kable (mb), ogrodzenie (mb), fundamenty (szt./kontener).",
        "Etap 5 (10 min): Sprawdź POZYCJE WARUNKOWE i dodaj brakujące pozycje.",
        "Etap 6 (5 min): Porównaj PLN/kWh z referencjami. Utility 2-20 MWh: 500-1200 zł/kWh. C&I <1 MWh: 2000-5500 zł/kWh.",
        "Koszty stałe (dokumentacja, FAT/SAT, geologia) obniżają PLN/kWh przy większej skali.",
        "Przyłączenie SN i modernizacja ZK to największa zmienna – zawsze weryfikuj z OSD przed ofertą.",
    ]
    for tip in tips:
        doc.add_paragraph(tip, style="List Number")

    path = os.path.join(OUT_DIR, "Lista_pozycji_BESS_Kalkulator.docx")
    doc.save(path)
    return path


if __name__ == "__main__":
    xlsx = build_excel()
    word = build_word()
    print(f"Excel: {xlsx}")
    print(f"Word: {word}")
    print(f"Pozycji: {len(ITEMS)}")
    print(f"Kategorii: {len(CATEGORIES)}")
