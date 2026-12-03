# ReisCode 🔥

Türkçe düşün, Reisçe yaz, Python çalıştırsın.

ReisCode, Python sözdizimini Türkçe ve mizahi komutlarla birleştiren deneysel bir hobi projesidir. Python komutları, operatörler ve kütüphaneler kullanılabilir.

## Kullanım

Python 3.10 veya üzeri gerekir. Çalıştırmak için harici bağımlılık gerekmez.

```sh
python reiscode.py run examples/merhaba.reis
python reiscode.py translate examples/merhaba.reis
python reiscode.py check examples/merhaba.reis
python reiscode.py shell
python reiscode.py --version
```

İsteğe bağlı kurulum: `python -m pip install .`. Ardından `reiscode --help` kullanılabilir.

## Örnek

```python
tarif_et hesapla(a, b):
    geri_ver a + b

sonuc = hesapla(10, 20)
söyle_yav(sonuc)
```

Çıktı: `30`

| Reisçe | Python |
|---|---|
| eğer / yani | if |
| değilse / olmadı | else |
| tanım / tarif_et | def |
| yaz / söyle_yav | print |
| dön / geri_ver | return |

Tam aktif komut listesi: [keywords.py](reiscore/keywords.py).

## Mimari

- `reiscore/translator.py`: sözcüksel çeviri
- `reiscore/keywords.py`: komut sözlüğü
- `reiscore/runtime.py`: çalıştırma ortamı
- `reiscore/errors.py`: hata bildirimi
- `reiscore/cli.py`: terminal ve konsol
- `tests/`: birim testleri

Test komutu: `python -m unittest discover -s tests -v`.

## Sınırlar ve güvenlik

ReisCode bir sandbox değildir. Sadece güvenilen dosyaları çalıştırın. `translate` ve `check` kodu çalıştırmaz.
Aktif komut adları ayrılmış sözcüklerdir; değişken adı olarak kullanılmamalıdır.
Python f-string ifadelerinin içindeki Reisçe komutların çevirisi desteklenmez.
Eski v0.1 biçimindeki `eğer ... ise:` sözdizimi bu sürümde desteklenmez; `eğer ...:` kullanın.
Eski README'deki deneysel, çakışan komutlar aktif sözlüğe eklenmemiştir.

## Bozkır Edition (v0.3.0)

Kırşehir ağzından esinlenen özgün parodi mesajları varsayılan olarak konsolda ve hata bildirimlerinde kullanılır. Teknik hata ayrıntıları korunur. Mesajlar komut söz dizimini değiştirmez.

```sh
python reiscode.py --mode kirsehir shell
python reiscode.py --mode reis shell
python reiscode.py --mode plain shell
python reiscode.py --debug check examples/merhaba.reis
```

Mesaj havuzu: [messages.py](reiscore/messages.py). `translate` çıktısı ve başarılı `run` işleminin program çıktısı ek mesajlarla değiştirilmez.
