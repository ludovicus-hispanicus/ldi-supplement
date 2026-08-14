# Logogram Density Index: corpus and analysis code

This bundle contains everything needed to recompute the figures reported in the
accompanying paper. It contains no interactive or visual code; the index and the
sensitivity tests are the whole of it.

    contents
      compute_ratios.py     the index: tokenizer, the three measures, the
                            counting conventions the paper varies
      reproduce_tables.py   regenerates every table in the paper from data/
      scripts/              the analysis helpers used to prepare the article
      data/                 the corpus: 196 texts, 6,990 omens, with the
                            per-text metadata (period, genre, edition,
                            segmentation rule) in each file's front matter

    running it

      pip install -r requirements.txt
      python reproduce_tables.py

    Python 3.10+, pandas and PyYAML. Takes about five minutes.

Each table is printed with the label it carries in the paper, so any number in
the article can be traced to the corpus it came from.

Omitted deliberately: the interactive viewer and desktop packaging, which are not
needed to check the numbers, and comparative material not used in this study. The
ingestion and OCR helpers that built the corpus from the published editions are
also omitted; the corpus files themselves record their edition in the `edition:`
field of their front matter.
