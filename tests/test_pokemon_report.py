import unittest
from unittest.mock import patch, MagicMock
from pokemon_report import PokemonReport

class TestPokemonReport(unittest.TestCase):
    @patch.object(PokemonReport, 'create_html_report', return_value="report_template.html")
    @patch('pdfkit.from_file')
    def test_generate_report(self, mock_from_file, mock_create_html):

        mock_config = MagicMock()
        with patch('pokemon_report.config', mock_config):
            report = PokemonReport()
            pokemon_info = {
                'name': 'pikachu',
                'height': 4,
                'weight': 60,
                'abilities': [{'ability': {'name': 'static'}}],
                'types': [{'type': {'name': 'electric'}}]
            }
            report.generate_report(pokemon_info, "Pikachu (fr)", "test.pdf")

            mock_create_html.assert_called_once_with(pokemon_info, "Pikachu (fr)")
            mock_from_file.assert_called_once_with(
                "report_template.html",
                "test.pdf",
                configuration=mock_config
            )
