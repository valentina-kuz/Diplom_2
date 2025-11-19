"""API клиент для работы с пользователями."""

from typing import Dict, Any, Optional
import requests
from helpers.api_client import APIClient
from config.urls import URLs


class UserAPI(APIClient):
    """Класс для работы с API пользователей."""
    
    def register_user(
        self,
        email: str,
        password: str,
        name: str
    ) -> requests.Response:
        """
        Зарегистрировать нового пользователя.
        
        Args:
            email: Email пользователя
            password: Пароль пользователя
            name: Имя пользователя
            
        Returns:
            Response объект
        """
        data = {
            "email": email,
            "password": password,
            "name": name
        }
        return self.post(URLs.REGISTER, data=data)
    
    def register_user_with_missing_field(
        self,
        email: Optional[str] = None,
        password: Optional[str] = None,
        name: Optional[str] = None
    ) -> requests.Response:
        """
        Зарегистрировать пользователя с пропущенными полями.
        
        Args:
            email: Email пользователя (опционально)
            password: Пароль пользователя (опционально)
            name: Имя пользователя (опционально)
            
        Returns:
            Response объект
        """
        data = {}
        if email is not None:
            data["email"] = email
        if password is not None:
            data["password"] = password
        if name is not None:
            data["name"] = name
        
        return self.post(URLs.REGISTER, data=data)
    
    def login_user(
        self,
        email: str,
        password: str
    ) -> requests.Response:
        """
        Авторизовать пользователя.
        
        Args:
            email: Email пользователя
            password: Пароль пользователя
            
        Returns:
            Response объект
        """
        data = {
            "email": email,
            "password": password
        }
        return self.post(URLs.LOGIN, data=data)
    
    def logout_user(self, refresh_token: str) -> requests.Response:
        """
        Выйти из системы.
        
        Args:
            refresh_token: Refresh токен пользователя
            
        Returns:
            Response объект
        """
        data = {"token": refresh_token}
        return self.post(URLs.LOGOUT, data=data)
    
    def get_user_info(self, access_token: str) -> requests.Response:
        """
        Получить информацию о пользователе.
        
        Args:
            access_token: Access токен пользователя
            
        Returns:
            Response объект
        """
        headers = {"Authorization": access_token}
        return self.get(URLs.USER, headers=headers)
    
    def update_user(
        self,
        access_token: str,
        email: Optional[str] = None,
        password: Optional[str] = None,
        name: Optional[str] = None
    ) -> requests.Response:
        """
        Обновить данные пользователя.
        
        Args:
            access_token: Access токен пользователя
            email: Новый email (опционально)
            password: Новый пароль (опционально)
            name: Новое имя (опционально)
            
        Returns:
            Response объект
        """
        data = {}
        if email is not None:
            data["email"] = email
        if password is not None:
            data["password"] = password
        if name is not None:
            data["name"] = name
        
        headers = {"Authorization": access_token}
        return self.patch(URLs.USER, data=data, headers=headers)
    
    def delete_user(self, access_token: str) -> requests.Response:
        """
        Удалить пользователя.
        
        Args:
            access_token: Access токен пользователя
            
        Returns:
            Response объект
        """
        headers = {"Authorization": access_token}
        return self.delete(URLs.USER, headers=headers)
