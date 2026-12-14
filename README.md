# Logogram Density Index: corpus and analysis code

This bundle contains everything needed to recompute the figures reported in the
accompanying paper. It contains no interactive or visual code; the index and the
sensitivity tests are the whole of it.

    contents
      compute_ratios.py     the index: tokenizer, the three measures, the
                            counting conventions the paper varies
      reproduce_tables.py   regenerates every table in the paper from data/
      reproduce_text.py     the numbers the paper gives in its running text
                            but in no table
      scripts/              the analysis helpers used to prepare the article
      data/                 the corpus: 194 texts, 7,212 omens, with the
                            per-text metadata (period, discipline, edition,
                            segmentation rule) in each file's front matter
                            (281 files; the 87 marked `exclude: true`
                            are kept for reference and not scored)

    running it

      pip install -r requirements.txt
      python reproduce_tables.py
      python reproduce_text.py

    Python 3.11+, pandas and PyYAML. Each takes about five minutes.

Each table is printed with the label it carries in the paper, so any number in
the article can be traced to the corpus it came from.

Omitted deliberately: the interactive viewer and desktop packaging, which are not
needed to check the numbers, and comparative material not used in this study. The
ingestion and OCR helpers that built the corpus from the published editions are
also omitted; the corpus files themselves record their edition in the `edition:`
field of their front matter.
