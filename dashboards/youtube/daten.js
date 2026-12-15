/* ============================================================
   BKM MANNESMANN AG – YOUTUBE-DASHBOARD, DATEN
   ============================================================
   Die einzige Datei, die regelmäßig befüllt wird. Das Dashboard
   (index.html) liest sie und rechnet alles Weitere selbst.

   Neue Erfassung: im Dashboard auf „Daten erfassen“, Werte aus
   YouTube Studio eintragen, „daten.js herunterladen“ und diese
   Datei damit ersetzen. Oder hier von Hand einen weiteren Eintrag
   an das Ende von „erfassungen“ setzen (ältester zuerst).

   Regeln:
   - Werte so übernehmen, wie YouTube Studio sie zeigt.
   - Was Studio nicht zeigt: null. Nie schätzen und eintragen.
   - Anteile in Prozent als Zahl (90.6, nicht "90,6 %").
   - Jede Gruppe nennt ihren Zeitraum (tage), weil Studio auf
     derselben Seite 28 und 90 Tage mischt.
   - genauigkeit: "export" für Werte aus dem CSV-Export,
     "naeherung" für Werte, die aus einem Diagramm abgelesen sind.
   ============================================================ */

window.BKM_YOUTUBE = {
  kanal: "BKM Mannesmann AG",
  erfassungen: [
    {
      id: "2026-12-14",
      stand: "2026-12-14",
      erfasst_am: "2026-12-15",
      quelle: "YouTube Studio, Kanalanalyse (Übersicht, Inhalte, Zielgruppe), Screenshots",

      kennzahlen: {
        aufrufe:             { wert: 328052, tage: 90 },
        aufrufe_videos:      { wert: 328052, tage: 90 },
        aufrufe_shorts:      { wert: 0,      tage: 90 },
        aufrufe_28:          { wert: 86084,  tage: 28, quelle: "KI-Zusammenfassung in YouTube Studio" },
        aufrufe_48h:         { wert: 4172,   stunden: 48 },
        wiedergabezeit_h:    { wert: 1436,   tage: 90, trend: "runter" },
        abonnenten_gesamt:   { wert: 3392 },
        abonnenten_netto:    { wert: 7,      tage: 90 },
        abonnenten_netto_28: { wert: 8,      tage: 28 },
        zuschauer_monat:     { wert: 17290 },
        neue_zuschauer:      { wert: 11782,  tage: 28 },
        regelm_zuschauer:    { wert: 117,    tage: 28 },
        typische_aufrufe:    { von: 150, bis: 400, tage: 28, hinweis: "erste 28 Tage nach Veröffentlichung" }
      },

      ki_zusammenfassung: {
        titel: "Der Kanal erreichte 86.084 Aufrufe, angeführt von bestehenden Werbespots und Anleitungen zur Horizontalsperre.",
        text: "Während die Gesamtaufrufe durch geringere Werbeaufrufe unter den typischen Werten liegen, steigt das organische Interesse über Startseite und Empfehlungen um 25 %. Die Zuschauerbindung bei Anleitungen zeigt, dass gezielte Praxisvideos langfristig Interesse wecken – hier liegt Potenzial für neue, lösungsorientierte Inhalte.",
        quelle: "Von KI generiert (YouTube Studio)"
      },

      /* Titel sind im Studio abgeschnitten (…) und bleiben es, bis
         jemand den vollen Titel aus der Videoliste einträgt. */
      videos: [
        { titel: "ABDICHTUNGS PROFIS FROM OUTTA SPACE |…",          aufrufe_28: 41876, neue_zuschauer_28: 32695, aufrufe_48h: 2303 },
        { titel: "Kämpfst du auch gegen Feuchtigkeit? WIR HELFEN…", aufrufe_28: 21409, neue_zuschauer_28: 15722, aufrufe_48h: 404 },
        { titel: "Trockene Wände einfach selber machen | Beste…",   aufrufe_28: 14847, neue_zuschauer_28: 10522, aufrufe_48h: 840 },
        { titel: "Schadensfall durch aufsteigende Feuchtigkeit |…",  aufrufe_28: null,  neue_zuschauer_28: 1801,  aufrufe_48h: null },
        { titel: "Keller von innen trocken legen 5x NOVUSAN = 1m…", aufrufe_28: null,  neue_zuschauer_28: 1414,  aufrufe_48h: null }
      ],

      verteilungen: {
        traffic: { titel: "So finden Zuschauer deine Inhalte", basis: "Aufrufe", tage: 28, werte: [
          { name: "YouTube-Werbung", anteil: 90.6 },
          { name: "YouTube-Suche", anteil: 4.4 },
          { name: "Extern", anteil: 2.7 },
          { name: "Funktionen zur Auswahl von Inhalten", anteil: 1.6 },
          { name: "Sonstiges", anteil: 0.7 }
        ]},
        wiedergabeverhalten: { titel: "Zuschauer nach Wiedergabeverhalten", basis: "Zuschauer/Monat", tage: 90, werte: [
          { name: "Neue Zuschauer", anteil: 74.9 },
          { name: "Gelegentliche Zuschauer", anteil: 24.4 },
          { name: "Regelmäßige Zuschauer", anteil: 0.7 }
        ]},
        geraete: { titel: "Gerätetyp", basis: "Wiedergabezeit (Stunden)", tage: 28, werte: [
          { name: "Mobiltelefon", anteil: 67.5 },
          { name: "TV", anteil: 15.5, hinweis: "Co-Viewing-Rate 1,22" },
          { name: "Computer", anteil: 9.0 },
          { name: "Tablet", anteil: 7.5 }
        ]},
        abo_wiedergabe: { titel: "Wiedergabezeit von Abonnenten", basis: "Wiedergabezeit (Stunden)", tage: 28, werte: [
          { name: "Abonniert", anteil: 0.4 },
          { name: "Nutzer ohne Abo", anteil: 99.6 }
        ]},
        regionen: { titel: "Top-Regionen", basis: "Aufrufe", tage: 28, werte: [
          { name: "Deutschland", anteil: 97.0 },
          { name: "Österreich", anteil: 0.1 }
        ]},
        /* 65+ war im Screenshot nicht sichtbar. Die übrigen Gruppen
           ergeben 94,7 %; der Rest ist nicht belegt. */
        alter: { titel: "Alter", basis: "Aufrufe", tage: 28, geordnet: true, werte: [
          { name: "13–17", anteil: 15.2 },
          { name: "18–24", anteil: 4.9 },
          { name: "25–34", anteil: 28.8 },
          { name: "35–44", anteil: 25.0 },
          { name: "45–54", anteil: 11.6 },
          { name: "55–64", anteil: 9.2 },
          { name: "65+",   anteil: null }
        ]},
        geschlecht: { titel: "Geschlecht", basis: "Aufrufe", tage: 28, werte: [
          { name: "Männlich", anteil: 64.6 },
          { name: "Weiblich", anteil: 35.4 },
          { name: "Nutzerspezifisch", anteil: 0.0 }
        ]},
        untertitel: { titel: "Top-Sprachen bei Untertiteln", basis: "Aufrufe", tage: 28, werte: [
          { name: "Keine Untertitel", anteil: 84.8 },
          { name: "Deutsch", anteil: 12.7 },
          { name: "Englisch", anteil: 0.0 },
          { name: "Englisch (automatisch übersetzt)", anteil: 0.0 },
          { name: "Französisch", anteil: 0.0 }
        ]}
      },

      reihen: {
        aufrufe_taeglich: {
          start: "2026-09-16",
          genauigkeit: "naeherung",
          hinweis: "Aus dem Studio-Diagramm abgelesen und auf 328.052 (90 Tage) und 86.084 (28 Tage) normiert. Der CSV-Export ersetzt diese Werte.",
          werte: [
          4675, 3596, 5035, 5610, 6474, 4316, 3596, 2733, 3453, 3453,
          3884, 3237, 1798, 1439, 1439, 2014, 2014, 4316, 4028, 3309,
          3021, 3740, 2446, 2446, 5035, 3237, 1223, 2158, 1870, 2661,
          2158, 2733, 2877, 2158, 2014, 2733, 2446, 3237, 4675, 5323,
          3525, 3812, 2877, 3165, 3237, 4963, 5610, 3596, 5251, 4532,
          9710, 26110, 4675, 4028, 2158, 3596, 2374, 3237, 3525, 3093,
          5035, 5249, 4391, 2997, 4043, 4740, 5088, 5437, 4531, 3625,
          3625, 2997, 4182, 4531, 3764, 2231, 2091, 2091, 1603, 1952,
          2788, 3137, 2231, 1952, 1603, 2231, 1952, 2091, 2231, 1949]
        },
        zuschauer_monat: {
          start: "2026-09-16",
          genauigkeit: "naeherung",
          hinweis: "Aus dem Studio-Diagramm abgelesen. Endwert 17.290 laut Studio.",
          werte: [
          38590, 38230, 37880, 37540, 37190, 36840, 36470, 35460, 34450, 33580,
          32700, 31830, 31060, 30310, 29560, 28910, 28460, 28010, 27560, 27110,
          26380, 25520, 24650, 23790, 22930, 22070, 21210, 20350, 20000, 19670,
          19330, 18800, 18240, 17690, 17130, 16910, 16770, 16640, 16740, 16940,
          17180, 17450, 17720, 17900, 18000, 18100, 18200, 18700, 19710, 21160,
          23300, 29010, 32920, 33190, 33450, 33650, 33850, 34060, 34270, 34570,
          34880, 35180, 35480, 35580, 35680, 35780, 35880, 35980, 36080, 36130,
          36170, 36210, 36250, 36290, 36130, 35890, 35460, 34050, 32380, 28050,
          20310, 19970, 19620, 19280, 18950, 18640, 18340, 18030, 17730, 17290]
        }
      },

      /* Studio zeigt die Aktivität nur als Farbstufen, ohne Zahlen.
         0 = sehr wenig, 4 = am meisten. Tage ab Sonntag, je 24 Stunden. */
      aktivitaet: {
        zeitzone: "GMT+01:00",
        tage: 28,
        genauigkeit: "naeherung",
        stufen: [
          [0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 4, 3, 3, 3, 4, 4, 4, 3, 2, 1],
          [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 2, 3, 3, 4, 4, 4, 3, 2, 1],
          [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 2, 2, 3, 3, 3, 3, 4, 4, 3, 2, 1],
          [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 2, 3, 3, 3, 4, 4, 4, 3, 2, 1],
          [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 3, 2, 1],
          [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 3, 3, 4, 4, 4, 3, 3, 2, 1],
          [0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 2, 1]
        ]
      },

      upload_empfehlung: {
        quelle: "TubeBuddy (Browser-Erweiterung), nicht YouTube Studio",
        woechentlich: { tag: 5, uhrzeit: "17:00" },
        taeglich: ["14:00", "17:00", "16:00", "17:00", "17:00", "17:00", "16:00"]
      },

      /* Karten, für die YouTube Studio „Nicht genügend Daten“ meldet. */
      ohne_daten: [
        "Leistung des letzten Videos",
        "Zuschauer bei verschiedenen Formaten",
        "Videos, durch die deine Zuschauerzahlen steigen",
        "Abonnenten mit Benachrichtigungen"
      ]
    }
  ]
};
