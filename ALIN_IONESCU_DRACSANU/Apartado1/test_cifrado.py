import unittest
from cifrado import cifrado_cesar, descifrado_cesar

class TestCifradoCesar(unittest.TestCase):
    # Cifrado básico
    def test_cifrado_basico(self):
        self.assertEqual(cifrado_cesar("abc", 1), "bcd")

    # Descifrado
    def test_descifrado_basico(self):
        self.assertEqual(descifrado_cesar("bcd", 1), "abc")

    # Manejo de mayúsculas y espacios
    def test_mayusculas_y_espacios(self):
        self.assertEqual(cifrado_cesar("Hola Mundo!", 3), "Krod Pxqgr!")

    # Comprueba la función de desplazamiento circular
    def test_desplazamiento_circular(self):
        self.assertEqual(cifrado_cesar("xyz", 3), "abc")

if __name__ == '__main__':
    unittest.main()