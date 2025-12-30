# Loki + Grafana - Система логирования

## Описание

Docker Compose конфигурация для запуска системы логирования на базе Loki и Grafana.

## Запуск

```bash
cd /root/Loki+Grafana
docker compose up -d
```

## Доступ

- **Grafana**: http://localhost:3000
  - Логин: `admin`
  - Пароль: `admin`

- **Loki API**: http://localhost:3100

## Тестирование

Для отправки тестовых логов в Loki используйте:

```bash
python3 test_logger.py
```

Приложение отправит различные типы логов (INFO, ERROR, DEBUG, CRITICAL, WARNING) с разными метками сервисов.

## Просмотр логов в Grafana

1. Откройте http://localhost:3000
2. Войдите (admin/admin)
3. Перейдите в **Explore** (иконка компаса в меню слева)
4. Выберите datasource **Loki**
5. Используйте запросы:
   - `{job="test-logger"}` - все логи из тестового приложения
   - `{level="ERROR"}` - только ошибки
   - `{service="api"}` - логи от API сервиса
   - `{level="ERROR", service="system"}` - ошибки системы

## Структура проекта

```
Loki+Grafana/
├── docker-compose.yml          # Конфигурация Docker Compose
├── loki-config/
│   └── loki-config.yaml        # Конфигурация Loki
├── grafana-provisioning/
│   └── datasources/
│       └── loki.yaml           # Автоматическая настройка datasource
├── test_logger.py              # Тестовое приложение для отправки логов
├── requirements.txt            # Зависимости Python
└── README.md                   # Этот файл
```

## Остановка

```bash
docker compose down
```

## Очистка данных

```bash
docker compose down -v
```

**Внимание**: Это удалит все сохраненные логи и настройки Grafana!

