"""Kırşehir esintili özgün parodi mesajları."""
from random import choice

MESSAGES = {
    "start": ("Nörüyon gardaş, hoş geldin!", "Hele gel, iki satır kod yazak.", "Otur hele, başlıyoz!"),
    "waiting": ("Hele bi dur, hesap ediyoz.", "Azıcık sabret emmi.", "Ellaam az kaldı."),
    "success": ("Heh, oldu işte!", "Ellaam bu iş tamam.", "İyi yaptık zahar."),
    "error": ("Göyündüm, kod patladı!", "Ellaam bi yerde yanlış var.", "Hele şu kodu bi gözden geçir."),
    "exit": ("Hadi sağlıcakla gardaş.", "Gene gel emmi.", "Kendine eyi bak."),
}
PLAIN = {"start": "ReisCode konsolu", "waiting": "İşleniyor.", "success": "İşlem başarılı.", "error": "İşlem başarısız.", "exit": "Görüşürüz."}
REIS = {"start": "Hoş geldin reis!", "waiting": "Bekle reis.", "success": "İş tamam reis!", "error": "Kod burada takıldı reis.", "exit": "Görüşürüz reis!"}
ERROR_MESSAGES = {
    "SyntaxError": "Nörüyon gardaş, bu kod böyle yazılmaz ki!",
    "NameError": "Ellaam bunu tanımlamayı unuttun.",
    "TypeError": "Elmaynan armudu birbirine kattın zahar.",
    "ZeroDivisionError": "Sıfıra bölünür mü emmi, gözünü seveyim!",
    "FileNotFoundError": "Dosya yok ortalıkta, kaybettin zahar.",
    "IndexError": "Olmayan yere elini uzatıyon gardaş!",
    "MemoryError": "Göyündüm! Hafızada yer galmadı.",
    "IndentationError": "Hele şu girintileri bi düzelt!",
    "ValueError": "Nörüyon, düzgün bi değer gir hele!",
    "TimeoutError": "Bekle bekle ömrümüz geçti gardaş.",
    "TabError": "Hele şu sekmeleri bi düzelt!",
}

def message(event, mode="kirsehir"):
    if mode == "plain":
        return PLAIN[event]
    if mode == "reis":
        return REIS[event]
    return choice(MESSAGES[event])

def error_message(kind, mode="kirsehir"):
    if mode == "kirsehir" and kind in ERROR_MESSAGES:
        return ERROR_MESSAGES[kind]
    return message("error", mode)
