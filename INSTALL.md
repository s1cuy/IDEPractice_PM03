# Установка и настройка

1. Распаковать архив в C:\Users\nikit (или другой каталог пользователя) и открыть IDEPractice_PM03 в PyCharm через File > Open.
2. Ctrl+Alt+S, найти Python Interpreter, добавить локальный Virtualenv, выбрать установленный Python 3.15, расположение .venv в каталоге проекта. Если окружение уже выбрано, ничего не менять.
3. В PowerShell из каталога проекта: `py -3.15 -m venv .venv` (только если окружения ещё нет и команда py доступна). Альтернатива: выбрать интерпретатор через PyCharm.
4. Проверка: `.\.venv\Scripts\python.exe --version`. Запуск: `.\.venv\Scripts\python.exe main.py`. Тесты: `.\.venv\Scripts\python.exe -m unittest -v`.
5. В OpenIDE открыть отдельную копию main.py и test_main.py; настроить Python Community Edition и локальный Python 3.15 либо выполнить команды в терминале IDE. Зафиксировать реально доступные функции.
