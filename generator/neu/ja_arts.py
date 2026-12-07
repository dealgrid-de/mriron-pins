# -*- coding: utf-8 -*-
"""Artikel-Pins Januar 2027: neue Artikel auf mriron.de (Inhalte Stand 07.12.2026)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import creative2 as K

D, G, GK, W, KL, REF, MED = "#B8336A", "#B5600F", "#137485", "#3E9A5A", "#1C7A55", "#6A4C93", "#1E4A6E"
RED, GREEN, AMBER = "#D9483B", "#3E9A5A", "#E0A100"
U = "https://mriron.de/"
cards, grid, two, chips, big, note = K.blk_cards, K.blk_grid, K.blk_two, K.blk_chips, K.blk_big, K.blk_note
card = K.card
A = []
AB = "Unterrichtsideen & Tipps für Lehrkräfte"


def add(slug, url, html, title, desc, kw, jan=False, board=AB):
    assert len(title) <= 100, title
    A.append(dict(slug=slug, url=U + url + "/", html=html, title=title, desc=desc, kw=kw, jan=jan, board=board))


# ---------- Lektüren Klasse 5/6 ----------
add("ja_wood1", "woodwalkers-unterrichtsmaterial", K.pin("Deutsch · Lektüre Klasse 5/6", "Woodwalkers im Unterricht", "Carags Verwandlung – so planst du die Lektüre", cards([
    ("10 Etappen", "29 kurze Kapitel in überschaubaren Abschnitten"),
    ("Lese-Check", "Sechs Ankreuzfragen mit Lösungswort nach jedem Abschnitt"),
    ("Drei Niveaus", "Basis mit Wortspeicher, Standard, Plus mit Deutung"),
    ("Escape-Rätsel", "„Die Zwischenprüfung“ zum Abschluss")], D, ["1", "2", "3", "4"])
    + note("Zeitbedarf: etwa 30 bis 33 Unterrichtsstunden"), D),
    "Woodwalkers – Carags Verwandlung im Unterricht: Ablaufplan für Deutsch Klasse 5/6",
    "So planst du „Woodwalkers – Carags Verwandlung“ in Klasse 5/6: zehn Etappen, Lese-Check nach jedem Abschnitt, Aufgaben in drei Niveaus und ein Escape-Rätsel zum Abschluss. Im Artikel: Inhalt ohne Spoiler, Themen, sensible Stellen und Material. #Woodwalkers #Lektüre #Deutschunterricht",
    "Woodwalkers Unterrichtsmaterial, Woodwalkers Lektüre, Carags Verwandlung Unterricht, Lektüre Klasse 5, Lektüre Klasse 6, Deutsch Klasse 5")
add("ja_wood2", "woodwalkers-unterrichtsmaterial", K.pin("Deutsch · Klasse 5/6", "5 Schreibideen zu Woodwalkers", "", cards([
    ("Mein Tier-Ich", "Steckbrief und fünf Sätze „Ein Tag als …“"),
    ("Erzählen mit allen Sinnen", "Carags erster Schultag als Puma"),
    ("Aus anderer Sicht", "Eine Szene aus der Sicht eines anderen Woodwalkers"),
    ("Zeitungsbericht", "Ein ungewöhnliches Ereignis als kurze Meldung"),
    ("Fortsetzung", "Wie geht es nach dem letzten Kapitel weiter?")], D, ["1", "2", "3", "4", "5"]), D, light=True),
    "5 Schreibideen zu Woodwalkers: vom Tier-Steckbrief bis zur Fortsetzung – Klasse 5/6",
    "Mein Tier-Ich, Erzählen mit allen Sinnen, Perspektivwechsel, Zeitungsbericht und Fortsetzung: fünf Schreibaufgaben zu „Woodwalkers – Carags Verwandlung“ für Deutsch Klasse 5/6. Mehr Ideen und Ablaufplan im Artikel. #Woodwalkers #Schreibanlass",
    "Woodwalkers Schreibaufgaben, Schreibanlass Klasse 5, Woodwalkers Ideen, kreatives Schreiben Klasse 6, Lektüre Woodwalkers")
add("ja_hp1", "harry-potter-unterrichtsmaterial", K.pin("Deutsch · Lektüre Klasse 5/6", "Harry Potter im Januar lesen", "Serienstart am 25.12.2026 – die Klasse redet über Hogwarts", cards([
    ("Die Serie", "Erste Staffel: 8 Folgen, erzählt Band 1. Ab Januar jede Woche eine neue Folge, die letzte im Februar 2027."),
    ("Erst lesen, dann vergleichen", "Was wurde weggelassen, was dazuerfunden?"),
    ("Kopfkino zuerst", "Figuren und Orte vor dem Lesen zeichnen oder beschreiben."),
    ("Fair bleiben", "Vergleichsaufgaben so planen, dass sie auch ohne Serie lösbar sind.")], D, ["▶", "1", "2", "3"])
    + note("Stand der Seriendaten: 2. Dezember 2026"), D),
    "Harry Potter und der Stein der Weisen im Januar lesen: Buch und Serie im Deutschunterricht 5/6",
    "Die neue Harry-Potter-Serie startet am 25.12.2026 und erzählt in der ersten Staffel Band 1. So nutzt du den Serienstart für die Lektüre in Klasse 5/6: erst lesen, dann vergleichen, Kopfkino zuerst und fair bleiben. #HarryPotter #Lektüre #Deutschunterricht",
    "Harry Potter Unterrichtsmaterial, Harry Potter Klasse 5, Stein der Weisen Lektüre, Harry Potter Serie Unterricht, Lektüre Klasse 6", jan=True)
add("ja_hp2", "harry-potter-unterrichtsmaterial", K.pin("Deutsch · Klasse 5/6", "5 Ideen für die Harry-Potter-Stunde", "", cards([
    ("Der Brief mit grüner Tinte", "Was würdest du für eine Zauberschule einpacken?"),
    ("Die Detektiv-Akte", "Hinweise sammeln, den Verdacht auf einem Barometer verschieben"),
    ("Hauswappen gestalten", "Werte statt Farben: Was soll in deinem Haus zählen?"),
    ("Live-Kommentar", "Eine spannende Szene wie ein Sportreporter erzählen"),
    ("Rätsel-Pause", "Spiegelschrift, Zauberergeld oder Logikrätsel")], D, ["1", "2", "3", "4", "5"])
    + note("Zeitbedarf: etwa 22 Unterrichtsstunden à 45 Minuten"), D, light=True),
    "Harry Potter im Unterricht: 5 Ideen für die Stunde – Lektüre Deutsch Klasse 5/6",
    "Brief mit grüner Tinte, Detektiv-Akte, eigenes Hauswappen, Live-Kommentar und Rätsel-Pause: fünf Ideen für „Harry Potter und der Stein der Weisen“ in Klasse 5/6. Ablaufplan und Material im Artikel. #HarryPotter #Unterrichtsideen",
    "Harry Potter Unterrichtsideen, Harry Potter Stunde, Harry Potter Lektüre Ideen, Deutsch Klasse 5 Lektüre, Fantasy Unterricht", jan=True)
add("ja_rico1", "rico-oskar-tieferschatten-unterrichtsmaterial", K.pin("Deutsch · Lektüre Klasse 5/6", "Rico, Oskar und die Tieferschatten", "So planst du die Lektüre", cards([
    ("Vor dem Lesen", "Cover und Titel deuten: Was sind „Tieferschatten“? Eigene Stärken sammeln."),
    ("Während des Lesens", "Zehn Etappen mit Leseauftrag, Quiz und kleiner Schreibaufgabe"),
    ("Zwischendurch", "Drei kurze Lesetests"),
    ("Nach dem Lesen", "Figuren beschreiben, Tagebucheintrag aus Oskars Sicht, Klassenarbeit")], D, ["1", "2", "3", "4"])
    + note("Zeitbedarf: etwa 22 Unterrichtsstunden"), D),
    "Rico, Oskar und die Tieferschatten im Unterricht: Ablaufplan für Deutsch Klasse 5/6",
    "Vor dem Lesen, zehn Etappen, drei Lesetests und Klassenarbeit: So planst du „Rico, Oskar und die Tieferschatten“ von Andreas Steinhöfel in Klasse 5/6 – mit Themen und Tipps für heterogene Klassen im Artikel. #Lektüre #Deutschunterricht",
    "Rico Oskar Tieferschatten Unterrichtsmaterial, Rico und Oskar Klasse 5, Lektüre Klasse 5, Steinhöfel Unterricht, Lektüre Klasse 6")
add("ja_rico2", "rico-oskar-tieferschatten-unterrichtsmaterial", K.pin("Deutsch · Klasse 5/6", "Schreiben wie Rico", "5 Aufgaben zur Tagebuchform", cards([
    ("Tagebucheintrag aus Oskars Sicht", "Wie erlebt Oskar den ersten Tag mit Rico?"),
    ("Wörter erklären wie Rico", "Ein schwieriges Wort auf Ricos Art erklären"),
    ("Steckbrief", "Eine Figur aus Ricos Haus vorstellen"),
    ("Brief an Rico", "„Was ich an dir mag“"),
    ("Ein neuer Ferientag", "Rico schreibt einen weiteren Tag in sein Tagebuch")], D, ["1", "2", "3", "4", "5"]), D, light=True),
    "Rico, Oskar und die Tieferschatten: 5 Schreibaufgaben zur Tagebuchform – Klasse 5/6",
    "Tagebucheintrag aus Oskars Sicht, Wörter erklären wie Rico, Steckbrief, Brief an Rico und ein neuer Ferientag: Schreibaufgaben zu Steinhöfels Kinderroman für Klasse 5/6. #Tagebucheintrag #Lektüre",
    "Rico Oskar Schreibaufgaben, Tagebucheintrag Klasse 5, Lektüre Rico und Oskar, Schreibanlass Klasse 6")

# ---------- Lektüren Klasse 8–10 ----------
add("ja_tschick1", "tschick-unterrichtsmaterial", K.pin("Deutsch · Lektüre Klasse 8/9", "Tschick in Zahlen", "Was du für die Planung wissen musst", big([
    ("14", "So alt sind Maik und Tschick – wie die Klasse"), ("49", "kurze Kapitel"),
    ("13", "Leseetappen mit Lesetest"), ("23", "Unterrichtsstunden, kürzbar auf etwa 18")], D)
    + note("Reine Lesezeit: rund sieben Stunden – zu Hause lesen, im Unterricht arbeiten."), D),
    "Tschick im Unterricht: 49 Kapitel, 13 Etappen, 23 Stunden – Planung für Klasse 8/9",
    "„Tschick“ von Wolfgang Herrndorf in Klasse 8/9 planen: 49 kurze Kapitel, 13 Leseetappen mit Lesetests und etwa 23 Unterrichtsstunden. Im Artikel: Themen, sensible Stellen, Schreibaufgaben und Material. #Tschick #Lektüre #Deutschunterricht",
    "Tschick Unterrichtsmaterial, Tschick Klasse 8, Tschick Lektüre, Herrndorf Unterricht, Lektüre Klasse 9")
add("ja_tschick2", "tschick-unterrichtsmaterial", K.pin("Deutsch · Klasse 8/9", "5 Schreibaufgaben zu Tschick", "", cards([
    ("Tagebucheintrag", "Maik am Abend der Party, zu der er nicht eingeladen ist"),
    ("Innerer Monolog", "Tschick steht mit dem Lada vor der Tür. Steigt Maik ein?"),
    ("Postkarte von unterwegs", "Was erzählt Maik, was lässt er weg?"),
    ("Reise-Logbuch", "Ort, Begegnung und ein Satz zur Freundschaft"),
    ("Stellungnahme", "„Maik und Tschick – Helden oder Straftäter?“")], D, ["1", "2", "3", "4", "5"]), D, light=True),
    "Tschick: 5 Schreibaufgaben vom Tagebucheintrag bis zur Stellungnahme – Deutsch Klasse 8/9",
    "Tagebucheintrag, innerer Monolog, Postkarte, Reise-Logbuch und Stellungnahme „Helden oder Straftäter?“: fünf Schreibaufgaben zu „Tschick“ für Klasse 8/9. #Tschick #Schreibaufgabe",
    "Tschick Schreibaufgaben, Tschick innerer Monolog, Tschick Tagebucheintrag, produktive Schreibaufgabe, Deutsch Klasse 8")
add("ja_erebos1", "erebos-unterrichtsmaterial", K.pin("Deutsch · Lektüre Klasse 8/9", "Erebos: vom Roman in die Lebenswelt", "Themen für Gespräche", cards([
    ("Das Spiel weiß alles", "Datensammeln, Algorithmen, KI"),
    ("Belohnungen, Level, Ränge", "Belohnungssysteme in Games und Apps, Lootboxen, Mediensucht"),
    ("Schweigegebot", "Geheimhaltung in Gruppen, Challenges, Gruppendruck"),
    ("Aufträge in der echten Welt", "Grenzen zwischen digital und real, Verantwortung")], D), D),
    "Erebos im Unterricht: Gaming, Daten und Gruppendruck – Themen für Deutsch Klasse 8/9",
    "„Erebos“ von Ursula Poznanski verbindet Spannung mit Medienbildung: Datensammeln, Belohnungssysteme, Gruppendruck und die Grenze zwischen digital und real. Ablaufplan und Material im Artikel. #Erebos #Lektüre #Medienbildung",
    "Erebos Unterrichtsmaterial, Erebos Klasse 8, Erebos Lektüre, Poznanski Unterricht, Lektüre Klasse 9, Gaming Unterricht")
add("ja_erebos2", "erebos-unterrichtsmaterial", K.pin("Deutsch · Klasse 8/9", "Gaming in der Klasse nutzen", "4 Tipps zu Erebos", cards([
    ("Expertenwissen abholen", "Level, Quest, XP: ein Gaming-Glossar der Klasse als Einstieg"),
    ("Spielmechanik als Motivation", "Die Lektüre mit Leveln, Passwörtern und Erfahrungspunkten"),
    ("Nicht verteufeln", "Woran merke ich, dass ein Spiel oder eine App mich steuert?"),
    ("Hilfe kennen", "Eltern, Schulsozialarbeit, Nummer gegen Kummer 116 111")], D, ["1", "2", "3", "4"])
    + note("Zeitbedarf: etwa zehn Wochen"), D, light=True),
    "Erebos lesen: 4 Tipps, wie du Gaming in der Klasse nutzt – Deutsch Klasse 8/9",
    "Gaming-Glossar, Spielmechanik als Motivation, nicht verteufeln und Hilfe kennen: vier Tipps für die Lektüre „Erebos“ in Klasse 8/9. Mit Ablaufplan im Artikel. #Erebos #Gaming #Deutschunterricht",
    "Erebos Ideen, Gaming Unterricht, Erebos Unterricht Tipps, Mediensucht Unterricht, Lektüre Klasse 8")
add("ja_panem1", "tribute-von-panem-unterrichtsmaterial", K.pin("Deutsch · Lektüre Klasse 8–10", "Panem und unsere Welt", "Themen mit Bezug zur Gegenwart", grid([
    ("Show", "Reality-TV, Influencer, Likes"), ("Kapitol und Distrikte", "Armut, Reichtum, Ungleichheit"),
    ("Kontrolle", "Überwachung, Datenschutz"), ("Bilder", "Propaganda, Deepfakes, Fake News"),
    ("Verantwortung", "Young Carers wie Katniss"), ("Widerstand", "Protestsymbole, Pressefreiheit")], D), D),
    "Die Tribute von Panem im Unterricht: 6 Themen mit Bezug zur Gegenwart – Klasse 8–10",
    "Show und Wahrheit, Arm und Reich, Überwachung, Propaganda, Verantwortung und Widerstand: Die Tribute von Panem bietet Gesprächsstoff für Klasse 8 bis 10. Ablaufplan, sensible Stellen und Material im Artikel. #Panem #Lektüre #Deutschunterricht",
    "Tribute von Panem Unterrichtsmaterial, Panem Lektüre, Dystopie Unterricht, Panem Klasse 9, Lektüre Klasse 10")
add("ja_panem2", "tribute-von-panem-unterrichtsmaterial", K.pin("Deutsch · Die Tribute von Panem", "Klasse 8/9 oder Klasse 10?", "", two(
    ("Klasse 8/9", D, [("Niveau", "Fassungen G und M mit gleichen Seiten"), ("Planung", "etwa 25 Stunden"), ("Klassenarbeit", "Gruppe A/B zum Roman")]),
    ("Klasse 10", "#12324F", [("Niveau", "M mit Pflicht-Vertiefung"), ("Planung", "etwa 22 Stunden"), ("Klassenarbeit", "prüfungsnah: materialgestütztes Argumentieren, 90 Minuten")])), D, light=True),
    "Die Tribute von Panem: Klasse 8/9 oder Klasse 10? Planung und Klassenarbeit im Vergleich",
    "Panem in Klasse 8/9 mit G und M, etwa 25 Stunden und Klassenarbeit zum Roman – oder in Klasse 10 prüfungsnah mit materialgestütztem Argumentieren. Der Vergleich und der Ablaufplan im Artikel. #Panem #Realschule",
    "Panem Klasse 10, Panem Klassenarbeit, Tribute von Panem Unterricht, materialgestütztes Argumentieren Lektüre")

# ---------- Prüfung 2027 ----------
add("ja_rsa1", "realschulabschluss-deutsch-2027-bw", K.pin("Realschulabschluss Deutsch BW", "Die Prüfung 2027 im Überblick", "240 Minuten · 100 Punkte · 27. April 2027", cards([
    ("Teil A · Aufgabe 1", "Textverständnis, Rechtschreibung und Zeichensetzung zu einem Sachtext"),
    ("Teil A · Aufgabe 2", "Materialgestütztes Argumentieren"),
    ("Teil B", "Lyrik oder Prosa und Ganzschrift (produktive Schreibaufgabe) – zusammen 40 Punkte")], D, ["20", "40", "40"])
    + note("Operatoren nicht beachtet: mindestens die Hälfte der Punkte weg."), D),
    "Realschulabschluss Deutsch 2027 BW: Aufbau, Punkte und Termin im Überblick",
    "240 Minuten, 100 Punkte: Sachtext (20), materialgestütztes Argumentieren (40), Lyrik oder Prosa und Ganzschrift (40). Termin: Dienstag, 27. April 2027. Alles zur neuen Prüfung im Artikel. #Realschulabschluss #Deutschprüfung",
    "Realschulabschluss Deutsch 2027, Abschlussprüfung Deutsch BW, RSA 2027 Aufbau, Deutschprüfung Punkte, Prüfung Klasse 10", jan=True)
add("ja_rsa2", "realschulabschluss-deutsch-2027-bw", K.pin("Realschulabschluss Deutsch BW", "Was sich 2027 ändert", "", two(
    ("bis 2026", "#5B6B78", [("Ganzschrift", "eigene Aufgabe in Teil A (25 P)"), ("Schreibaufgabe", "Wahl: Erörterung, Lyrik- oder Prosainterpretation (50 P)"), ("Gewichtung", "Teil A 50 / Teil B 50")]),
    ("ab 2027", D, [("Ganzschrift", "nur noch produktive Schreibaufgabe in Teil B"), ("Schreibaufgabe", "materialgestütztes Argumentieren als Pflicht (40 P)"), ("Gewichtung", "Teil A 60 / Teil B 40")])), D, light=True),
    "Realschulabschluss Deutsch: Was sich 2027 ändert – Erörterung raus, Argumentieren rein",
    "Ab 2027 fällt die Erörterung weg, das materialgestützte Argumentieren wird Pflicht und die Lektüre wird nur noch über eine produktive Schreibaufgabe geprüft. Der Vergleich 2026/2027 und der Vorbereitungsplan im Artikel. #Realschulabschluss #Deutschunterricht",
    "Realschulabschluss 2027 Änderungen, Deutschprüfung 2027 neu, materialgestütztes Argumentieren Prüfung, RSA Deutsch BW", jan=True)
add("ja_rsa3", "realschulabschluss-deutsch-2027-bw", K.pin("Prüfung Deutsch 2027 · RSA und HSA", "Was darf in die Prüfung?", "", cards([
    ("Wörterbücher", "ein Rechtschreibwörterbuch und ein einsprachiges Bedeutungswörterbuch"),
    ("Die Lektüre", "eigene Bücher mit handschriftlichen Randnotizen sind erlaubt"),
    ("Haftnotizen, Klebestreifen, Büroklammern", "verboten – die Lehrkraft prüft die Bücher vorher")], D, ["✓", "✓", "✗"])
    + note("Tipp: ein fester Randnotiz-Code, z. B. F für Figur, M für Motiv, ! für Schlüsselstelle"), D),
    "Hilfsmittel Deutschprüfung 2027: Randnotizen erlaubt, Haftnotizen verboten",
    "Was darf in die Deutschprüfung 2027 in Baden-Württemberg? Wörterbücher, die Lektüre mit handschriftlichen Randnotizen – aber keine Haftnotizen, Klebestreifen oder Büroklammern. Mit Tipp für einen Randnotiz-Code. #Realschulabschluss #Prüfung",
    "Hilfsmittel Deutschprüfung, Randnotizen Lektüre Prüfung, Realschulabschluss 2027 Regeln, Lektüre Prüfung erlaubt", jan=True)
add("ja_hsa1", "hauptschulabschluss-deutsch-2027-bw", K.pin("Hauptschulabschluss Deutsch BW", "Die Prüfung 2027 im Überblick", "180 Minuten · 80 Punkte · 27. April 2027", cards([
    ("Teil A · Sachtexte", "Textverständnis und Rechtschreibung, begründete Stellungnahme (z. B. als Brief oder E-Mail)"),
    ("Teil B · Literatur", "Gedicht oder Prosatext und Ganzschrift mit produktiver Schreibaufgabe"),
    ("Fest stehen", "Stellungnahme 18 Punkte, Schreibaufgabe zur Ganzschrift 8 Punkte")], D, ["A", "B", "!"])
    + note("Neu: Die Projektprüfung gab es zum letzten Mal 2025."), D),
    "Hauptschulabschluss Deutsch 2027 BW: Aufbau, Punkte und Termin auf einen Blick",
    "180 Minuten, 80 Punkte, zwei Teile: Sachtexte mit Stellungnahme (18 Punkte) und Literatur mit Ganzschrift (Schreibaufgabe 8 Punkte). Termin: 27. April 2027. Pflichtlektüren und Vorbereitungsplan im Artikel. #Hauptschulabschluss #Deutschprüfung",
    "Hauptschulabschluss Deutsch 2027, HSA Deutsch BW, Abschlussprüfung Klasse 9, Stellungnahme Prüfung, Deutschprüfung Aufbau", jan=True)
add("ja_hsa2", "hauptschulabschluss-deutsch-2027-bw", K.pin("Hauptschulabschluss Deutsch 2027", "Der Plan bis zur Prüfung", "", cards([
    ("November – Januar", "Lektüre lesen, jede Woche eine kurze produktive Schreibaufgabe"),
    ("Februar", "Begründete Stellungnahme als Brief oder E-Mail"),
    ("März", "Sachtexte und Rechtschreibung, Gedicht oder Prosatext"),
    ("April", "Probeprüfung über 180 Minuten, Lektüre wiederholen")], D, ["1", "2", "3", "4"]), D, light=True),
    "Hauptschulabschluss Deutsch 2027: Vorbereitungsplan von November bis April",
    "Bis Januar die Lektüre, im Februar die Stellungnahme, im März Sachtexte und Gedicht, im April die Probeprüfung: der Vorbereitungsplan für den Hauptschulabschluss Deutsch 2027 in Baden-Württemberg. #Hauptschulabschluss #Prüfungsvorbereitung",
    "Hauptschulabschluss Vorbereitung, HSA 2027 Plan, Prüfungsvorbereitung Deutsch Klasse 9, Stoffverteilungsplan HSA", jan=True)

# ---------- Deutsch: Stilmittel, Rechtschreibung ----------
add("ja_stil1", "stilmittel-liste-beispiele", K.pin("Deutsch · Klasse 7–10", "Stilmittel in 4 Gruppen", "so merkst du sie dir", grid([
    ("Bilder", "Metapher, Vergleich, Personifikation, Symbol"), ("Klang", "Alliteration, Lautmalerei, Reim"),
    ("Wiederholung und Satzbau", "Anapher, Parallelismus, Chiasmus, Inversion, Ellipse, Aufzählung, Klimax"),
    ("Gedanke und Haltung", "Ironie, Hyperbel, Euphemismus, Antithese, rhetorische Frage, Neologismus")], D)
    + note("Tipp: pro Woche eine Gruppe lernen"), D),
    "Stilmittel lernen: die 20 wichtigsten in 4 Gruppen – Spickzettel Deutsch Klasse 7–10",
    "Bilder, Klang, Wiederholung und Satzbau, Gedanke und Haltung: So ordnest du die 20 wichtigsten Stilmittel und merkst sie dir. Liste mit Beispielen und Wirkung im Artikel. #Stilmittel #Deutschunterricht",
    "Stilmittel Liste, Stilmittel lernen, rhetorische Mittel, sprachliche Mittel, Stilmittel Klasse 8, Gedichtanalyse")
add("ja_stil2", "stilmittel-liste-beispiele", K.pin("Deutsch · Analyse", "Stilmittel richtig deuten", "Der 3-Schritt", cards([
    ("Benennen", "Welches Stilmittel ist es?"),
    ("Belegen", "Wo steht es? Kurz zitieren mit Zeilen- oder Versangabe."),
    ("Deuten", "Wie wirkt es – und was sagt das über Text, Figur oder Stimmung?")], D, ["1", "2", "3"])
    + note("Typischer Fehler: „Die Metapher wirkt schön.“ – das ist keine Wirkung."), D, light=True),
    "Stilmittel in der Analyse: Benennen, Belegen, Deuten – der 3-Schritt mit Beispiel",
    "Ein Stilmittel nur zu benennen, bringt kaum Punkte. Mit dem 3-Schritt Benennen, Belegen, Deuten wird daraus ein Satz für die Gedicht- oder Prosaanalyse. Formulierungen im Artikel. #Stilmittel #Gedichtanalyse",
    "Stilmittel Wirkung, Stilmittel Analyse, Gedichtanalyse Stilmittel, Stilmittel deuten, Deutsch Klasse 9")
add("ja_stil3", "stilmittel-liste-beispiele", K.pin("Deutsch · Klasse 7–10", "6 Stilmittel mit Beispiel", "", grid([
    ("Alliteration", "Milch macht müde Männer munter."), ("Anapher", "Ich warte. Ich hoffe. Ich bange."),
    ("Hyperbel", "Ich habe dir das schon tausendmal gesagt!"), ("Metapher", "Er hat ein Herz aus Stein."),
    ("Personifikation", "Der Wind heult ums Haus."), ("Vergleich", "Sie war schnell wie der Wind.")], D), D, light=True),
    "6 Stilmittel mit Beispielsatz: Alliteration, Anapher, Hyperbel, Metapher, Personifikation, Vergleich",
    "Sechs häufige Stilmittel mit je einem Beispielsatz zum Merken. Die Liste mit 20 Stilmitteln, Wirkung und Selbsttest steht im Artikel. #Stilmittel #Deutschunterricht",
    "Stilmittel Beispiele, Metapher Beispiel, Personifikation Beispiel, Anapher, Alliteration, Deutsch Klasse 7")
add("ja_rs1", "rechtschreibung-klasse-5-fehlerprofil", K.pin("Deutsch · Klasse 5", "Rechtschreib-Check in 20 Minuten", "Für jedes Kind ein Fehlerprofil", cards([
    ("5 Minuten", "Kurzer Text mit typischen Stolperstellen, als Diktat oder Lückentext"),
    ("10 Minuten", "Die Kinder schreiben in Ruhe, du liest langsam vor"),
    ("5 Minuten", "Einsammeln – die Auswertung machst du später mit dem Bogen")], D, ["1", "2", "3"])
    + note("Nach dem Halbjahr wiederholen: Der Vergleich zeigt den Fortschritt schwarz auf weiß."), D),
    "Rechtschreibung Klasse 5: in 20 Minuten zum Fehlerprofil – und nach dem Halbjahr vergleichen",
    "Ein kurzer Rechtschreib-Check zeigt für jedes Kind, wo es hakt. Nach dem Halbjahr mit einem ähnlichen Text wiederholen – der Vergleich zeigt den Fortschritt. Diagnose-Diktat und Auswertungsbogen kostenlos. #Rechtschreibung #Diagnose",
    "Rechtschreibung Klasse 5, Fehlerprofil, Rechtschreibdiagnose, Diagnosediktat, Förderplan Rechtschreibung", jan=True)
add("ja_rs2", "rechtschreibung-klasse-5-fehlerprofil", K.pin("Deutsch · Klasse 5/6", "Die 4 häufigsten Fehler in Klasse 5", "", cards([
    ("Großschreibung", "„Beim Laufen“, „das Schöne“: Nominalisierungen"),
    ("Ableiten und Verlängern", "d oder t? Hund – Hunde"),
    ("Dehnung und Schärfung", "Doppelkonsonanten, ck und tz"),
    ("Zeichensetzung", "Komma vor „dass“, wörtliche Rede")], D, ["1", "2", "3", "4"])
    + note("Zu jedem Schwerpunkt gibt es ein kostenloses Übungsheft."), D, light=True),
    "Rechtschreibung Klasse 5: die 4 häufigsten Fehlerschwerpunkte und wie du sie förderst",
    "Großschreibung, Ableiten und Verlängern, Dehnung und Schärfung, Zeichensetzung: die vier häufigsten Fehlerschwerpunkte in Klasse 5 – mit kostenlosen Übungsheften als Förderplan. #Rechtschreibung #Deutschunterricht",
    "Rechtschreibfehler Klasse 5, Rechtschreibung üben, Nominalisierung, Ableiten Verlängern, Förderung Rechtschreibung")
add("ja_dd1", "das-oder-dass", K.pin("Deutsch · Klasse 5–7", "das oder dass?", "Die Ersatzprobe", cards([
    ("Passt „welches“ oder „dieses“?", "Dann schreibst du das."), ("Passt nichts davon?", "Dann schreibst du dass.")], D, ["das", "dass"])
    + note("Das Buch, das ich lese … · Ich weiß, dass du recht hast."), D, light=True),
    "das oder dass? Die Ersatzprobe mit welches und dieses – Regel und Übungen Klasse 5–7",
    "Passt „welches“ oder „dieses“, schreibst du das – sonst dass. Die Regel mit Beispielsätzen, Übungen und Lösungen im Artikel. #Rechtschreibung #Deutschunterricht",
    "das oder dass, das dass Regel, Ersatzprobe, Rechtschreibung Klasse 6, Deutsch Klasse 5")

# ---------- Referendariat ----------
add("ja_ziel1", "stundenziel-formulieren", K.pin("Referendariat · Lehrprobe", "Stundenziel formulieren", "Die Formel", cards([
    ("Operator", "ein beobachtbares Verb: bestimmen, erklären, vergleichen, begründen"),
    ("Inhalt", "genau der Ausschnitt: „den Wendepunkt einer Kurzgeschichte“"),
    ("„indem“ + Tätigkeit", "was in der Stunde passiert: am Text belegen, in einer Tabelle ordnen")], REF, ["1", "2", "3"])
    + note("Die Schülerinnen und Schüler können [Operator + Inhalt], indem sie [Tätigkeit]."), REF),
    "Stundenziel formulieren: die Formel mit Operator, Inhalt und indem – für Lehrprobe und Entwurf",
    "Mit der Formel Operator + Inhalt + „indem“-Teil formulierst du ein überprüfbares Stundenziel in zwei Minuten. Gute und schwache Beispiele aus Deutsch, GK und WBS im Artikel. #Referendariat #Lehrprobe",
    "Stundenziel formulieren, Stundenziel Beispiel, Lehrprobe Stundenziel, Unterrichtsentwurf Ziel, Referendariat Realschule")
add("ja_ziel2", "stundenziel-formulieren", K.pin("Referendariat · Lehrprobe", "Der 30-Sekunden-Check", "fürs Stundenziel", cards([
    ("Beobachtbarer Operator?", ""), ("Inhalt klein genug für eine Stunde?", ""),
    ("Produkt oder Äußerung, an der du den Erfolg siehst?", ""), ("„indem“-Teil passt zur Erarbeitung?", ""),
    ("In der Reflexion sagen, ob es geklappt hat – und woran?", "")], REF, ["✓"] * 5), REF, light=True),
    "Stundenziel prüfen: der 30-Sekunden-Check vor jeder Lehrprobe",
    "Fünf Fragen, mit denen du dein Stundenziel vor der Lehrprobe prüfst: Operator, Umfang, Produkt, Passung zur Erarbeitung und Reflexion. Formel und Beispiele im Artikel. #Referendariat #Lehrprobe",
    "Stundenziel Checkliste, Lehrprobe Tipps, Referendariat Stundenziel, Unterrichtsbesuch, Lehramt")
add("ja_entw1", "unterrichtsentwurf-schreiben", K.pin("Referendariat · Unterrichtsentwurf", "Die Phasen einer Stunde", "in 45 Minuten", cards([
    ("Einstieg", "Frage der Stunde entstehen lassen"), ("Erarbeitung", "Die Klasse arbeitet selbst, mit klarem Auftrag – größter Anteil"),
    ("Sicherung", "Ergebnisse festhalten, Tafelbild"), ("Vertiefung / Transfer", "optional: auf ein neues Beispiel anwenden"),
    ("Abschluss", "Rückbezug auf die Frage vom Anfang")], REF, ["5–8", "↑", "8–12", "+", "2–3"])
    + note("Je Wechsel etwa zwei Minuten einplanen."), REF),
    "Unterrichtsentwurf: die Phasen einer 45-Minuten-Stunde mit Zeiten und typischen Fehlern",
    "Einstieg, Erarbeitung, Sicherung, Transfer und Abschluss: die Phasen einer Stunde mit Zeitrahmen für 45 Minuten. Aufbau des Entwurfs und Checkliste im Artikel. #Referendariat #Unterrichtsentwurf",
    "Unterrichtsentwurf schreiben, Verlaufsplan, Phasen Unterrichtsstunde, Lehrprobe Planung, Referendariat Sek 1")
add("ja_entw2", "unterrichtsentwurf-schreiben", K.pin("Referendariat · Lehrprobe", "Plane rückwärts", "Vom Ziel zum Verlauf", cards([
    ("Stundenziel", "zuerst – wortgleich in Entwurf, Verlaufsplan und Tafelbild"),
    ("Ergebnis", "Was steht am Ende an der Tafel? Das ist dein Erwartungshorizont."),
    ("Weg dorthin", "erst jetzt: Phasen, Aufgaben, Sozialformen"),
    ("Selbst lösen", "alle Aufgaben selbst lösen und aufschreiben")], REF, ["1", "2", "3", "4"])
    + note("Der Test für jeden Satz: Würde die Stunde ohne ihn anders aussehen?"), REF, light=True),
    "Unterrichtsentwurf schreiben: rückwärts planen vom Stundenziel zum Verlaufsplan",
    "Erst das Stundenziel, dann das Ergebnis, dann der Weg: So planst du rückwärts und bekommst einen stimmigen Entwurf. Aufbau, Phasen und Checkliste im Artikel. #Referendariat #Lehrprobe",
    "Unterrichtsentwurf Aufbau, Verlaufsplan erstellen, Erwartungshorizont, Lehrprobe Entwurf, Referendariat")
add("ja_gm1", "g-und-m-niveau-differenzieren", K.pin("Realschule BW · Stand 01.12.2026", "G und M: Was gilt?", "", cards([
    ("Klasse 5", "dient seit 01.08.2025 der Orientierung"),
    ("Ab Klasse 6", "Unterricht auf Niveau G oder M"),
    ("Förderung", "„in binnendifferenzierender Form“ (§ 7 Abs. 4 SchG)"),
    ("Niveauwechsel", "zum Ende eines Schulhalbjahrs möglich"),
    ("Bewertung", "auf dem zugewiesenen Niveau")], W, ["5", "6", "§", "↔", "✓"])
    + note("Keine Rechtsberatung."), W),
    "G- und M-Niveau an der Realschule BW: was gilt – Niveauwechsel zum Halbjahr",
    "Klasse 5 zur Orientierung, ab Klasse 6 Niveau G oder M, Förderung binnendifferenzierend, Niveauwechsel zum Ende eines Schulhalbjahrs: die Regeln auf einen Blick (Stand 01.12.2026). #Realschule #Differenzierung",
    "G und M Niveau, Niveauwechsel Realschule, Klappklasse Regeln, Realschule BW Niveau, Binnendifferenzierung", jan=True)
add("ja_gm2", "g-und-m-niveau-differenzieren", K.pin("G und M in einer Klasse", "3 Methoden für den Anfang", "Ein Gegenstand, zwei Wege", cards([
    ("Basis-Plus-Aufgaben", "Oben Basis, unten Plus. Plus heißt: anderer Denkschritt."),
    ("Tippkarten", "Drei gestufte Hilfen am Pult"),
    ("Klassenarbeit mit Basisteil", "Gemeinsamer Basisteil, dann ein G- und ein M-Teil")], W, ["1", "2", "3"]), W, light=True),
    "G und M in einer Klasse: 3 Methoden zum Differenzieren ohne doppelte Vorbereitung",
    "Basis-Plus-Aufgaben, Tippkarten und eine Klassenarbeit mit Basisteil: drei Methoden, mit denen G- und M-Niveau am selben Gegenstand arbeiten. Kostenloses Starterpaket im Artikel. #Differenzierung #Realschule",
    "Differenzieren G M, Basis Plus Aufgaben, Tippkarten, Klappklasse Methoden, Binnendifferenzierung Realschule")

# ---------- KI ----------
add("ja_ki1", "ki-hausaufgaben-schule", K.pin("Für Lehrkräfte · Klasse 5–10", "KI bei Hausaufgaben", "Die Zahlen", big([
    ("84 %", "der 12- bis 19-Jährigen haben ChatGPT schon genutzt (JIM 2025)"),
    ("23 %", "lassen Hausaufgaben oft von KI lösen (Bitkom 2025)"),
    ("44 %", "der Schüler würden KI bei Hausaufgaben verbieten (Bitkom 2025)"),
    ("37 %", "der Lehrkräfte verbieten sie (Bitkom 2024)")], MED), MED),
    "KI bei Hausaufgaben: 84 % haben ChatGPT genutzt – verbieten oder nutzen?",
    "84 % der 12- bis 19-Jährigen haben ChatGPT schon genutzt, 23 % lassen Hausaufgaben oft von KI lösen. Die Zahlen, was in Baden-Württemberg gilt und fünf Wege für die Praxis im Artikel. #KI #Hausaufgaben",
    "KI Hausaufgaben, ChatGPT Schule, KI Schule Regeln, ChatGPT Hausaufgaben, KI im Unterricht")
add("ja_ki2", "ki-hausaufgaben-schule", K.pin("Für jede Aufgabe", "Die KI-Ampel", "So weiß die Klasse, was gilt", card("Rot: ohne KI", "Rechtschreibübung, Gedicht lernen, eigener Tagebucheintrag", "●", RED)
    + card("Gelb: KI als Helfer", "Begriffe erklären lassen, Ideen sammeln – Nutzung angeben", "●", AMBER)
    + card("Grün: KI erwünscht", "KI-Antwort prüfen und verbessern, Quellen kontrollieren", "●", GREEN)
    + note("Regel: Keine persönlichen Daten in einen Chatbot."), MED, light=True),
    "Die KI-Ampel für Hausaufgaben: Rot, Gelb, Grün – klare Regeln für die Klasse",
    "Rot ohne KI, Gelb mit KI als Helfer und Angabe, Grün KI erwünscht: Mit der KI-Ampel weiß bei jeder Aufgabe die ganze Klasse, was gilt. Dazu vier faire Regeln im Artikel. #KI #Klassenregeln",
    "KI Ampel, KI Regeln Schule, ChatGPT Regeln Klasse, KI Hausaufgaben Regeln, Medienbildung")
add("ja_ki3", "ki-hausaufgaben-schule", K.pin("Hausaufgaben im KI-Zeitalter", "5 Wege, die funktionieren", "", cards([
    ("Den Weg sichtbar machen", "Stichpunkte, Entwurf und Endfassung abgeben"),
    ("Bezug zum Unterricht", "„Vergleiche mit unserem Tafelbild vom Montag“"),
    ("KI bewusst einbauen", "KI-Text schreiben lassen und drei Schwächen finden"),
    ("Kurz mündlich nachfragen", "Zwei Fragen am nächsten Tag"),
    ("Schreiben in die Stunde holen", "Texte im Unterricht beginnen, zu Hause überarbeiten")], MED, ["1", "2", "3", "4", "5"]), MED),
    "Hausaufgaben im KI-Zeitalter: 5 Wege, die auch mit ChatGPT funktionieren",
    "Den Weg sichtbar machen, Bezug zum Unterricht, KI bewusst einbauen, mündlich nachfragen und Schreiben in die Stunde holen: fünf praktische Wege für Hausaufgaben trotz KI. #KI #Hausaufgaben",
    "Hausaufgaben KI, ChatGPT Hausaufgaben Lösung, KI Unterricht Ideen, Hausaufgaben neu denken")
add("ja_ki4", "ki-im-unterricht-klasse-7-9", K.pin("Medienbildung · Klasse 7–9", "Mensch oder Maschine?", "Eine Stunde zu KI – auch ohne Geräte", cards([
    ("Turing-Quiz", "Vier Texte: zwei von Schülern, zwei von einer KI"),
    ("Wie funktioniert das?", "Wort-Vorhersage-Spiel mit der Klasse"),
    ("Fake erkennen", "Prüfkriterien: Quelle, Datum, Details, Gegencheck"),
    ("Unsere KI-Regeln", "Drei Regeln für Hausaufgaben")], MED, ["10", "15", "15", "5"]), MED),
    "KI im Unterricht Klasse 7–9: Stundenidee „Mensch oder Maschine?“ in 45 Minuten",
    "Turing-Quiz, Wort-Vorhersage-Spiel, Fakes erkennen und gemeinsame KI-Regeln: eine Stunde zu ChatGPT & Co. für Klasse 7–9, die auch ganz ohne Geräte funktioniert. #KI #Medienbildung",
    "KI Unterricht Klasse 7, ChatGPT erklären Schüler, KI Stunde, Medienbildung Klasse 8, Fake News erkennen")
add("ja_ki5", "ki-im-unterricht-klasse-7-9", K.pin("Medienbildung · Klasse 7–9", "KI in 3 Sätzen", "Was Schüler wissen sollten", cards([
    ("KI rät", "Ein Sprachmodell berechnet, welches Wort wahrscheinlich als Nächstes kommt."),
    ("KI kann sich irren", "Antworten klingen überzeugend, können aber erfunden sein."),
    ("KI braucht Daten", "Persönliche Daten haben in einem Chatbot nichts zu suchen.")], MED, ["1", "2", "3"]), MED, light=True),
    "KI einfach erklärt in 3 Sätzen: Was Schüler über ChatGPT wissen sollten",
    "KI rät, KI kann sich irren, KI braucht Daten: drei Sätze, die Schülerinnen und Schüler über Sprach-KIs wie ChatGPT wissen sollten. Stundenidee im Artikel. #KI #Medienbildung",
    "KI erklärt Schüler, ChatGPT einfach erklärt, Halluzinieren KI, Medienkompetenz, KI Klasse 7")

# ---------- Gemeinschaftskunde / Lehrerzimmer-Debatten ----------
add("ja_sm1", "social-media-verbot-kinder", K.pin("Gemeinschaftskunde · Stand 23.11.2026", "Social Media ab 13, 15 oder 16?", "Die Vorschläge im Vergleich", cards([
    ("EU-Kommission (KIDS Act)", "unter 13 kein Zugang, Mini-Konto 13–15, eigenes Konto ab 15"),
    ("Bundesregierung (Eckpunkte)", "unter 13 grundsätzlich nicht, 13–18 abgestuft"),
    ("Europaparlament (2025)", "Mindestalter 16, ab 13 mit Zustimmung der Eltern"),
    ("Australien", "Verbot für unter 16-Jährige seit Dezember 2025")], GK, ["EU", "DE", "EP", "AU"])
    + note("In Deutschland und der EU ist noch nichts beschlossen."), GK),
    "Social Media ab 13, 15 oder 16? Die Vorschläge von EU und Bundesregierung im Vergleich",
    "KIDS Act der EU, Eckpunkte der Bundesregierung, Europaparlament und Australien: Welche Altersgrenzen für Social Media diskutiert werden (Stand 23.11.2026) – mit Pro und Contra für den Unterricht. #SocialMedia #Gemeinschaftskunde",
    "Social Media Verbot Kinder, Social Media Altersgrenze, KIDS Act, Social Media ab 16, Gemeinschaftskunde Unterricht")
add("ja_sm2", "social-media-verbot-kinder", K.pin("Gemeinschaftskunde · Klasse 8–10", "Altersgrenze für Social Media?", "Pro und Contra", two(
    ("Pro", GREEN, [("Schutz", "weniger Suchtfunktionen und Cybermobbing"), ("Eltern entlasten", "„Alle anderen dürfen aber“ fällt weg"), ("Gesundheit", "besserer Schlaf, weniger Vergleichsdruck")]),
    ("Contra", RED, [("Grundrechte", "Recht auf Information und Meinungsäußerung"), ("Umgehung", "Altersprüfungen werden ausgetrickst"), ("Datenschutz", "alle müssen ihr Alter nachweisen")])), GK, light=True),
    "Social-Media-Verbot für Kinder: Pro und Contra für Debatte und Stellungnahme",
    "Schutz, Entlastung der Eltern und Gesundheit gegen Grundrechte, Umgehung und Datenschutz: die wichtigsten Argumente zur Altersgrenze für Social Media – als echte politische Streitfrage für Klasse 8–10. #SocialMedia #Debatte",
    "Social Media Verbot Pro Contra, Argumente Social Media, Stellungnahme Social Media, Debatte Unterricht")
add("ja_wd1", "neuer-wehrdienst-unterricht", K.pin("Gemeinschaftskunde · Klasse 9/10", "Neuer Wehrdienst: was gilt", "seit 1. Januar 2026", cards([
    ("Fragebogen", "an alle ab Jahrgang 2008 – für Männer Pflicht, für alle anderen freiwillig"),
    ("Musterung", "für alle 18-jährigen Männer ab 1. Juli 2027 geplant"),
    ("Dienst", "freiwillig, mindestens sechs Monate"),
    ("Wehrpflicht", "nicht zurück – eine Bedarfswehrpflicht müsste der Bundestag eigens beschließen"),
    ("Grundrecht", "Kriegsdienstverweigerung nach Art. 4 Abs. 3 GG")], GK, ["1", "2", "3", "4", "5"]), GK),
    "Neuer Wehrdienst 2026 einfach erklärt: Fragebogen, Musterung, Freiwilligkeit",
    "Seit 1. Januar 2026: Fragebogen ab Jahrgang 2008, Dienst freiwillig, Musterung aller 18-jährigen Männer ab Juli 2027 geplant. Was gilt und wie du das Thema neutral unterrichtest, steht im Artikel. #Wehrdienst #Gemeinschaftskunde",
    "Wehrdienst 2026, neuer Wehrdienst erklärt, Musterung 2027, Wehrdienst Unterricht, Gemeinschaftskunde Klasse 10", jan=True)
add("ja_wd2", "neuer-wehrdienst-unterricht", K.pin("Neuer Wehrdienst · die Zahlen", "Was die Zahlen zeigen", "beide Seiten lesen sie anders", cards([
    ("rund 96 %", "Rücklauf der Fragebögen bei Männern (Juni 2026)"), ("gut 530", "feste Zusagen aus der Fragebogen-Aktion (Juni 2026)"),
    ("rund 38.500", "Bewerbungen bei der Bundeswehr 2026 (+24 %)"), ("16.869", "Anträge auf Kriegsdienstverweigerung bis 31.10.2026 – 2025 waren es 3.879")], GK), GK, light=True),
    "Neuer Wehrdienst in Zahlen: Rücklauf, Bewerbungen, Verweigerungen – Stand 2026",
    "96 % Rücklauf bei Männern, rund 38.500 Bewerbungen, gut 530 feste Zusagen und 16.869 Anträge auf Verweigerung: die Zahlen zum neuen Wehrdienst und wie beide Seiten sie lesen. #Wehrdienst #Unterricht",
    "Wehrdienst Zahlen, Kriegsdienstverweigerung 2026, Bundeswehr Bewerbungen, Wehrdienst Debatte")
add("ja_jk1", "jugendkriminalitaet-strafmuendigkeit", K.pin("Gemeinschaftskunde · Klasse 8/9", "Jugendkriminalität: die Zahlen", "und wie man sie liest", big([
    ("14", "Strafmündigkeit seit 1923 (§ 19 StGB)"), ("95.410", "tatverdächtige Kinder bundesweit 2025"),
    ("80 %", "der tatverdächtigen Kinder fallen nur einmal auf"), ("1.243", "Kinder bei Gewaltdelikten in BW 2025 (vor zehn Jahren: 456)")], GK)
    + note("Die PKS zählt Verdachtsfälle, die der Polizei bekannt werden (Hellfeld)."), GK),
    "Jugendkriminalität in Zahlen: Strafmündigkeit, tatverdächtige Kinder, Baden-Württemberg",
    "Strafmündig ab 14 seit 1923, 95.410 tatverdächtige Kinder 2025, 80 % fallen nur einmal auf: die Zahlen zur Debatte um die Strafmündigkeit – und wie man sie richtig liest. #Jugendkriminalität #Gemeinschaftskunde",
    "Jugendkriminalität Zahlen, Strafmündigkeit, Strafmündigkeit senken, Jugendstrafrecht Unterricht, PKS 2025")
add("ja_jk2", "jugendkriminalitaet-strafmuendigkeit", K.pin("Gemeinschaftskunde · Klasse 8/9", "Jugendstrafrecht nach Alter", "", cards([
    ("unter 14", "schuldunfähig: kein Strafverfahren, Jugendamt und Familiengericht reagieren"),
    ("14 bis 17", "bedingt strafmündig: Jugendgerichtsgesetz – Erziehungsmaßregeln, Auflagen, Jugendarrest, Jugendstrafe"),
    ("18 bis 20", "Heranwachsende: Jugend- oder Erwachsenenstrafrecht, je nach Reife")], GK, ["<14", "14", "18"])
    + note("Leitgedanke: Erziehung – Strafe ist das letzte Mittel."), GK, light=True),
    "Jugendstrafrecht einfach erklärt: was unter 14, mit 14 bis 17 und mit 18 bis 20 gilt",
    "Unter 14 schuldunfähig, 14 bis 17 bedingt strafmündig nach Jugendgerichtsgesetz, 18 bis 20 je nach Reife: das Jugendstrafrecht auf einen Blick. Debatte und Unterrichtsidee im Artikel. #Jugendstrafrecht #Gemeinschaftskunde",
    "Jugendstrafrecht erklärt, Strafmündigkeit Alter, Jugendgerichtsgesetz, Rechtskunde Unterricht, Gemeinschaftskunde Klasse 9")
add("ja_neu1", "politische-neutralitaet-lehrer", K.pin("Für Lehrkräfte aller Fächer", "Wie neutral müssen Lehrkräfte sein?", "Der Beutelsbacher Konsens (1976)", cards([
    ("Überwältigungsverbot", "nicht zu einer „erwünschten Meinung“ drängen"),
    ("Kontroversitätsgebot", "Umstrittenes kontrovers darstellen – Gesichertes nicht als offene Frage"),
    ("Schülerorientierung", "eigene Interessen erkennen und vertreten")], GK, ["1", "2", "3"])
    + note("Parteipolitisch neutral – aber nicht wertneutral."), GK),
    "Politische Neutralität von Lehrkräften: der Beutelsbacher Konsens einfach erklärt",
    "Überwältigungsverbot, Kontroversitätsgebot, Schülerorientierung: Was der Beutelsbacher Konsens verlangt – und warum Schule parteipolitisch neutral, aber nicht wertneutral ist. #Lehrkräfte #PolitischeBildung",
    "Beutelsbacher Konsens, Neutralität Lehrer, politische Bildung Schule, Neutralitätsgebot Lehrkräfte")
add("ja_neu2", "politische-neutralitaet-lehrer", K.pin("Für Lehrkräfte", "Darf ich das im Unterricht?", "", cards([
    ("Meine Meinung zu einer politischen Frage sagen", "wenn sie als meine Meinung gekennzeichnet ist"),
    ("Sagen, welche Partei ich wähle", "verletzt die parteipolitische Neutralität"),
    ("Mit Parteibutton unterrichten", "widerspricht der Zurückhaltung im Dienst"),
    ("Positionen aller Parteien gleich prüfen", "an belegbaren Aussagen"),
    ("Menschenfeindlichen Aussagen widersprechen", "ist sogar Pflicht")], GK, ["✓", "✗", "✗", "✓", "✓"]), GK, light=True),
    "Darf ich als Lehrkraft meine Meinung sagen? 5 Fälle zur politischen Neutralität",
    "Meinung sagen ja, Wahlempfehlung nein, Parteibutton nein, Parteien gleich prüfen ja, menschenfeindlichen Aussagen widersprechen ist Pflicht: die Übersicht „Darf ich …?“ im Artikel. #Lehrkräfte #Neutralität",
    "Lehrer Meinung sagen, Neutralität Schule, Lehrer Wahlempfehlung, politische Neutralität Unterricht")
add("ja_sch1", "schulschwaenzen-fehlzeiten", K.pin("Für Klassenlehrkräfte", "Schwänzen ist nicht gleich Schwänzen", "", cards([
    ("Schwänzen", "bewusst, ohne Entschuldigung – die Eltern wissen meist nichts"),
    ("Schulverweigerung", "die Eltern wissen Bescheid, oft Ängste oder Konflikte"),
    ("Schulangst", "starke Angst, etwa vor Prüfungen oder wegen Mobbing"),
    ("Zurückhalten", "das Kind bleibt zu Hause, weil die Eltern es wollen")], KL, ["1", "2", "3", "4"]), KL),
    "Schulschwänzen und Fehlzeiten: 4 Formen von Schulabsentismus erkennen",
    "Schwänzen, Schulverweigerung, Schulangst und Zurückhalten durch die Eltern: vier Formen mit fließenden Übergängen. Was in Baden-Württemberg gilt und was Klassenlehrkräfte tun können, steht im Artikel. #Schulabsentismus #Klassenlehrer",
    "Schulschwänzen, Schulabsentismus, Schulverweigerung, Fehlzeiten Schule, Klassenlehrer Tipps")
add("ja_sch2", "schulschwaenzen-fehlzeiten", K.pin("Für Klassenlehrkräfte", "Fehlzeiten: was du tun kannst", "", cards([
    ("Muster suchen", "immer montags? immer vor Klassenarbeiten?"),
    ("Früh reagieren", "„Mir ist aufgefallen … Wie geht es dir?“"),
    ("Eltern einbinden", "Gespräch mit Protokoll und Termin zum Nachfassen"),
    ("Nicht allein bleiben", "Beratungslehrkraft, Schulsozialarbeit, Schulpsychologie"),
    ("Rückweg planen", "schrittweise Rückkehr, feste Ansprechperson")], KL, ["1", "2", "3", "4", "5"])
    + note("Orientierung pro Halbjahr: 11–20 Fehltage problematisch, 21–40 ernst, über 40 massiv"), KL, light=True),
    "Fehlzeiten in der Klasse: 5 Schritte für Klassenlehrkräfte – mit Richtwerten pro Halbjahr",
    "Muster suchen, früh reagieren, Eltern einbinden, Hilfe holen und den Rückweg planen: was Klassenlehrkräfte bei Fehlzeiten tun können. Mit Richtwerten aus der Forschung pro Halbjahr. #Fehlzeiten #Klassenlehrer",
    "Fehlzeiten Schule, Schulschwänzen was tun, Klassenlehrer Elterngespräch, Absentismus Schule", jan=True)
