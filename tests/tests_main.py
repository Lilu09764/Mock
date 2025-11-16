import unittest
from unittest.mock import patch, MagicMock
import sys
import os


sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from main import main

class TestMain(unittest.TestCase):

    @patch('main.PokemonService')
    @patch('main.PokemonNameTranslator')
    @patch('main.PokemonReport')
    def test_main_success(self, mock_report, mock_translator, mock_service):

        mock_pokemon_info = {'name': 'pikachu', 'height': 4, 'weight': 6}
        mock_service.return_value.get_pokemon_info.return_value = mock_pokemon_info
        mock_translator.return_value.translate.return_value = "Pikachu (французский)"
        mock_report_instance = MagicMock()
        mock_report.return_value = mock_report_instance


        main()


        mock_service.return_value.get_pokemon_info.assert_called_once_with("pikachu")
        mock_translator.return_value.translate.assert_called_once_with("pikachu", target_language="fr")
        mock_report_instance.generate_report.assert_called_once_with(
            mock_pokemon_info,
            "Pikachu (французский)",
            "pokemon_report.pdf"
        )

    @patch('main.PokemonService')
    @patch('main.PokemonNameTranslator')
    @patch('main.PokemonReport')
    def test_main_pokemon_not_found(self, mock_report, mock_translator, mock_service):

        mock_service.return_value.get_pokemon_info.return_value = None
        mock_report_instance = MagicMock()
        mock_report.return_value = mock_report_instance


        with patch('builtins.print') as mock_print:
            main()
            mock_print.assert_called_once_with("Pokemon not found.")


        mock_translator.return_value.translate.assert_not_called()
        mock_report_instance.generate_report.assert_not_called()

if __name__ == '__main__':
    unittest.main()