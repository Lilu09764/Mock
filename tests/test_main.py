import unittest
from unittest.mock import patch, MagicMock
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from main import main

class TestMain(unittest.TestCase):
    @patch('main.PokemonService')
    @patch('main.PokemonNameTranslator')
    @patch('main.PokemonReport')
    def test_main_success(self, MockReport, MockTranslator, MockService):
        svc = MockService.return_value
        svc.get_pokemon_info.return_value = {
            'name': 'pikachu', 'height': 4, 'weight': 60,
            'abilities': [{'ability': {'name': 'static'}}],
            'types': [{'type': {'name': 'electric'}}]
        }
        tr = MockTranslator.return_value
        tr.translate.return_value = 'Pikachu (fr)'
        rep = MockReport.return_value
        with patch('builtins.print') as p:
            main()
            p.assert_any_call("PDF report saved as pokemon_report.pdf")
        svc.get_pokemon_info.assert_called_once_with("pikachu")

        tr.translate.assert_called_once_with("pikachu", target_language="fr")
        rep.generate_report.assert_called_once_with(
            {'name': 'pikachu', 'height': 4, 'weight': 60,
             'abilities': [{'ability': {'name': 'static'}}],
             'types': [{'type': {'name': 'electric'}}]},
            "Pikachu (fr)",
            "pokemon_report.pdf"
        )

    @patch('main.PokemonService')
    @patch('main.PokemonNameTranslator')
    @patch('main.PokemonReport')
    def test_main_not_found(self, MockReport, MockTranslator, MockService):
        svc = MockService.return_value
        svc.get_pokemon_info.return_value = None
        MockTranslator.return_value = MagicMock()
        MockReport.return_value = MagicMock()
        with patch('builtins.print') as p:
            main()
            p.assert_called_with("Pokemon not found.")
