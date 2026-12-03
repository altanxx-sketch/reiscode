BASE_KEYWORDS = {
    "değilse_eğer": "elif",
    "eğer": "if",
    "değilse": "else",
    "iken": "while",
    "için": "for",
    "aralık": "range",
    "tanım": "def",
    "sınıf": "class",
    "dön": "return",
    "veya": "or",
    "ve": "and",
    "değil": "not",
    "doğru": "True",
    "yanlış": "False",
    "yaz": "print",
}

# Yeni: Reisçe geyik sözlüğü + kısaltmalar
REIS_FUN_KEYWORDS = {
    # Temel kontrol yapıları
    "yani": "if",
    "yn": "if",

    "he_olmadıysa": "elif",
    "ho": "elif",

    "olmadı": "else",
    "om": "else",

    "döne_döne": "for",
    "dd": "for",

    "dön_dur": "while",
    "dr": "while",

    "kes_kardeşim": "break",
    "ks": "break",

    "devam_reis": "continue",
    "drs": "continue",

    "boşver_gitsin": "pass",
    "bv": "pass",

    "geri_ver": "return",
    "gv": "return",

    "tarif_et": "def",
    "tf": "def",

    "ekip": "class",
    "ek": "class",

    "içinde_mi": "in",
    "im": "in",

    "değil_abi": "not",
    "da": "not",

    "hem_de": "and",
    "hd": "and",

    "ya_da": "or",
    "yd": "or",

    # Veri tipleri
    "tam_sayıcık": "int",
    "ts": "int",

    "kaypak_sayı": "float",
    "ksy": "float",

    "yazı_metin": "str",
    "ym": "str",

    "doğru_mu_ulan": "bool",
    "dmu": "bool",

    "torba": "list",
    "trb": "list",

    "torba_kilitli": "tuple",
    "trk": "tuple",

    "torba_tekil": "set",
    "ttk": "set",

    "sözlükçük": "dict",
    "szk": "dict",

    "hiçbişey": "None",
    "hç": "None",

    # Liste / sözlük işleri
    "torbaya_at": "append",
    "ta": "append",

    "araya_sokuştur": "insert",
    "asok": "insert",

    "uzat_gitsin": "extend",
    "ug": "extend",

    "kopar": "pop",
    "kp": "pop",

    "sök": "remove",
    "sk": "remove",

    "nerede_ulan": "index",
    "nrd": "index",

    "say_say": "count",
    "ss": "count",

    "anahtarlar": "keys",
    "ak": "keys",

    "değerler": "values",
    "drl": "values",

    "çiftler": "items",
    "cft": "items",

    "kap": "get",
    "kapk": "get",

    # Fonksiyonel
    "gizli_fonksiyon": "lambda",
    "gf": "lambda",

    "hepsine_uygula": "map",
    "hu": "map",

    "elemeleri_yap": "filter",
    "ely": "filter",

    "topla_şunları": "zip",
    "tsn": "zip",

    "çağrılabilir_mi": "callable",
    "crm": "callable",

    "kim_konuştu": "input",
    "kk": "input",

    "yardım_et_reis": "help",
    "yrm": "help",

    # Dosya işleri
    "aç_bakim": "open",
    "ab": "open",

    "oku_şunu": "read",
    "os": "read",

    "çak_yazıyı": "write",
    "cy": "write",

    "kapa_defteri": "close",
    "kdf": "close",

    "yol_baba": "Path",
    "yb": "Path",

    "json_yut": "json.load",
    "jy": "json.load",

    "json_kus": "json.dump",
    "jk": "json.dump",

    # Hata yönetimi
    "dene_bakim": "try",
    "db": "try",

    "yakala_yapıştır": "except",
    "yy": "except",

    "en_sonda_ne_olsa_da": "finally",
    "esd": "finally",

    "fırlat_gitsin": "raise",
    "fg": "raise",

    "emin_ol_bak": "assert",
    "eob": "assert",

    "büyük_patlangaç": "Exception",
    "bp": "Exception",

    # Yerleşik fonksiyonlar ve çeşitli
    "sayı_sallaması": "range",
    "sss": "range",

    "hem_say_hem_geç": "enumerate",
    "hsg": "enumerate",

    "sırala_reis": "sorted",
    "sr": "sorted",

    "topla_gari": "sum",
    "tg": "sum",

    "en_ufak": "min",
    "enf": "min",

    "en_koca": "max",
    "enk": "max",

    "bir_tane_var_mı": "any",
    "btv": "any",

    "hepsi_var_mı": "all",
    "hv": "all",

    "söyle_yav": "print",
    "sy": "print",

    "uyu_biraz": "time.sleep",
    "ub": "time.sleep",

    "sallama_sayi": "random.randint",
    "ss2": "random.randint",

    "dolabı_karıştır": "os.listdir",
    "dk": "os.listdir",

    "şu_an": "datetime.now",
    "şn": "datetime.now",
}

# Hepsini birleştir: önce geyik sözlük, sonra sade Türkçe
TURKISH_KEYWORDS = {}
TURKISH_KEYWORDS.update(REIS_FUN_KEYWORDS)
TURKISH_KEYWORDS.update(BASE_KEYWORDS)


