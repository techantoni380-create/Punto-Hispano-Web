"""Versión alemana de los textos legales de legal.py (ortografía suiza: "ss", no "ß").

Mismo contenido y mismo orden que en legal.py. Si cambias uno, cambia el otro.
"""
from legal import COMPANY as C, INSURANCE as I, ul

ADDRESS = f'{C["street"]}, 1. Stock, Büro 181<br>8152 Opfikon, Zürich, Schweiz'
MAIL = f'<a href="mailto:{C["email"]}">{C["email"]}</a>'
TEL = f'<a href="tel:{C["phone_href"]}">{C["phone"]}</a>'

IMPRESSUM = f'''
<p class="legal-lead">Rechtliche Angaben zu Punto Hispano und zur Nutzung dieser Website.</p>
<h2>Worum geht es hier?</h2>
<p>Diese rechtlichen Hinweise regeln die Nutzung der Website {C["web"]}. Inhaberin ist die {C["holding"]}, ein in der Schweiz eingetragenes Unternehmen. Mit der Nutzung der Website akzeptieren Sie die hier festgelegten Bedingungen. Wir empfehlen Ihnen, diese Informationen aufmerksam zu lesen.</p>

<h2>Angaben zum Unternehmen</h2>
<p><strong>{C["holding"]}</strong> ({C["entities"][0][1]})<br>Treuhand und Beratung in der Schweiz<br>{ADDRESS}</p>
<p><strong>E-Mail:</strong> {MAIL}<br><strong>Telefon:</strong> {TEL}<br><strong>Öffnungszeiten:</strong> Montag bis Freitag, 8:00 bis 18:00 Uhr. Wir empfehlen, vorab einen Termin zu vereinbaren.</p>
<p>Die Gesellschaften der Gruppe und ihre Unternehmens-Identifikationsnummern (UID) finden Sie am Ende dieser Seite.</p>

<h2 id="seguros">Versicherungsvermittlung</h2>
<p>Für die Versicherungs- und Vorsorgedienstleistungen der Gruppe ist die <strong>{I["entity"][0]}</strong> ({I["entity"][1]}) zuständig. Sie hat ihren Sitz an derselben Adresse.</p>
<p><strong>Registrierter Vermittler:</strong> {I["person"]}<br><strong>FINMA-Registernummer:</strong> {I["finma"]}<br><strong>Kategorie:</strong> ungebundener Versicherungsvermittler<br><strong>Registrierte Versicherungszweige:</strong> Krankenzusatzversicherung, Lebensversicherung, Motorfahrzeugversicherung und Nichtlebensversicherung</p>
<p>Sie können diese Angaben im <a href="{I["register"]}" target="_blank" rel="noopener">öffentlichen Register der FINMA</a>, der Eidgenössischen Finanzmarktaufsicht, überprüfen.</p>
<p>Vor Abschluss eines Versicherungsvertrags erhalten Sie von uns die Informationen, die das Versicherungsaufsichtsgesetz (Art. 45 ff. VAG) von Vermittlern verlangt. Dazu gehören auch Angaben zu den Entschädigungen, die wir von Versicherungsunternehmen erhalten.</p>

<h2>Nutzungsbedingungen der Website</h2>
<h3>1. Annahme der Bedingungen</h3>
<p>Mit dem Zugriff auf diese Website und ihrer Nutzung erklären Sie sich mit diesen Nutzungsbedingungen einverstanden. Wenn Sie mit einer davon nicht einverstanden sind, empfehlen wir Ihnen, die Website nicht zu nutzen.</p>
<h3>2. Zulässige Nutzung</h3>
<p>Diese Website dient ausschliesslich dazu:</p>
{ul(['Informationen über unsere Dienstleistungen zu erhalten', 'Beratungen und Offerten anzufragen', 'mit unserem Team Kontakt aufzunehmen', 'auf Hilfsmittel und Unterlagen zuzugreifen'])}
<h3>3. Unzulässige Nutzung</h3>
<p>Streng untersagt ist es:</p>
{ul(['die Website für rechtswidrige Tätigkeiten zu nutzen', 'zu versuchen, auf gesperrte Bereiche zuzugreifen', 'Inhalte ohne Genehmigung zu kopieren oder zu vervielfältigen', 'falsche oder irreführende Angaben zu übermitteln', 'den Betrieb der Website zu stören'])}

<h2>Geistiges Eigentum</h2>
<p>Alle Elemente dieser Website sind durch das schweizerische Immaterialgüterrecht und die anwendbaren internationalen Bestimmungen geschützt: Design und Layout, Logos und Marken, Bilder und Fotografien, Icons und Grafiken, Programmcode, Datenbanken, Webarchitektur und Funktionen.</p>
<p>Jede vollständige oder teilweise Vervielfältigung, Verbreitung, öffentliche Wiedergabe, Bearbeitung oder sonstige Verwertung der Inhalte dieser Website ohne ausdrückliche schriftliche Genehmigung von Punto Hispano ist untersagt.</p>

<h2>Verantwortung und Haftungsbeschränkung</h2>
<p>Punto Hispano bemüht sich, diese Website verfügbar und aktuell zu halten. Wir können jedoch weder die ständige Verfügbarkeit der Website noch die völlige Abwesenheit technischer Fehler, die Kompatibilität mit allen Browsern oder einen absoluten Schutz vor Cyberangriffen garantieren.</p>
<p>Als Nutzerin oder Nutzer sind Sie dafür verantwortlich, wahrheitsgemässe und aktuelle Angaben zu machen, Ihre Zugangsdaten vertraulich zu behandeln, die Website verantwortungsvoll und rechtmässig zu nutzen und die Rechte am geistigen Eigentum zu achten.</p>

<h2>Anwendbares Recht und Gerichtsstand</h2>
<p>Diese rechtlichen Hinweise unterstehen dem schweizerischen Bundesrecht und dem Recht des Kantons Zürich. Für alle Streitigkeiten im Zusammenhang mit der Nutzung dieser Website unterwerfen sich die Parteien ausdrücklich der Zuständigkeit der Gerichte in Zürich, Schweiz.</p>

<h2>Häufige Fragen</h2>
<div class="faq">
<details><summary>Welche Rechte habe ich als Nutzerin oder Nutzer der Website?</summary><p>Sie haben Anspruch auf wahrheitsgemässe Informationen über unsere Dienstleistungen, auf den Schutz Ihrer Personendaten nach schweizerischem Recht, auf die Berichtigung oder Löschung Ihrer persönlichen Angaben auf Anfrage und auf eine professionelle Betreuung.</p></details>
<details><summary>Welche Dienstleistungen bietet Punto Hispano in der Schweiz an?</summary><p>Administrative Dienstleistungen und Beratung: Steuern, Rechtsberatung, Migrations- und Ausländerangelegenheiten, Versicherungen und Vorsorge, Sprachkurse (Deutsch und Englisch) und digitale Lösungen für Unternehmen und Privatpersonen.</p></details>
<details><summary>Welche Unterlagen brauche ich für die Treuhanddienstleistungen?</summary><p>In der Regel ein gültiges Ausweisdokument, Ihre Aufenthalts- oder Arbeitsbewilligung für die Schweiz, frühere Steuerunterlagen und die für das jeweilige Anliegen nötigen Dokumente.</p></details>
<details><summary>Welche Vorteile hat ein spezialisiertes Büro in der Schweiz?</summary><p>Kenntnis des schweizerischen Rechts, Erfahrung mit den Verfahren der einzelnen Kantone, Kommunikation auf Spanisch und umfassende Begleitung bei komplexen Vorgängen.</p></details>
</div>

<p>Beachten Sie auch die <a href="privacidad.html">Datenschutzerklärung</a> und die <a href="cookies.html">Cookie-Richtlinie</a>.</p>
<p class="legal-date">Letzte Aktualisierung: 22. Dezember 2026</p>
'''

DATENSCHUTZ = f'''
<p class="legal-lead">Ihre Privatsphäre ist uns wichtig. Hier erklären wir Ihnen, welche Daten wir erheben, wie wir sie verwenden und schützen und welche Rechte Sie nach dem Schweizer Datenschutzgesetz (DSG) und der europäischen Datenschutz-Grundverordnung (DSGVO) haben.</p>
<p>Diese Erklärung gilt, wenn Sie unsere Website besuchen, unsere Dienstleistungen nutzen oder mit uns kommunizieren. Mit der Nutzung unserer Dienstleistungen akzeptieren Sie die hier beschriebenen Vorgehensweisen.</p>

<h2>Wer ist für Ihre Daten verantwortlich?</h2>
<p><strong>{C["holding"]}</strong><br>{ADDRESS}<br>E-Mail: {MAIL} · Telefon: {TEL}</p>

<h2>Welche Daten erheben wir?</h2>
<p>Wir erheben nur die Daten, die wir für unsere Dienstleistungen benötigen. Welche Daten das sind, hängt von der gewünschten Dienstleistung ab.</p>
<h3>Daten, die Sie uns mitteilen</h3>
{ul(['<strong>Identifikation:</strong> Vor- und Nachname, Ausweisdokument (DNI, NIE, Reisepass), Geburtsdatum und Staatsangehörigkeit.',
     '<strong>Kontakt:</strong> E-Mail, Telefon, Postadresse und gegebenenfalls ein Notfallkontakt.',
     '<strong>Berufliche und finanzielle Daten:</strong> Erwerbssituation, Unternehmen und Funktion, Einkommen, Steuerdaten und die für die jeweilige Dienstleistung nötigen Unterlagen.',
     '<strong>Besondere Daten (nur mit Ihrer ausdrücklichen Einwilligung):</strong> Zivilstand, Gesundheitsdaten (für Krankenversicherungen) und Bankdaten. Sie können diese Einwilligung jederzeit widerrufen.'])}
<h3>Daten, die bei der Nutzung dieser Website anfallen</h3>
<p>Die Formulare dieser Website senden Ihre Angaben an die E-Mail-Adresse des von Ihnen gewählten Bereichs. Dafür nutzen wir den externen Dienst FormSubmit (formsubmit.co, von Devro LABS), der den Inhalt des Formulars empfängt und per E-Mail an uns weiterleitet. FormSubmit gibt nicht bekannt, in welchem Land die Daten bearbeitet werden. Eine Bearbeitung ausserhalb der Schweiz und des Europäischen Wirtschaftsraums ist daher möglich. Wenn Sie nicht möchten, dass Ihre Daten über diesen Dienst laufen, schreiben Sie uns bitte direkt eine E-Mail oder rufen Sie uns an. Die Website verwendet keine Analyse- oder Werbetools. Einzelheiten finden Sie in der <a href="cookies.html">Cookie-Richtlinie</a>.</p>

<h2>Wie verwenden wir Ihre Daten?</h2>
{ul(['<strong>Dienstleistungen:</strong> um unsere Dienstleistungen zu erbringen und aufrechtzuerhalten, Zahlungen abzuwickeln und vertragliche Pflichten zu erfüllen.',
     '<strong>Kommunikation:</strong> um Anfragen zu beantworten und Ihnen Dokumente und wichtige Informationen zu Ihren Dienstleistungen zu senden.',
     '<strong>Verbesserung:</strong> um unsere Dienstleistungen und unsere Betreuung zu verbessern.',
     '<strong>Sicherheit und gesetzliche Pflichten:</strong> um Betrug vorzubeugen, das Gesetz einzuhalten, Rechte zu schützen und Streitigkeiten beizulegen.'])}

<h2>Rechtsgrundlage der Bearbeitung</h2>
{ul(['<strong>Vertragserfüllung:</strong> wenn die Bearbeitung nötig ist, um unsere Pflichten Ihnen gegenüber zu erfüllen.',
     '<strong>Einwilligung:</strong> wenn Sie uns diese ausdrücklich für einen bestimmten Zweck erteilt haben.',
     '<strong>Berechtigtes Interesse:</strong> wenn die Bearbeitung für unsere berechtigten Interessen nötig ist und Ihre Rechte nicht überwiegen.',
     '<strong>Gesetzliche Pflicht:</strong> wenn die anwendbaren Vorschriften es verlangen.'])}

<h2>Mit wem teilen wir Ihre Daten?</h2>
<p><strong>Wir verkaufen Ihre Personendaten nicht an Dritte.</strong> Wir geben sie nur weiter an:</p>
{ul(['<strong>Dienstleister</strong>, die in unserem Auftrag tätig sind (Zahlungen, Webhosting, Support), unter Vertraulichkeitsvereinbarungen.',
     '<strong>Partner</strong>, mit denen wir für eine bestimmte Dienstleistung zusammenarbeiten, immer mit Ihrer vorherigen Einwilligung.',
     '<strong>Zuständige Behörden</strong>, wenn das Gesetz oder ein gerichtlicher oder behördlicher Entscheid es verlangt.',
     '<strong>Bei Unternehmenstransaktionen</strong> (Fusion, Übernahme oder Verkauf von Vermögenswerten), stets unter Wahrung Ihrer Rechte.'])}

<h2>Übermittlung ins Ausland</h2>
<p>Müssen Daten ausserhalb der Schweiz oder des Europäischen Wirtschaftsraums übermittelt werden, geschieht dies nur in Länder mit einem angemessenen Schutzniveau (wie Spanien) oder mit geeigneten Garantien, etwa den von der Europäischen Kommission genehmigten Standardvertragsklauseln.</p>
<p>Die Ausnahme ist das Formular dieser Website: Da FormSubmit das Land der Bearbeitung nicht angibt, können wir Ihnen nicht bestätigen, dass diese Voraussetzungen erfüllt sind. Bitte geben Sie darin deshalb keine Dokumente oder besonders schützenswerten Daten an.</p>

<h2>Wie schützen wir Ihre Daten?</h2>
<p>Wir treffen technische und organisatorische Massnahmen: Verschlüsselung gespeicherter Daten, sichere SSL/TLS-Verbindungen, verschlüsselte Sicherungskopien, Zugriff nur für berechtigte Mitarbeitende, regelmässige Schulung des Teams und interne Sicherheitsrichtlinien. Auch mit den besten verfügbaren Massnahmen ist kein System vollkommen unverwundbar.</p>

<h2>Wie lange bewahren wir Ihre Daten auf?</h2>
{ul(['Vertragsunterlagen: während der Vertragsdauer und 6 weitere Jahre.',
     'Steuerunterlagen: 10 Jahre (gesetzliche Pflicht in der Schweiz).',
     'Kommunikation: 3 Jahre ab dem letzten Kontakt.',
     'Marketing: bis Sie Ihre Einwilligung widerrufen.',
     'Nutzungsdaten der Website: höchstens 2 Jahre.'])}

<h2>Welche Rechte haben Sie?</h2>
{ul(['<strong>Auskunft:</strong> erfahren, welche Daten wir haben, wie wir sie verwenden und mit wem wir sie teilen.',
     '<strong>Berichtigung:</strong> unrichtige oder unvollständige Daten korrigieren lassen.',
     '<strong>Löschung:</strong> die Löschung Ihrer Daten verlangen, wenn sie nicht mehr nötig sind, unter Vorbehalt gesetzlicher Pflichten.',
     '<strong>Datenübertragbarkeit:</strong> Ihre Daten in digitaler Form erhalten, um sie zu übertragen.',
     '<strong>Widerspruch:</strong> der Bearbeitung unter bestimmten Umständen widersprechen.',
     '<strong>Widerruf der Einwilligung:</strong> jederzeit.'])}
<p>Um diese Rechte auszuüben, schreiben Sie uns an {MAIL} und legen Sie eine Kopie Ihres Ausweisdokuments bei, rufen Sie uns während der Öffnungszeiten unter {TEL} an oder besuchen Sie uns nach Terminvereinbarung. Wir antworten innerhalb von höchstens 30 Tagen. In komplexen Fällen kann sich die Frist auf 60 Tage verlängern, worüber wir Sie informieren.</p>
<p>Wenn Sie der Ansicht sind, dass wir die Vorschriften nicht einhalten, können Sie sich an den Eidgenössischen Datenschutz- und Öffentlichkeitsbeauftragten (EDÖB) oder an die Behörde Ihres Wohnsitzlandes wenden.</p>

<h2>Änderungen dieser Erklärung</h2>
<p>Wir können diese Erklärung anpassen, wenn sich unsere Vorgehensweise oder die Vorschriften ändern. Die neue Fassung veröffentlichen wir auf dieser Seite mit dem Datum der Aktualisierung.</p>
<p class="legal-date">Letzte Aktualisierung: 22. Dezember 2026</p>
'''

COOKIES = f'''
<p class="legal-lead">Was Cookies sind und welche Daten diese Website in Ihrem Browser speichert.</p>
<h2>Was sind Cookies?</h2>
<p>Cookies sind kleine Textdateien, die eine Website auf Ihrem Gerät speichert. Eine ähnliche Technologie ist der lokale Speicher des Browsers, mit dem sich Daten zwischen Seiten merken lassen.</p>

<h2>Was verwendet diese Website?</h2>
<p>Derzeit verwendet diese Website <strong>keine Analyse-, Werbe- oder Drittanbieter-Cookies</strong>. Sie speichert auch keine Daten im lokalen Speicher Ihres Browsers.</p>
<p>Sollten wir künftig Analyse- oder Marketingtools einsetzen, passen wir diese Richtlinie an und bitten Sie vor der Aktivierung um Ihre Einwilligung.</p>
<p>Wenn Sie externe Links öffnen (zum Beispiel WhatsApp oder die Website der Werkstatt), können diese Dienste nach ihren eigenen Richtlinien eigene Cookies verwenden.</p>

<h2>Wie können Sie Cookies verwalten?</h2>
<p>Sie können Cookies und Websitedaten in Ihrem Browser blockieren oder löschen:</p>
{ul(['<strong>Google Chrome:</strong> Einstellungen → Datenschutz und Sicherheit → Cookies und andere Websitedaten',
     '<strong>Mozilla Firefox:</strong> Einstellungen → Datenschutz &amp; Sicherheit → Cookies und Website-Daten',
     '<strong>Microsoft Edge:</strong> Einstellungen → Datenschutz, Suche und Dienste → Cookies',
     '<strong>Safari:</strong> Einstellungen → Datenschutz → Websitedaten verwalten'])}

<h2>Änderungen dieser Richtlinie</h2>
<p>Wir können diese Richtlinie anpassen, wenn sich die Website oder die Vorschriften ändern. Wichtige Änderungen veröffentlichen wir auf dieser Seite.</p>
<p>Bei Fragen schreiben Sie uns an {MAIL}.</p>
'''

PAGES = {'aviso-legal.html': IMPRESSUM, 'privacidad.html': DATENSCHUTZ, 'cookies.html': COOKIES}
