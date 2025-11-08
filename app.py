import sqlite3

kobling = sqlite3.connect("Utstyr.db")

c = kobling.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS inventar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    navn TEXT NOT NULL,
    pris REAL,
    antall INTEGER NOT NULL,
    tilstand TEXT NOT NULL,
    lånt_av TEXT NOT NULL,
    dato_utlånt TEXT NOT NULL
    

)
""")

def legg_til_vare():
    navn = input("Skriv inn navn til utstyr: ")
    pris = input("Skriv inn pris: ")
    antall = input("Skriv inn antall: ")
    tilstand =input("Skriv inn tilstand: ")
    lånt_av = input("Skriv inn hvem som låner utstyret: ")
    dato_utlånt = input("Skriv inn dato for utlån (DD.MM.YYYY): ")
    c.execute("INSERT INTO inventar (navn, pris, antall, tilstand, lånt_av, dato_utlånt) VALUES (?,?,?,?,?,?,)",(navn, pris, antall, tilstand,lånt_av,dato_utlånt))
    kobling.commit()

def slett_vare():
    c.execute("SELECT id, navn FROM inventar")
    rader = c.fetchall()
    for rad in rader:
        print(f"{rad[0]}. {rad[1]}")
    slettes = input("Skriv inn id til utstyr som skal slettes: ")
    c.execute("SELECT navn FROM inventar WHERE id = ?",(slettes,))
    navn = c.fetchone()
    print(f"{navn[0]} slettes")
    c.execute("DELETE FROM inventar WHERE id = ?", (slettes,))  
    kobling.commit()

def rediger_vare():
    c.execute("SELECT id, navn FROM inventar")
    rader = c.fetchall()
    for rad in rader:
        print(f"{rad[0]}. {rad[1]}")
    redigeres = input("Skriv inn id til utstyr som skal redigeres: ")
    c.execute("SELECT navn FROM inventar WHERE id = ?",(redigeres,))
    navn = c.fetchone()
    if navn is None:
        print("Fant ikke varen med denne ID-en")
        return
    print(f"{navn[0]} redigeres")

    nytt_navn = input("Skriv inn nytt navn: ")
    ny_pris = input("Skriv inn ny pris: ")
    nytt_antall = input("Skriv inn nytt antall: ")
    ny_tilstand = input("Skriv inn ny tilstand: ")
    ny_lånt_av = input("Skriv inn ny låner: ")
    ny_dato= input("Skriv inn ny dato (DD.MM.YYYY): ")

    c.execute("""
        UPDATE inventar
        SET navn = ?, pris = COALESCE(NULLIF(?,''), pris),
            antall = COALESCE(NULLIF(?,''), antall),
            beskrivelse = COALESCE(NULLIF(?,''), beskrivelse),
            tilstand = COALESCE(NULLIF(?,''), tilstand),
            lånt_av = COALESCE(NULLIF(?,''), lånt_av),
            dato_utlånt = COALESCE(NULLIF(?,''), dato_utlånt)
        WHERE id = ?
    """, (nytt_navn, ny_pris, nytt_antall, ny_tilstand, ny_lånt_av, ny_dato, redigeres))
    kobling.commit()

inn = ""
while inn != "q":
    print("""
MENY
1. Legg til vare
2. Slett vare
3. Rediger vare
q  Avslutt
    """)
    inn = input(": ")
    if inn == "1":
        legg_til_vare()
    elif inn == "2":
        slett_vare()
    elif inn == "3":
        rediger_vare()

    
