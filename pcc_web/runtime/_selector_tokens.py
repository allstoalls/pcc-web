"""Pure string operations for simple class selectors on live DOM attributes."""


def class_token(text: str, wanted: str) -> bool:
    """Match whole CSS words. Vertical tab and NBSP are part of the word."""
    if not wanted or wanted not in text:
        return False
    # Most class attributes are already space-separated. No generic Unicode
    # whitespace rules apply, including for a non-ASCII identifier.
    if '\t' in text or '\n' in text or '\f' in text or '\r' in text:
        text = text.replace('\t', ' ').replace('\n', ' ').replace('\f', ' ').replace('\r', ' ')
    return wanted in text.split(' ')
