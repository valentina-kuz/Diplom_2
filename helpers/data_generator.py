"""Генератор тестовых данных."""

import random
import string
from typing import Dict, Any


class DataGenerator:
    """Класс для генерации тестовых данных."""
    
    @staticmethod
    def generate_random_string(length: int = 10) -> str:
        """
        Сгенерировать случайную строку.
        
        Args:
            length: Длина строки
            
        Returns:
            Случайная строка
        """
        return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))
    
    @staticmethod
    def generate_random_email() -> str:
        """
        Сгенерировать случайный email.
        
        Returns:
            Случайный email
        """
        import time
        try:
            from faker import Faker
            fake = Faker()
            timestamp = str(int(time.time() * 1000))
            base_email = fake.email()
            username, domain = base_email.split('@')
            return f"{username}_{timestamp}@{domain}"
        except ImportError:
            import time
            timestamp = str(int(time.time() * 1000))
            username = DataGenerator.generate_random_string(8)
            domain = DataGenerator.generate_random_string(6)
            return f"{username}_{timestamp}@{domain}.com"
    
    @staticmethod
    def generate_random_name() -> str:
        """
        Сгенерировать случайное имя.
        
        Returns:
            Случайное имя
        """
        try:
            from faker import Faker
            fake = Faker()
            return fake.name()
        except ImportError:
            return f"User_{DataGenerator.generate_random_string(6)}"
    
    @staticmethod
    def generate_random_password(length: int = 10) -> str:
        """
        Сгенерировать случайный пароль.
        
        Args:
            length: Длина пароля
            
        Returns:
            Случайный пароль
        """
        return ''.join(random.choices(
            string.ascii_letters + string.digits,
            k=length
        ))
    
    @staticmethod
    def generate_user_data() -> Dict[str, str]:
        """
        Сгенерировать данные пользователя.
        
        Returns:
            Словарь с данными пользователя
        """
        return {
            "email": DataGenerator.generate_random_email(),
            "password": DataGenerator.generate_random_password(),
            "name": DataGenerator.generate_random_name()
        }
