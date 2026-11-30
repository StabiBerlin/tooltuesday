import marimo

__generated_with = "0.25.1"
app = marimo.App(
    width="medium",
    layout_file="layouts/ocr-htr.slides.json",
    css_file="custom.css",
)


@app.cell
def _():
    import marimo as mo

    LIVE = True  # set to True while developing, False before exporting
    return (mo,)


@app.cell
def _(mo):
    mo.md("""
    # Stabi Tool Tuesday
    01.12.2026
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    ## OCR/HTR
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    ## Tool Tuesday
    Ein Raum, um DH-Methoden und tools zu lernen... auszuprobieren... zu experimentieren...
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    ...manchmal auch zu scheitern?
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    ## NO CODE
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    weitgehend jedenfalls
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    ### Folien und weitere Materialien
    finden sich hier: https://github.com/stabiberlin/tooltuesday

    Die heutigen Folien: https://stabiberlin.github.io/tooltuesday/ocr-htr.html

    Kontakt: roman.kuhn@sbb.spk-berlin.de
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### Überblick über die Reihe


    - Datenquellen und Schnittstellen
    - Datenstrukturierung mit OpenRefine
    - **Automatische Texterkennung (OCR/HTR)**
    - Topic Modeling
    - Netzwerkvisualierung (Gephi)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    Orientiert an einer (prototypischen) DH-'pipeline'

    Forschungsidee/Forschungsfrage

    ↪ **Daten suchen (und finden); Daten generieren**

    ↪ **Daten aufbereiten**

    ↪ Daten auswerten, transformieren

    ↪ Ergebnisse (und neue Daten) publizieren/visualisieren
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## OCR/HTR/ATR

    **O**ptical **C**haracter **R**ecognition

    **H**andwritten **T**ext **R**ecognition

    **A**utomatic **T**ext **R**ecognition

    ATR = OCR + HTR
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Software

    #### Transkribus

    Webapp: https://app.transkribus.eu/

    Installation: https://readcoop.eu/de/transkribus/download/
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### Alternativen

    - [eScriptorium](https://escripta.hypotheses.org/)
        - [Instanz der UB Mannheim](https://ocr-bw.bib.uni-mannheim.de/escriptorium/)
        - Sprechstunde: https://ocr-bw.bib.uni-mannheim.de/category/news/
        - [Anleitung für lokale Installation](https://ocr-bw.bib.uni-mannheim.de/wp-content/uploads/2022/03/Lokale_Installation_eScriptorium.pdf)
    - [OCR4all](https://www.ocr4all.org/)
    """)
    return


@app.cell
def _(mo):
    mo.image(src="public/htr-compare.png", height=550)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Import

    [Beispiel: Brief von Hippolyte de Chamisso an Adelbert von Chamisso](https://digital.staatsbibliothek-berlin.de/werkansicht?PPN=PPN73975503X&PHYSID=PHYS_0001&view=picture-download)

    [PDF](https://github.com/StabiBerlin/tooltuesday/blob/main/PPN73975503X.pdf)

    [Weitere Beispiele](https://digital.staatsbibliothek-berlin.de/suche?queryString=brief%20chamisso&category%5B0%5D=Adelbert%20von%20Chamisso&results_on_page=20&current_page=1&sort_on=relevance&sort_direction=desc)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    Import aus IIIF-Manifest, PDF, etc.
    """)
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Segmentierung

    Nachkorrektur → Modelltraining"""),
            mo.image(src="public/eSc_segmentation.png", height=550),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Texterkennung

    Modelle: [Zenodo](https://zenodo.org/communities/ocr_models/records?q=&l=list&p=1&s=10&sort=newest)

    Datensets: [HTR-United](https://htr-united.github.io/catalog.html)
    """)
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Texterkennung"""),
            mo.image(src="public/eSc_recog.png", height=600),
        ]
    )
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Ergebnisse beurteilen"""),
            mo.image(src="public/eSc_compare.png", height=500),
        ]
    )
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.image(src="public/dingle.png", height=800),
            mo.md(r"""
    [Dinglehopper](https://github.com/qurator-spk/dinglehopper)"""),
        ]
    )
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    ## Modelltraining"""),
            mo.image(src="public/eSc_train.png", height=600),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Einschätzung von Fehlerraten und Projekte
    """)
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    Transkription aller Briefe von Fanny Mendelssohn an Wilhelm Hensel aus der Verlobungszeit [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.15223355.svg)](https://doi.org/10.5281/zenodo.15223355)"""),
            mo.image(src="public/htr_fanny_seg.png", height=700),
        ]
    )
    return


@app.cell
def _(mo):
    mo.image(src="public/htr_fanny_cer.png", height=600)
    return


@app.cell
def _(mo):
    mo.image(src="public/htr_fanny_opt.png", height=800)
    return


@app.cell
def _(mo):
    mo.image(src="public/htr_fanny_compare.png", height=800)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Export und Exportformate

    TXT, XML (Page, Alto)
    """)
    return


@app.cell
def _(mo):
    mo.image(src="public/alto.png", height=800)
    return


@app.cell
def _(mo):
    mo.image(src="public/htr_fanny_iiif.png", height=600)
    return


@app.cell
def _(mo):
    mo.vstack([mo.md(r"""
    #### Und jetzt? End-to-end Texterkennung mit VLMs?
    """), 
               mo.image("public/atr-vlm.png", height=800)])
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### Transkriptionsergebnis (Claude Sonnet 5.5)
    Ecartons la Politique mon ami, puisque tu le
    veux; et seulement un petit mot pour me
    justifier; car tu m’accuses, en me réfutant
    sur ce que je n’ai pas dit. et Voilà ce
    que j’ai dit, ou voulu dire, et ce que je ne
    crains pas d’avouer [underlined: mieux] vaut l’autorité
    unique, la plus forte, dure même. un
    Tibère un Cromwel un Bonaparte, que
    l’autorité populaire, que l’autorité républi-
    caine. J’en ai vu et Senti les effets, et tu
    me permettras de les redouter plus que quoi que
    ce soit. Les Tyrans Populaires ou populaires [?]
    sont les pires de tous, et j’en parle [underlined: Bien]
    ou relacher le frein de l’autorité, et vous
    aurez d’abord du libéralisme modéré, puis
    de la démocratie, puis de la Demagogie puis
    l’anarchie, puis le despotisme; et cette dégra-
    dation n’est pas belle. c’est encore [underlined: Vrai]
    ceci. et notre nation, malgré l’expérience
    courrait encore la même carrière.
    Voilà ce qui me fait penser comme je l’ai
    dit, et qui me fait rejouir, quand je vois
    le libéralisme, la moins extravagante
    des catégories où l’on veut d’abord nous
    faire entrer pour manier [?] ensuite plus
    loin, abattue et terrassée. nos élections, quoi
    qu’en disent les journaux libéraux libres,
    sous cette modification que le ministère a
    usé de son influence comme les antagonistes
    ont usé du leur montrant six ans [?]
    que l’immense majorité des français [?]

    [Header, top of page: ce 29 [?] fevrier 1826]
    [Top right: 5]
    [Top left: Chamisso — purple stamp]
    [Red stamp: Preußische Staatsbibliothek Berlin]
    [Bottom left corner: 32 — in pencil]

    Uncertain passages:

    Header date “ce 29 fevrier 1826”: the day numeral looks like “ag”, which I read as 29. The year 1826 was not a leap year, so the reading, or the writer’s date, may be off.
    Line 1 “Ecartons”: the initial capital is unclear.
    Line 12 “Tyrans Populaires ou populaires”: the second “populaires” is badly formed. It may be a different word, for example “populacières”.
    Line 13 “j’en parle Bien”: the underlined word is hard to read, and “Bien” could be something else. The line also seems to be missing a connecting phrase before line 14. “ou relacher” begins as a new thought, so the syntax is unclear.
    Line 14 “relacher”: the accent and the ending are unclear.
    Line 16 “Demagogie”: the capital D and the ending are unclear.
    Lines 18–19 “c’est encore Vrai / ceci”: the underlined “Vrai” is uncertain, and the line break splits the sentence oddly.
    Line 25 “manier”: I read it as “manier” but it could be “mariner” or another verb, because the letters are cramped.
    Line 26 “terrassée”: the ending is unclear.
    Lines 30–31: the bottom lines are cramped and run into the edge of the page. “montrant six ans” is doubtful. “que l’immense majorité des français” is cut off at the bottom, and the last word is partly lost against the edge.
    Ink blots near lines 6–7 (right edge) hide part of the text but do not seem to change the reading.
    Overall: the hand is fast and cursive, so many word endings are reduced to flourishes. Accents and punctuation (commas versus semicolons) are often ambiguous.
    """)
    return


@app.cell
def _(mo):
    mo.vstack([mo.md(r"""#### Besondere Herausforderungen
    Beispiel: Tabellen"""),
               mo.image(src="public/table.png", height=500),
              mo.hstack([mo.md("Ein [Notebook](https://github.com/StabiBerlin/TabellarischeQuellen/tree/main/tasks/datalab) zur Tabellenextraktion über die API von [datalab](https://www.datalab.to/)"), mo.md("[![Open in molab](https://molab.marimo.io/molab-shield.svg)](https://molab.marimo.io/notebooks/nb_56f2stoWk2eEh6oB97hYt3)"), ])])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #### Danke für die Aufmerksamkeit
    15.12.2026 Topic Modeling
    """)
    return


if __name__ == "__main__":
    app.run()
