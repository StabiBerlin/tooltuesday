import marimo

__generated_with = "0.25.1"
app = marimo.App(
    width="medium",
    layout_file="layouts/TopicModeling.slides.json",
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
    15.12.2026
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    ## Topic Modeling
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

    Die heutigen Folien: https://stabiberlin.github.io/tooltuesday/TopicModeling.html

    Kontakt: roman.kuhn@sbb.spk-berlin.de
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### Überblick über die Reihe


    - Datenquellen und Schnittstellen
    - Datenstrukturierung mit OpenRefine
    - Automatische Texterkennung (OCR/HTR)
    - **Topic Modeling**
    - Netzwerkvisualierung (Gephi)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    Orientiert an einer (prototypischen) DH-'pipeline'

    Forschungsidee/Forschungsfrage

    ↪ Daten suchen (und finden); Daten generieren

    ↪ Daten aufbereiten

    ↪ **Daten auswerten, transformieren**

    ↪ Ergebnisse (und neue Daten) publizieren/**visualisieren**
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Topic Modeling

    Was ist Topic Modeling?

    Was ist ein 'Topic'?
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Verfahren

    - Unüberwachtes machine learning
    - LDA (Latent Dirichlet Allocation)

    > "powerful, widely applicable, easy to use, and difficult to understand — a dangerous combination" (Weingart 2011)
    """)
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.image(src="public/Blei-Topics.png", height=700),
            mo.md(r"""
    aus Blei, *Probabilistic Topic Models* (2012)"""),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Preprocessing

    - Tokenisierung
    - Stopwords
    - Lemmatisierung?
    - NER?
    - POS-tagging?
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## DARIAH TopicsExplorer

    [Download](https://github.com/DARIAH-DE/TopicsExplorer/releases/tag/v2.0)

    Keine Installation nötig (Windows/Linux; für Mac siehe [hier](https://dariah-de.github.io/TopicsExplorer/#getting%20started))
    """)
    return


@app.cell
def _(mo):
    mo.image(src="public/fielding.png", height=450)
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    #### Export"""),
            mo.image(src="public/te-export.png", height=350),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Mallet

    [Homepage & Download](https://mimno.github.io/Mallet/)

    [Tutorial und Hinweise zur Installation](https://programminghistorian.org/en/lessons/topic-modeling-and-mallet)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Topic Modeling: Voltaires Briefe 1770–1771

    1470 Briefe
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### Input-Daten & Preprocessing

    ```
    bin\mallet import-dir --input Voltaire --output voltaire.mallet --keep-sequence --stoplist-file stopwords-fr.txt --token-regex "[\p{L}\p{M}]+"
    ```
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    #### Modell trainieren

    ```
    bin\mallet train-topics --input voltaire.mallet --num-topics 20 --optimize-interval 10 --num-iterations 2000 --output-topic-keys voltaire_topics.txt --output-doc-topics voltaire_composition.txt
    ```
    """)
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    #### Topics"""),
            mo.image(src="public/topics.png", height=400),
        ]
    )
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    #### Verteilung auf Dokumente"""),
            mo.image(src="public/distribution.png", height=350),
        ]
    )
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    #### Eine (etwas unsinnige) Visualisierung"""),
            mo.image(src="public/voltaire-line.png", height=450),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Und nun: Transformer-basiert?

    [BERTopic](https://maartengr.github.io/BERTopic/index.html)

    [Notebook](https://github.com/StabiBerlin/tooltuesday/blob/main/Notebooks/BERTopic.ipynb)
    > "Auch 20 Jahre nach der Einführung der Methode in den Geisteswissenschaften ist es weiterhin notwendig, methodologisch über Topic Modeling nachzudenken und den Ansatz reflektiert einzusetzen. [...] Auch im Zeitalter von LLMs ist es hilfreich, wenn reproduzierbare Resultate aus statistischen Methoden gewonnen werden, die jederzeit Imitation oder Reproduktion erlauben." (Möbus et al. 2026, §183)
    """)
    return


@app.cell
def _(mo):
    mo.vstack(
        [
            mo.md(r"""
    [20 Newsgroups](https://scikit-learn.org/0.19/datasets/twenty_newsgroups.html#)-Datenset mit BERTopic"""),
            mo.image(src="public/bertopic.png", height=450),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Further reading

    Blei, David M.: Probabilistic Topic Models (2012) [pdf](https://dl.acm.org/doi/pdf/10.1145/2133806.2133826)

    Shawn Graham, Scott Weingart, Ian Milligan: Getting Started with Topic Modeling and MALLET (2012) [html](https://programminghistorian.org/en/lessons/topic-modeling-and-mallet)

    Lisa M. Rhody: Topic Modeling and Figurative Language (2021) [html](https://journalofdigitalhumanities.org/2-1/topic-modeling-and-figurative-language-by-lisa-m-rhody/)

    Möbus Dennis, Bayerschmidt Philipp, Hodel Tobias, Serif Ina: Topic Modeling für die Geschichtswissenschaft. *Zeitschrift für digitale Geisteswissenschaften / Working Papers* (2026), https://doi.org/10.17175/WP_2026B.


    Shadrova, Anna: Topic models do not model topics: epistemological remarks and steps towards best practices (2021) [html](https://jdmdh.episciences.org/8608)

    Ted Underwood: Topic modeling made just simple enough (2012) [html](https://tedunderwood.com/2012/04/07/topic-modeling-made-just-simple-enough/)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #### Danke für die Aufmerksamkeit
    12.01.2027 Netzwerkvisualisierung mit [Gephi](https://gephi.org/)
    """)
    return


if __name__ == "__main__":
    app.run()
