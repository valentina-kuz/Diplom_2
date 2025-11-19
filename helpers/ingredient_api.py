"""API клиент для работы с ингредиентами."""

import requests
from helpers.api_client import APIClient
from config.urls import URLs


class IngredientAPI(APIClient):
    """Класс для работы с API ингредиентов."""
    
    def get_ingredients(self) -> requests.Response:
        """
        Получить список всех доступных ингредиентов.
        
        Returns:
            Response объект
        """
        return self.get(URLs.INGREDIENTS)
