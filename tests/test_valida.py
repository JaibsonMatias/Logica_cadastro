import unittest
from unittest.mock import patch

import valida


class TestValida(unittest.TestCase):
    def test_nome_aceita_nome_sem_numeros(self):
        with patch("builtins.input", return_value="Cliente Exemplo"):
            self.assertEqual(valida.Nome(), "Cliente Exemplo")

    def test_senha_remove_espacos_externos(self):
        with patch("builtins.input", return_value="  senha-segura  "):
            self.assertEqual(valida.Senha(), "senha-segura")

    def test_telefone_aceita_nove_a_onze_digitos(self):
        with patch("builtins.input", return_value="11999999999"):
            self.assertEqual(valida.Fone(), "11999999999")

    def test_data_valida(self):
        with patch("builtins.input", return_value="01/01/2022"):
            self.assertEqual(valida.Data(), "01/01/2022")


if __name__ == "__main__":
    unittest.main()
