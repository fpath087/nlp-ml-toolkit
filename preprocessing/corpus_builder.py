# corpus_builder.py
# Author: Ferdous Pathan | github.com/fpath087/nlp-ml-toolkit
# Source: NLTK Book, (Bird, Klein & Looper, 2009)

from __future__ import division
import nltk
from nltk.corpus import PlaintextCorpusReader

# --- Ch 2 Section 3.2 --- #
def lexical_diversity(my_text_data):
    """"
    Returns ratio of unique words to toal words.
    Accepts as NLTK word list or plain Python list.
    """
    
    word_count = len(my_text_data)
    vocab_size = len(set(my_text_data))
    diversity_score = vocab_size/word_count
    return diversity_score

# --- Ch2 Section 3.2 --- #
def plural(word):
    """ Returns the Plural form of a given English noun. """

    if word.endswith('y'): 
        return word[:-1] + 'ies'
    elif word[-1] in 'sx' or word [-2:] in ['sh', 'ch']:
        return word + 'es'
    elif word.endswith('an'):
        return word[:-2] + 'en'
    else:
        return word + 's'
    