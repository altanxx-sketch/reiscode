"""Metin ve yorumları koruyarak Reisçe komutları çevirir."""
import io
import tokenize
from .keywords import TURKISH_KEYWORDS

def translate_source(source: str) -> str:
    tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
    lines = source.splitlines(keepends=True)
    offsets = [0]
    for line in lines:
        offsets.append(offsets[-1] + len(line))
    edits = []
    for token in tokens:
        if token.type == tokenize.NAME and token.string in TURKISH_KEYWORDS:
            row, col = token.start
            end_row, end_col = token.end
            edits.append((offsets[row-1]+col, offsets[end_row-1]+end_col,
                          TURKISH_KEYWORDS[token.string]))
    for start, end, replacement in reversed(edits):
        source = source[:start] + replacement + source[end:]
    return source
