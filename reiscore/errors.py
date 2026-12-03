import sys
import traceback

ERROR_CODES = {
    "SyntaxError": "REIS_001_SOZDIZIM",
    "NameError": "REIS_002_ISIM",
    "TypeError": "REIS_003_TUR",
}

def report_error(exc, debug=False):
    code = ERROR_CODES.get(type(exc).__name__, "REIS_999_BILINMEYEN")
    print(f"[{code}] Reis, kod burada takıldı: {exc}", file=sys.stderr)
    if debug:
        traceback.print_exception(type(exc), exc, exc.__traceback__)
