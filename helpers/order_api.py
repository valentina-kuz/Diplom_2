"""API клиент для работы с заказами."""

from typing import List, Optional
import requests
from helpers.api_client import APIClient
from config.urls import URLs


class OrderAPI(APIClient):
    """Класс для работы с API заказов."""
    
    def create_order(
        self,
        ingredients: List[str],
        access_token: Optional[str] = None
    ) -> requests.Response:
        """
        Создать заказ.
        
        Args:
            ingredients: Список ID ингредиентов
            access_token: Access токен пользователя (опционально)
            
        Returns:
            Response объект
        """
        data = {"ingredients": ingredients}
        headers = {}
        
        if access_token:
            headers["Authorization"] = access_token
        
        return self.post(URLs.ORDERS, data=data, headers=headers if headers else None)
    
    def create_order_without_ingredients(
        self,
        access_token: Optional[str] = None
    ) -> requests.Response:
        """
        Создать заказ без ингредиентов.
        
        Args:
            access_token: Access токен пользователя (опционально)
            
        Returns:
            Response объект
        """
        data = {"ingredients": []}
        headers = {}
        
        if access_token:
            headers["Authorization"] = access_token
        
        return self.post(URLs.ORDERS, data=data, headers=headers if headers else None)
    
    def get_user_orders(self, access_token: str) -> requests.Response:
        """
        Получить заказы пользователя.
        
        Args:
            access_token: Access токен пользователя
            
        Returns:
            Response объект
        """
        headers = {"Authorization": access_token}
        return self.get(URLs.ORDERS, headers=headers)
    
    def get_all_orders(self) -> requests.Response:
        """
        Получить все заказы (общая лента).
        
        Returns:
            Response объект
        """
        return self.get(URLs.ORDERS_ALL)
