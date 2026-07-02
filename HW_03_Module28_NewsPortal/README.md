# HW_03_Module28_NewsPortal

Продолжение проекта News Portal для модуля 28 «Продвинутые возможности работы с Django».

## Что сделано

В проект добавлена настройка логирования по требованиям итогового задания 4.1.

Реализовано:

- вывод сообщений уровня `DEBUG` и выше в консоль при `DEBUG = True`;
- для консоли используется разный формат сообщений:
  - `DEBUG` и `INFO`: время, уровень, сообщение;
  - `WARNING`: время, уровень, путь к источнику, сообщение;
  - `ERROR` и `CRITICAL`: время, уровень, путь к источнику, сообщение, стек ошибки;
- запись сообщений `INFO` и выше из логгера `django` в файл `logs/general.log` только при `DEBUG = False`;
- запись сообщений `ERROR` и `CRITICAL` в файл `logs/errors.log` из логгеров:
  - `django.request`;
  - `django.server`;
  - `django.template`;
  - `django.db.backends`;
- запись сообщений безопасности из логгера `django.security` в файл `logs/security.log`;
- отправка сообщений `ERROR` и выше из `django.request` и `django.server` на почту администраторам только при `DEBUG = False`;
- дочерние логгеры `django.request`, `django.server`, `django.template` и `django.db.backends` имеют уровень `DEBUG` и `propagate = True`, поэтому все их сообщения доходят до основного логгера `django` и выводятся в консоль при `DEBUG = True`;
- объявлены `ADMINS` и `SERVER_EMAIL` для работы `AdminEmailHandler`;
- добавлен вспомогательный форматтер `NewsPaper/logging_utils.py` для разного формата сообщений в консоли.

## Основные файлы

```text
NewsPaper/settings.py
NewsPaper/logging_utils.py
logs/.gitkeep
```

## Запуск проекта

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Проверка настроек Django

```bash
python manage.py check
```

## Где находятся настройки логирования

В конце файла:

```text
NewsPaper/settings.py
```

добавлен словарь:

```python
LOGGING = {
    ...
}
```

## Логи

Файлы логов создаются в папке:

```text
logs/
```

Используемые файлы:

```text
logs/general.log
logs/errors.log
logs/security.log
```

Сами `.log` файлы могут появиться после запуска проекта и возникновения соответствующих сообщений.

## Почта

Для отправки писем администраторам используется обработчик:

```python
django.utils.log.AdminEmailHandler
```

По умолчанию в учебном проекте почта настроена через console backend, чтобы проект можно было запускать без личных паролей.

Для реальной отправки писем нужно заполнить `.env` по примеру `.env.example`.

## Итоговое задание модуля 28

Требования задания закрыты:

- консольное логирование работает при `DEBUG = True`;
- `general.log` работает при `DEBUG = False`;
- `errors.log` собирает ошибки нужных логгеров;
- `security.log` собирает сообщения безопасности;
- почтовая отправка ошибок настроена для `django.request` и `django.server`;
- используются фильтры `RequireDebugTrue` и `RequireDebugFalse`.
