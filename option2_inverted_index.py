"""
Option 2: Simple Inverted Index Implementation (Bag-of-Words Model)
Author: Davud Kuliyev
Description:
This script builds an inverted index from a collection of documents.
Each word (term) maps to the list of documents where it appears,
along with the term frequency per document.
"""

import re
from collections import defaultdict, Counter

def tokenize(text):
    """Split text into lowercase words (letters only)."""
    return re.findall(r"[a-zA-Z]+", text.lower())

class InvertedIndex:
    def __init__(self):
        # Dictionary: term -> {doc_id: frequency}
        self.index = defaultdict(dict)
        self.doc_len = {}
        self.N = 0

    def add_document(self, doc_id, text):
        """Add a document to the inverted index."""
        terms = tokenize(text)
        term_freq = Counter(terms)

        for term, freq in term_freq.items():
            self.index[term][doc_id] = freq

        self.doc_len[doc_id] = sum(term_freq.values())
        self.N = len(self.doc_len)

    def search(self, term):
        """Return all documents containing the given term."""
        term = term.lower()
        return self.index.get(term, {})

# ======== DEMO ========
if __name__ == "__main__":
    docs = {
        1: "Information retrieval retrieves relevant documents.",
        2: "An inverted index stores words from documents.",
        3: "Indexing allows fast searching of information."
    }

    index = InvertedIndex()
    for doc_id, text in docs.items():
        index.add_document(doc_id, text)

    print("=== Inverted Index ===")
    for term, postings in index.index.items():
        print(f"{term}: {postings}")

    query = "information"
    print(f"\nSearch results for '{query}':", index.search(query))
