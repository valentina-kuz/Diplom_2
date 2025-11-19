"""Базовый API клиент для работы с HTTP запросами."""

import requests
from typing import Optional, Dict, Any
from config.urls import URLs
from config.settings import Config


class APIClient:
    """Базовый класс для работы с API."""
    
    def __init__(self):
        """Инициализация клиента."""
        self.base_url = URLs.BASE_URL
        self.timeout = Config.REQUEST_TIMEOUT
        self.headers = Config.DEFAULT_HEADERS.copy()
    
    def _make_request(
        self,
        method: str,
        endpoint: str,
        data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        params: Optional[Dict[str, Any]] = None
    ) -> requests.Response:
        """
        Выполнить HTTP запрос.
        
        Args:
            method: HTTP метод (GET, POST, PUT, DELETE, PATCH)
            endpoint: Эндпоинт API
            data: Данные для отправки в теле запроса
            headers: Дополнительные заголовки
            params: Параметры запроса
            
        Returns:
            Объект Response
        """
        url = f"{self.base_url}{endpoint}"
        request_headers = self.headers.copy()
        
        if headers:
            request_headers.update(headers)
        
        response = requests.request(
            method=method,
            url=url,
            json=data,
            headers=request_headers,
            params=params,
            timeout=self.timeout
        )
        
        return response
    
    def get(
        self,
        endpoint: str,
        headers: Optional[Dict[str, str]] = None,
        params: Optional[Dict[str, Any]] = None
    ) -> requests.Response:
        """Выполнить GET запрос."""
        return self._make_request("GET", endpoint, headers=headers, params=params)
    
    def post(
        self,
        endpoint: str,
        data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None
    ) -> requests.Response:
        """Выполнить POST запрос."""
        return self._make_request("POST", endpoint, data=data, headers=headers)
    
    def put(
        self,
        endpoint: str,
        data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None
    ) -> requests.Response:
        """Выполнить PUT запрос."""
        return self._make_request("PUT", endpoint, data=data, headers=headers)
    
    def patch(
        self,
        endpoint: str,
        data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None
    ) -> requests.Response:
        """Выполнить PATCH запрос."""
        return self._make_request("PATCH", endpoint, data=data, headers=headers)
    
    def delete(
        self,
        endpoint: str,
        headers: Optional[Dict[str, str]] = None
    ) -> requests.Response:
        """Выполнить DELETE запрос."""
        return self._make_request("DELETE", endpoint, headers=headers)
