import unittest
from unittest.mock import patch, MagicMock
from pokemon_service import PokemonService

class TestPokemonService(unittest.TestCase):
    @patch('requests.get')
    def test_get_pokemon_info_success(self, mock_get):
        mock_resp = MagicMock()
        mock_resp.status_code = 200
        mock_resp.json.return_value = {'name': 'pikachu'}
        mock_get.return_value = mock_resp
        service = PokemonService()
        result = service.get_pokemon_info('pikachu')
        self.assertEqual(result['name'], 'pikachu')

    @patch('requests.get')
    def test_get_pokemon_info_404(self, mock_get):
        mock_resp = MagicMock()
        mock_resp.status_code = 404
        mock_get.return_value = mock_resp
        service = PokemonService()
        self.assertIsNone(service.get_pokemon_info('unknown'))
