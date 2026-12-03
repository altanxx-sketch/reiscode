import unittest
from reiscore.translator import translate_source
from reiscore.runtime import new_namespace, run_python_code

class CoreTests(unittest.TestCase):
    def test_strings_comments(self):
        self.assertEqual(translate_source('yaz("eğer doğru") # yani\n'),
                         'print("eğer doğru") # yani\n')

    def test_mixed_python(self):
        code = translate_source("tarif_et hesapla(a, b):\n    geri_ver a+b\nsonuc = hesapla(10, 20)\n")
        namespace = new_namespace()
        run_python_code(code, namespace=namespace)
        self.assertEqual(namespace["sonuc"], 30)

    def test_namespace(self):
        namespace = new_namespace()
        run_python_code("sayi = 10", namespace=namespace)
        run_python_code("sayi += 2", namespace=namespace)
        self.assertEqual(namespace["sayi"], 12)

if __name__ == "__main__":
    unittest.main()
