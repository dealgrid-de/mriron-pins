# -*- coding: utf-8 -*-
"""Pins im Instagram-Design für Januar 2027 (Artikel + Material)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import ig, mats
L = mats.L; U = "https://mriron.de/"; AB = "Unterrichtsideen & Tipps für Lehrkräfte"
X = []
S = "Speichern für später."


def kwj(m):
    k = mats.T.keywords(m)
    return ", ".join(k) if isinstance(k, list) else k


def a(tag, url, html, title, desc, kw, board=AB, jan=False):
    assert len(title) <= 100, title
    X.append(dict(kind="ig", tag=tag, html=html, title=title, desc=desc, link=url, kw=kw, board=board, jan=jan))


o = lambda t: f'<span class="o">{t}</span>'

# ---------------- Artikel ----------------
a("i_wood", U + "woodwalkers-unterrichtsmaterial/", ig.pin("Lektüre, Klasse 5/6", "Woodwalkers", note=f'29 Kapitel<br>→ {o("10 Etappen")}', note_sub="Lese-Check nach jedem Abschnitt, drei Niveaus, Escape-Rätsel zum Abschluss.", stamp="KLASSE 5/6", bottom="Ablaufplan und Ideen im Artikel.", button="mriron.de"),
  "Woodwalkers in Klasse 5/6: 29 Kapitel in 10 Etappen – Lektüre planen", "So wird „Woodwalkers – Carags Verwandlung“ zur Klassenlektüre: zehn Etappen, Lese-Check nach jedem Abschnitt, drei Niveaus und ein Escape-Rätsel. #Woodwalkers #Lektüre",
  "Woodwalkers Unterricht, Woodwalkers Lektüre Klasse 5, Carags Verwandlung, Lektüre Klasse 6")
a("i_hp", U + "harry-potter-unterrichtsmaterial/", ig.pin("Serienstart 25.12.2026", "Hogwarts im Januar", note=f'Erst {o("lesen")},<br>dann {o("vergleichen")}', note_sub="Die erste Staffel erzählt Band 1 – jede Woche eine neue Folge bis Februar 2027.", stamp="KLASSE 5/6", bottom="Buch und Serie im Unterricht.", button="mriron.de"),
  "Harry Potter im Januar: erst lesen, dann mit der Serie vergleichen – Deutsch Klasse 5/6", "Die neue Serie erzählt in der ersten Staffel den ersten Band. So nutzt du den Serienstart für die Lektüre „Harry Potter und der Stein der Weisen“ in Klasse 5/6. #HarryPotter #Lektüre",
  "Harry Potter Unterricht, Harry Potter Serie Schule, Stein der Weisen Lektüre, Lektüre Klasse 5", jan=True)
a("i_tschick", U + "tschick-unterrichtsmaterial/", ig.pin("Tschick, Klasse 8/9", "Helden oder Straftäter?", note=f'Maik und Tschick:<br>{o("Stellungnahme")}', note_sub="mit Argumenten aus dem Roman", stamp="SCHREIBAUFGABE", bottom="Mehr Schreibaufgaben im Artikel.", button="mriron.de"),
  "Tschick: „Helden oder Straftäter?“ – Stellungnahme als Schreibaufgabe Klasse 8/9", "Maik und Tschick – Helden oder Straftäter? Eine Stellungnahme mit Argumenten aus dem Roman. Weitere Schreibaufgaben und den Ablaufplan findest du im Artikel. #Tschick #Stellungnahme",
  "Tschick Stellungnahme, Tschick Schreibaufgabe, Tschick Unterricht, Lektüre Klasse 8")
a("i_erebos", U + "erebos-unterrichtsmaterial/", ig.pin("Erebos, Klasse 8/9", "Nicht verteufeln!", note=f'Woran merke ich, dass ein {o("Spiel")} mich steuert?', note_size=60, stamp="GAMING", pink="Gaming-Glossar als Einstieg", bottom="Tipps zur Lektüre im Artikel.", button="mriron.de"),
  "Erebos im Unterricht: Woran merke ich, dass ein Spiel mich steuert? – Klasse 8/9", "Nicht „Games sind schlecht“, sondern: Woran merke ich, dass ein Spiel oder eine App mich steuert? Tipps für Gaming in der Klasse und die Lektüre Erebos. #Erebos #Medienbildung",
  "Erebos Unterricht, Gaming Schule, Mediensucht Unterricht, Lektüre Klasse 9")
a("i_panem", U + "tribute-von-panem-unterrichtsmaterial/", ig.pin("Neuer Panem-Film im Kino", "Jetzt Panem lesen", lines=[("Show und Wahrheit", ""), ("Macht und Widerstand", ""), ("Hunger und Ungerechtigkeit", "")], pink="Klasse 8 bis 10", bottom="Ablaufplan und Themen im Artikel.", button="mriron.de"),
  "Die Tribute von Panem jetzt lesen: Show, Macht, Ungerechtigkeit – Klasse 8 bis 10", "Seit dem 19. November läuft „Sunrise on the Reaping“ im Kino – der beste Anlass für die Lektüre. Themen mit Bezug zur Gegenwart und Ablaufplan im Artikel. #Panem #Lektüre",
  "Tribute von Panem Unterricht, Panem Lektüre, Dystopie Klasse 9, Lektüre Klasse 10")
a("i_rico", U + "rico-oskar-tieferschatten-unterrichtsmaterial/", ig.pin("Rico & Oskar, Klasse 5/6", "Was heißt „klug“?", note=f'Rico ist {o("tiefbegabt")},<br>Oskar {o("hochbegabt")}', note_sub="Ein Kinderbuch über Anderssein, Freundschaft und Mut.", stamp="KLASSE 5/6", bottom="Lektüre planen – im Artikel.", button="mriron.de"),
  "Rico, Oskar und die Tieferschatten: Was heißt „klug“? – Lektüre Klasse 5/6", "Rico ist „tiefbegabt“, Oskar hochbegabt: Steinhöfels Kinderroman lädt ein, über Anderssein, Freundschaft und Mut zu sprechen. Ablaufplan im Artikel. #Lektüre #Deutschunterricht",
  "Rico Oskar Unterricht, Rico und Oskar Klasse 5, Lektüre Klasse 6, Anderssein Unterricht")
a("i_ziel", U + "stundenziel-formulieren/", ig.pin("Referendariat, Lehrprobe", "Das Stundenziel", note=f'… können {o("[Operator + Inhalt]")}, indem sie {o("[Tätigkeit]")}.', note_size=58, stamp="FORMEL", bottom="Beispiele und Fehler im Artikel.", button="mriron.de"),
  "Stundenziel-Formel für die Lehrprobe: Operator + Inhalt + indem", "Die Schülerinnen und Schüler können [Operator + Inhalt], indem sie [Tätigkeit]: mit dieser Formel steht dein Stundenziel in zwei Minuten. #Referendariat #Lehrprobe",
  "Stundenziel Formel, Stundenziel formulieren, Lehrprobe, Referendariat Tipps")
a("i_entw", U + "unterrichtsentwurf-schreiben/", ig.pin("Unterrichtsentwurf", "Plane rückwärts!", lines=[("1. Stundenziel", "wortgleich in Entwurf, Verlauf und Tafelbild"), ("2. Ergebnis", "= dein Erwartungshorizont"), ("3. Weg dorthin", "Phasen, Aufgaben, Sozialformen")], stamp="LEHRPROBE", bottom="Aufbau und Checkliste im Artikel.", button="mriron.de"),
  "Unterrichtsentwurf: rückwärts planen in 3 Schritten – Tipp für die Lehrprobe", "Zuerst das Stundenziel, dann das Ergebnis an der Tafel, dann der Weg dorthin: so planst du rückwärts. Aufbau des Entwurfs und Checkliste im Artikel. #Referendariat #Unterrichtsentwurf",
  "Unterrichtsentwurf, Lehrprobe Planung, Verlaufsplan, Referendariat Realschule")
a("i_gm", U + "g-und-m-niveau-differenzieren/", ig.pin("G und M in einer Klasse", "Ein Gegenstand, zwei Wege", lines=[("Basis für alle", "nennen, beschreiben, entnehmen"), ("Plus für M", "erklären, begründen, vergleichen")], pink="Für M ist das Plus Pflicht.", bottom="Methoden im Artikel.", button="mriron.de"),
  "Differenzieren ohne doppelte Vorbereitung: ein Gegenstand, zwei Wege für G und M", "Alle arbeiten am selben Text: ein Basisteil sichert das G-Ziel, ein Plus-Teil führt zum M-Ziel. Drei Methoden und ein kostenloses Starterpaket im Artikel. #Differenzierung #Realschule",
  "G und M differenzieren, Klappklasse, Basis Plus Aufgaben, Binnendifferenzierung")
a("i_niveau", U + "g-und-m-niveau-differenzieren/", ig.pin("Realschule BW, Klasse 6–10", "Niveauwechsel?", note=f'Zum Ende eines {o("Schulhalbjahrs")} möglich', note_sub="§ 7 Abs. 5 SchG · Stand 01.12.2026, keine Rechtsberatung", stamp="HALBJAHR", bottom="Was für G und M gilt.", button="mriron.de"),
  "Niveauwechsel G und M an der Realschule BW: zum Ende des Schulhalbjahrs möglich", "Ein Wechsel zwischen G- und M-Niveau ist zum Ende eines Schulhalbjahrs möglich (§ 7 Abs. 5 SchG). Alle Regeln zu G und M auf einen Blick im Artikel. #Realschule #Halbjahr",
  "Niveauwechsel Realschule, G Niveau M Niveau, Halbjahr Realschule, Realschule BW", jan=True)
a("i_fehler", U + "rechtschreibung-klasse-5-fehlerprofil/", ig.pin("Rechtschreibung, Klasse 5", "Check nach dem Halbjahr", note=f'Gleicher Check,<br>{o("neuer")} Vergleich', note_sub="Zeigt den Fortschritt schwarz auf weiß – und hilft im Elterngespräch.", stamp="20 MINUTEN", bottom="Diagnose-Diktat kostenlos.", button="mriron.de"),
  "Rechtschreib-Check nach dem Halbjahr wiederholen: Fortschritt sichtbar machen – Klasse 5", "Wiederhole den Rechtschreib-Check nach dem Halbjahr mit einem ähnlichen Text: Der Vergleich zeigt den Kindern ihren Fortschritt. Diagnose-Diktat und Fehlerprofil kostenlos. #Rechtschreibung",
  "Rechtschreibung Klasse 5, Fehlerprofil, Diagnosediktat, Halbjahr Deutsch", jan=True)
a("i_turing", U + "ki-im-unterricht-klasse-7-9/", ig.pin("KI, Klasse 7–9", "Mensch oder Maschine?", lines=[("Turing-Quiz", "zwei Texte von Schülern, zwei von einer KI"), ("Wort-Vorhersage-Spiel", "so rät ein Sprachmodell"), ("Fake erkennen", "Quelle, Datum, Details, Gegencheck")], stamp="OHNE GERÄTE", bottom="Die ganze Stunde im Artikel.", button="mriron.de"),
  "KI-Stunde für Klasse 7–9: Mensch oder Maschine? Turing-Quiz ohne Geräte", "Turing-Quiz, Wort-Vorhersage-Spiel und Fakes erkennen: eine Stunde, die erklärt, wie ChatGPT & Co. funktionieren – ganz ohne Geräte. #KI #Medienbildung",
  "KI Unterricht, Turing Test Schule, ChatGPT erklären, Medienbildung Klasse 7")
a("i_ampel", U + "ki-hausaufgaben-schule/", ig.pin("KI bei Hausaufgaben", "Die KI-Ampel", lines=[("Rot: ohne KI", "z. B. Gedicht auswendig lernen"), ("Gelb: KI als Helfer", "Nutzung angeben"), ("Grün: KI erwünscht", "KI-Antwort prüfen und verbessern")], bottom="Regeln und Zahlen im Artikel.", button="mriron.de"),
  "KI-Ampel für die Klasse: Rot, Gelb, Grün – wann KI bei Hausaufgaben erlaubt ist", "Mit der KI-Ampel steht bei jeder Aufgabe, was gilt: Rot ohne KI, Gelb mit Angabe, Grün ausdrücklich erwünscht. #KI #Hausaufgaben",
  "KI Ampel Schule, KI Regeln Hausaufgaben, ChatGPT Schule Regeln")
a("i_stil", U + "stilmittel-liste-beispiele/", ig.pin("Stilmittel, Klasse 7–10", "„Die Metapher wirkt schön.“", note=f'Das ist {o("keine")} Wirkung.', note_sub="Frag dich: Welches Bild entsteht? Welches Gefühl? Warum genau dieses Wort?", stamp="TYPISCHER FEHLER", head_size=66, bottom="Benennen, belegen, deuten.", button="mriron.de"),
  "Stilmittel deuten: „Die Metapher wirkt schön“ ist keine Wirkung – so geht es richtig", "Ein Stilmittel nur zu benennen, bringt kaum Punkte. Welches Bild entsteht, welches Gefühl? Der 3-Schritt und Formulierungen für die Wirkung im Artikel. #Stilmittel #Deutschunterricht",
  "Stilmittel Wirkung, Stilmittel Analyse, Gedichtanalyse, Deutsch Klasse 9")
a("i_rand", U + "realschulabschluss-deutsch-2027-bw/", ig.pin("Deutschprüfung 2027", "Randnotizen erlaubt!", note=f'Haftnotizen, Klebestreifen, Büroklammern: {o("verboten")}', note_size=56, note_sub="Die Lehrkraft prüft die Bücher vorher.", stamp="LEKTÜRE", bottom="Alle Regeln zur Prüfung.", button="mriron.de"),
  "Deutschprüfung 2027: Randnotizen in der Lektüre erlaubt, Haftnotizen verboten", "In der Deutschprüfung 2027 in Baden-Württemberg sind eigene Bücher mit handschriftlichen Randnotizen erlaubt – Haftnotizen, Klebestreifen und Büroklammern nicht. #Realschulabschluss #Prüfung",
  "Lektüre Prüfung Randnotizen, Hilfsmittel Abschlussprüfung, Realschulabschluss 2027", jan=True)
a("i_oper", U + "realschulabschluss-deutsch-2027-bw/", ig.pin("Realschulabschluss 2027", "Operatoren!", note=f'Nicht beachtet = mindestens {o("die Hälfte")} der Punkte weg', note_size=60, note_sub="„Beschreibe“ und „erläutere“ verwechseln kostet die halbe Aufgabe.", stamp="RSA 2027", bottom="Aufbau und Termine im Artikel.", button="mriron.de"),
  "Realschulabschluss 2027: Operatoren nicht beachtet – mindestens die Hälfte der Punkte weg", "Werden die Operatoren einer Aufgabe nicht oder zu wenig beachtet, wird mindestens die Hälfte der Punkte abgezogen. Deshalb gehören Operatoren in jede Übungsstunde. #Realschulabschluss #Operatoren",
  "Operatoren Deutsch, Realschulabschluss 2027, Deutschprüfung Tipps, Operatoren Prüfung", jan=True)
a("i_hsa", U + "hauptschulabschluss-deutsch-2027-bw/", ig.pin("Hauptschulabschluss 2027", "180 Minuten, 80 Punkte", lines=[("18 Punkte", "begründete Stellungnahme"), ("8 Punkte", "produktive Schreibaufgabe zur Ganzschrift"), ("27. April 2027", "Beginn landesweit um 9 Uhr")], bottom="Aufbau und Plan im Artikel.", button="mriron.de"),
  "Hauptschulabschluss Deutsch 2027: 180 Minuten, 80 Punkte – was fest steht", "Amtlich festgelegt: 80 Punkte insgesamt, 18 für die Stellungnahme und 8 für die Schreibaufgabe zur Ganzschrift. Prüfung am 27. April 2027 um 9 Uhr. #Hauptschulabschluss #Deutschprüfung",
  "Hauptschulabschluss Deutsch 2027, HSA Prüfung Aufbau, Stellungnahme Punkte", jan=True)
a("i_social", U + "social-media-verbot-kinder/", ig.pin("Social Media für Kinder", "13, 15 oder 16?", lines=[("EU-Vorschlag", "eigenes Konto ab 15"), ("Bundesregierung", "unter 13 grundsätzlich nicht"), ("Australien", "Verbot unter 16 seit Dezember 2025")], stamp="NICHTS BESCHLOSSEN", bottom="Stand 23.11.2026 · Pro und Contra im Artikel.", button="mriron.de"),
  "Social Media ab 13, 15 oder 16? Was EU und Bundesregierung planen – Stand November 2026", "EU-Vorschlag: eigenes Konto ab 15. Bundesregierung: unter 13 grundsätzlich nicht. Australien: Verbot unter 16. Beschlossen ist noch nichts. Pro und Contra für den Unterricht im Artikel. #SocialMedia",
  "Social Media Altersgrenze, Social Media Verbot, Gemeinschaftskunde aktuell")
a("i_wehr", U + "neuer-wehrdienst-unterricht/", ig.pin("Gemeinschaftskunde, Klasse 9/10", "„Muss ich da hin?“", note=f'Dienst {o("freiwillig")},<br>Erfassung Pflicht', note_sub="Seit 1.1.2026. Musterung aller 18-jährigen Männer ab 1.7.2027 geplant.", stamp="STAND 11/2026", bottom="Neutral unterrichten – im Artikel.", button="mriron.de"),
  "Neuer Wehrdienst: Dienst freiwillig, Erfassung Pflicht – neutral unterrichten in Klasse 9/10", "Seit dem 1. Januar 2026 gilt: Der Dienst ist freiwillig, die Erfassung ist Pflicht. Was gilt, die Zahlen und beide Seiten der Debatte im Artikel. #Wehrdienst #Gemeinschaftskunde",
  "Wehrdienst Unterricht, Wehrdienst 2026, Musterung 2027, Gemeinschaftskunde Klasse 10", jan=True)
a("i_straf", U + "jugendkriminalitaet-strafmuendigkeit/", ig.pin("Gemeinschaftskunde, Klasse 8/9", "Strafmündig ab 14", note=f'seit {o("1923")}', note_sub="80 % der tatverdächtigen Kinder fallen nur einmal auf.", stamp="PRO & CONTRA", bottom="Zahlen und Debatte im Artikel.", button="mriron.de"),
  "Strafmündig ab 14 – seit 1923: Zahlen und Debatte für Gemeinschaftskunde Klasse 8/9", "Die Strafmündigkeit liegt seit 1923 bei 14 Jahren. 80 % der tatverdächtigen Kinder fallen nur einmal auf. Zahlen, Jugendstrafrecht und beide Seiten der Debatte im Artikel. #Jugendkriminalität",
  "Strafmündigkeit, Jugendkriminalität Unterricht, Jugendstrafrecht, Gemeinschaftskunde")
a("i_neutral", U + "politische-neutralitaet-lehrer/", ig.pin("Für Lehrkräfte", "„Was wählen Sie?“", note=f'Parteipolitisch {o("neutral")} – aber nicht wertneutral.', note_size=60, stamp="BEUTELSBACH 1976", bottom="Darf ich …? Die Übersicht.", button="mriron.de"),
  "Politische Neutralität: Lehrkräfte sind parteipolitisch neutral – aber nicht wertneutral", "Keine Wahlempfehlung, aber Haltung für Menschenwürde und Demokratie: was das Recht und der Beutelsbacher Konsens von Lehrkräften verlangen. #Lehrkräfte #PolitischeBildung",
  "Neutralität Lehrer, Beutelsbacher Konsens, Lehrer Meinung, politische Bildung")
a("i_schwaenz", U + "schulschwaenzen-fehlzeiten/", ig.pin("Für Klassenlehrkräfte", "Immer montags?", note=f'Nicht nur zählen –<br>{o("Muster")} suchen', note_sub="Früh reagieren: „Mir ist aufgefallen … Wie geht es dir?“", stamp="FEHLZEITEN", bottom="Was du tun kannst.", button="mriron.de"),
  "Fehlzeiten erkennen: nicht nur zählen, Muster suchen – Tipps für Klassenlehrkräfte", "Immer montags, immer vor Klassenarbeiten? Wer Muster sucht und früh freundlich nachfragt, erkennt Schulabsentismus rechtzeitig. Schritte und Rechtslage in BW im Artikel. #Klassenlehrer #Fehlzeiten",
  "Fehlzeiten Schule, Schulschwänzen, Klassenlehrer, Schulabsentismus erkennen", jan=True)

# ---------------- Material (eduki) ----------------
def mat(mid, kicker, head, board=None, jan=False, **kw):
    m = L[mid]
    kw.setdefault("button", "eduki")
    a("im" + mid, m["url"], ig.pin(kicker, head, cover=m["cover"], **kw), mats.seo_title(m, "foto") if m["typ"] != "gratis" else mats.seo_title(m, "freebie"),
      mats.desc(m, "foto") if m["typ"] != "gratis" else mats.desc(m, "freebie"), kwj(m), board=board or (mats.B.board_for(m, "A") if m["typ"] != "gratis" else "Kostenlose Arbeitsblätter"), jan=jan)


mat("2366382", "Erste Stunde nach den Ferien?", "Neues Jahr, neue Ziele", note=f'Ziele {o("SMART")} formulieren', note_sub="Zurückblicken, Ziele setzen, dranbleiben", stamp="GRATIS", bottom="Fertige Klassenlehrerstunde.", board="Klassenlehrerstunde Klasse 5–10", jan=True)
mat("2347304", "Klasse 5–10", "Rund ums Halbjahreszeugnis", note=f'Lern-Check<br>+ {o("2 Ziele")}', note_sub="für das zweite Halbjahr", stamp="HALBJAHR", bottom="Mit Lernprofil und Quiz.", board="Klassenlehrerstunde Klasse 5–10", jan=True)
mat("2410319", "Lektüre, Klasse 5/6", "Harry Potter im Unterricht", note=f'{o("17")} Kapitel-Checks', note_sub="Rätsel, Zusammenfassungen, Klassenarbeit", stamp="G · M · E", bottom="Lektüre auf eduki.", jan=True)
mat("2378096", "Lektüre, Klasse 5/6", "Rico, Oskar und die Tieferschatten", note=f'{o("10")} Etappen', note_sub="Lesetests, Zusammenfassungen, Klassenarbeit", stamp="G · M · E", bottom="Lektüre auf eduki.")
mat("2383061", "Lektüre, Klasse 10", "Die Tribute von Panem", note=f'Mit {o("Gegenwarts&shy;bezug")}', note_sub="Schreibaufgaben und Lösungen", stamp="NIVEAU M", bottom="Lektüre auf eduki.")
mat("2346079", "Realschulabschluss 2027", "Prüfung am 27. April", note=f'{o("6 in 1")}<br>Komplettpaket', note_sub="Abschlussprüfung Deutsch 2027", stamp="RSA 2027", bottom="Paket auf eduki.", jan=True)
mat("2338321", "Realschulabschluss 2027", "Generalprobe vor dem 27. April", note=f'Die {o("Probeklausur")}', note_sub="Realschulabschluss Deutsch 2027", stamp="RSA 2027", bottom="Auf eduki ansehen.", jan=True)
mat("2411856", "Hauptschulabschluss 2027", "Beide Prüfungslektüren", note=f'{o("2")} Lektüren<br>in einem Paket', note_sub="Der Tunnelbauer · Über kurz oder lang", stamp="HSA 2027", bottom="Paket auf eduki.", jan=True)
mat("2411874", "Realschulabschluss 2027", "Prüfungslektüren RSA", note=f'{o("3")} Hefte<br>in einem Paket', note_sub="Weggesperrt · Akte Anja · Windstärke 17", stamp="RSA 2027", bottom="Paket auf eduki.", jan=True)
mat("2358857", "Geschichte, Klasse 8/9", "Weimarer Republik", note=f'{o("7")} Lernjobs<br>+ Klassenarbeit', note_sub="von der Revolution 1918 bis 1933", stamp="KOMPLETT", bottom="Paket auf eduki.")
mat("2377937", "Geschichte, Klasse 8–10", "Nationalsozialismus", note=f'{o("7")} Lernjobs<br>+ Klassenarbeit', note_sub="NS und Zweiter Weltkrieg", stamp="KOMPLETT", bottom="Paket auf eduki.")
mat("2377946", "Geschichte, Klasse 8", "Französische Revolution", note=f'{o("7")} Lernjobs<br>+ Klassenarbeit', note_sub="bis 1871", stamp="KOMPLETT", bottom="Paket auf eduki.")
mat("2377955", "Geschichte, Klasse 9", "BRD und DDR", note=f'{o("7")} Lernjobs<br>+ Klassenarbeit', note_sub="von der Stunde null bis zur Einheit", stamp="KOMPLETT", bottom="Paket auf eduki.")
mat("2380403", "Grammatik, Klasse 5/6", "10 Stunden to Go", note=f'{o("10")} fertige<br>Stunden', note_sub="Grammatik von den Wortarten bis zur wörtlichen Rede", stamp="AUSDRUCKEN & LOS", bottom="Paket auf eduki.")
mat("2395385", "Geschichte, Klasse 7", "Mittelalter und Neuzeit", note=f'{o("7")} Lernjobs<br>+ Klassenarbeit', note_sub="von der Burg bis zur Reformation", stamp="KOMPLETT", bottom="Paket auf eduki.")
mat("2380377", "Gemeinschaftskunde, Klasse 9/10", "Sozialstaat, Gesetze, EU", note=f'{o("4")} Lernjobs', note_sub="mit Lehrerheften und Lösungen", stamp="M · E", bottom="Paket auf eduki.")
mat("2338309", "Deutsch, Klasse 7/8", "Aufsatz: 5 Schreibformen", note=f'{o("5")} Schreibformen<br>in einem Paket', note_sub="Aufsatz Klasse 7/8", stamp="KOMPLETT", bottom="Paket auf eduki.")
mat("2331503", "Deutsch, Klasse 5/6", "Rechtschreibung komplett", note=f'Das {o("Komplettpaket")}', note_sub="Rechtschreibung Klasse 5/6", stamp="KOMPLETT", bottom="Paket auf eduki.", jan=True)
