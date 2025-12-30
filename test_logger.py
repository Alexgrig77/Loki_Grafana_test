#!/usr/bin/env python3
"""
Мини-приложение для тестирования Loki и Grafana
Отправляет тестовые логи в Loki через HTTP API
"""

import requests
import json
import time
from datetime import datetime

# URL Loki API
LOKI_URL = "http://localhost:3100/loki/api/v1/push"


def send_log_to_loki(message, service, level):
    """
    Отправляет лог в Loki
    
    Args:
        message: Текст лога
        service: Название сервиса (для метки)
        level: Уровень лога (INFO, ERROR, DEBUG, CRITICAL, WARNING)
    """
    # Текущее время в наносекундах (Unix timestamp)
    timestamp_ns = int(time.time() * 1_000_000_000)
    
    # Формируем данные в формате Prometheus для Loki
    payload = {
        "streams": [
            {
                "stream": {
                    "service": service,
                    "level": level,
                    "job": "test-logger",
                    "app": "test-logger"
                },
                "values": [
                    [str(timestamp_ns), message]
                ]
            }
        ]
    }
    
    try:
        response = requests.post(
            LOKI_URL,
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 204:
            print(f"✓ [{level}] {service}: {message}")
            return True
        else:
            print(f"✗ Ошибка отправки лога: {response.status_code} - {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"✗ Не удалось подключиться к Loki по адресу {LOKI_URL}")
        print("  Убедитесь, что Loki запущен и доступен на порту 3100")
        return False
    except Exception as e:
        print(f"✗ Ошибка: {e}")
        return False


def main():
    print("=" * 60)
    print("Отправка тестовых логов в Loki...")
    print("=" * 60)
    print()
    
    # Проверка доступности Loki
    try:
        response = requests.get("http://localhost:3100/ready", timeout=2)
        if response.status_code == 200:
            print("✓ Loki доступен и готов к работе\n")
        else:
            print("⚠ Loki не готов, но попробуем отправить логи...\n")
    except:
        print("⚠ Не удалось проверить статус Loki, но попробуем отправить логи...\n")
    
    # Отправка различных типов логов
    send_log_to_loki("Приложение запущено", "app", "INFO")
    time.sleep(0.5)
    
    send_log_to_loki("Пользователь авторизован", "auth", "INFO")
    time.sleep(0.5)
    
    send_log_to_loki("Ошибка валидации данных", "validation", "ERROR")
    time.sleep(0.5)
    
    send_log_to_loki("Запрос к API выполнен", "api", "DEBUG")
    time.sleep(0.5)
    
    send_log_to_loki("Критическая ошибка системы", "system", "CRITICAL")
    time.sleep(0.5)
    
    # Дополнительные тестовые логи
    send_log_to_loki("Обработка запроса начата", "api", "DEBUG")
    time.sleep(0.5)
    
    send_log_to_loki("Предупреждение: высокая нагрузка", "system", "WARNING")
    time.sleep(0.5)
    
    send_log_to_loki("Транзакция завершена успешно", "app", "INFO")
    time.sleep(0.5)
    
    send_log_to_loki("Не удалось подключиться к базе данных", "database", "ERROR")
    time.sleep(0.5)
    
    send_log_to_loki("Кэш обновлен", "cache", "DEBUG")
    
    print()
    print("=" * 60)
    print("Логи отправлены!")
    print("=" * 60)
    print()
    print("Проверьте логи в Grafana:")
    print("  1. Откройте http://localhost:3000")
    print("  2. Войдите (admin/admin)")
    print("  3. Перейдите в Explore")
    print("  4. Выберите datasource 'Loki'")
    print("  5. Используйте запрос: {job=\"test-logger\"}")
    print()


if __name__ == "__main__":
    main()

