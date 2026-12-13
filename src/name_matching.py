from difflib import SequenceMatcher

from intake_reader import normalize_name

LEGAL_SUFFIXES = {"inc", "corp", "corporation", "llc", "ltd"}
FUZZY_RATIO_CUTOFF = 0.85  # version 1 starting value, to be tuned on test data


def strip_legal_suffixes(name):
    """Normalize, then drop legal suffixes from the END only.
    Always keeps at least one word."""
    words = normalize_name(name).split()
    while len(words) > 1 and words[-1] in LEGAL_SUFFIXES:
        words.pop()
    return " ".join(words)

def similarity_score(submitted, candidate):
    """Character ratio (0 to 1) on normalized, suffix-stripped names."""
    s = strip_legal_suffixes(submitted)
    c = strip_legal_suffixes(candidate)
    if s == "" or c == "":
        return 0.0
    return SequenceMatcher(None, s, c).ratio()


def name_hit_layer(submitted, candidate):
    """Return 'exact', 'suffix', 'fuzzy', or None."""
    norm_s = normalize_name(submitted)
    norm_c = normalize_name(candidate)
    if norm_s == "" or norm_c == "":
        return None
    if norm_s == norm_c:
        return "exact"

    stripped_s = strip_legal_suffixes(submitted)
    stripped_c = strip_legal_suffixes(candidate)
    if stripped_s == stripped_c:
        return "suffix"

    # fuzzy: containment OR character ratio
    if set(stripped_s.split()) <= set(stripped_c.split()):
        return "fuzzy"
    if SequenceMatcher(None, stripped_s, stripped_c).ratio() >= FUZZY_RATIO_CUTOFF: ##    if similarity_score(submitted, candidate) >= FUZZY_RATIO_CUTOFF:
        return "fuzzy"
    return None