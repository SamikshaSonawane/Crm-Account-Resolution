from intake_reader import normalize_name


def canonical(value):
    """Normalize, then remove spaces."""
    return normalize_name(value).replace(" ", "")


def context_state(submitted, candidate):
    """Return 'agree', 'blank' or 'conflict'.

    Blank on either side is neutral. A conflict needs a value on both sides.
    """
    s = canonical(submitted)
    c = canonical(candidate)
    if s == "" or c == "":
        return "blank"
    return "agree" if s == c else "conflict"