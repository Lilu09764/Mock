import unittest
from unittest.mock import patch, MagicMock
from pokemon_name_translator import PokemonNameTranslator

class TestPokemonNameTranslator(unittest.TestCase):

    @patch('pokemon_name_translator.translate.TranslationServiceClient')
    def test_translate_success(self, MockClient):
        mock_client = MockClient.return_value
        mock_client.location_path.return_value = "projects/test/locations/global"
        mock_translation = MagicMock()
        mock_translation.translated_text = "Pikachu (fr)"
        mock_response = MagicMock()
        mock_response.translations = [mock_translation]
        mock_client.translate_text.return_value = mock_response

        translator = PokemonNameTranslator()
        result = translator.translate("pikachu", "fr")

        self.assertEqual(result, "Pikachu (fr)")

    @patch('pokemon_name_translator.translate.TranslationServiceClient')
    def test_translate_exception(self, MockClient):
        mock_client = MockClient.return_value
        mock_client.location_path.return_value = "projects/test/locations/global"
        mock_client.translate_text.side_effect = Exception("API error")

        translator = PokemonNameTranslator()
        result = translator.translate("pikachu", "fr")

        self.assertEqual(result, "pikachu")
