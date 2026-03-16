# nlp-ml-toolkit

A reusable, modular NLP + ML toolkit built alongside the Masters program at uOttawa.
Built following Prof. Arya's modular philosophy — every technique is a clean, importable Python module.

## Structure

| Folder | Modules | Source |
|---|---|---|
| `preprocessing/` | text_cleaner.py, regex_utils.py, corpus_builder.py, data_handler.py | Prof. Arya notebooks + NLTK Book Ch1-3 |
| `features/` | feature_engineer.py, pos_tagger.py, collocation_analyzer.py | Prof. Arya notebooks + NLTK Book Ch5 |
| `classifiers/` | nltk_classifier.py, gender_classifier.py, nb_svm_classifier.py | Prof. Arya notebooks + NLTK Book Ch6 |
| `embeddings/` | sbert_embedder.py, bert_classifier.py | Prof. Arya notebooks |
| `topic_models/` | lda_model.py, lda_visualizer.py, bertopic_model.py | Prof. Arya notebooks |
| `clustering/` | kmeans_cluster.py, hierarchical_cluster.py, em_model.py | Prof. Arya notebooks |
| `extraction/` | ner_extractor.py, knowledge_graph.py, collocation_extractor.py, text_summarizer.py | Prof. Arya notebooks + NLTK Book Ch7 |
| `parsing/` | cfg_parser.py, feature_grammar.py | NLTK Book Ch8-9 |
| `scrapers/` | web_scraper.py | Prof. Arya notebooks |
| `evaluation/` | cross_validator.py, roc_auc_evaluator.py, kappa_scorer.py, coherence_scorer.py, shap_explainer.py, correlation_analyzer.py | Prof. Arya notebooks |

## Setup

Run these commands after cloning:

    conda env create -f environment.yml
    conda activate nlp-ml-toolkit
    python -m spacy download en_core_web_sm
    python -c "import nltk; nltk.download('all')"

## Usage

    from preprocessing.text_cleaner import clean_text
    from features.pos_tagger import tag_tokens
    from classifiers.nb_svm_classifier import train, predict

Modules are added progressively as each topic is studied in the lesson plan.

## Author
Ferdous Pathan | uOttawa Masters
Prof. Arya's NLP lectures + NLTK Book (Bird, Klein & Loper) + Hands On ML (Geron)