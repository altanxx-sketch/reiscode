import sys
import traceback
from .messages import error_message

ERROR_CODES = {
    "SyntaxError": "REIS_001_SOZDIZIM",
    "NameError": "REIS_002_ISIM",
    "TypeError": "REIS_003_TUR",
    "ZeroDivisionError": "REIS_004_SIFIR",
    "FileNotFoundError": "REIS_005_DOSYA",
    "IndexError": "REIS_006_INDEKS",
    "MemoryError": "REIS_007_HAFIZA",
    "IndentationError": "REIS_008_GIRINTI",
    "ValueError": "REIS_009_DEGER",
    "TimeoutError": "REIS_010_ZAMAN",
    "TabError": "REIS_008_GIRINTI",
}

def report_error(exc, debug=False, mode="kirsehir"):
    kind = type(exc).__name__
    code = ERROR_CODES.get(kind, "REIS_999_BILINMEYEN")
    print(f"[{code}] {error_message(kind, mode)}", file=sys.stderr)
    print(f"{kind}: {exc}", file=sys.stderr)
    if debug:
        traceback.print_exception(type(exc), exc, exc.__traceback__)
