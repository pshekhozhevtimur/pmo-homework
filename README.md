# Подготовка репозитория

Учебная работа по ПМО от 02.10.2026. В репозитории настроены проверка Python-кода,
форматирование и pre-commit. В `ds_project` лежит небольшой пример, на котором
можно проверить окружение.

За основу структуры взят
[шаблон из задания](https://github.com/v-goncharenko/data-science-template).
Здесь используются обычное виртуальное окружение и pip. Для проверки и
форматирования Python выбран Ruff: он также умеет сортировать импорты.

## Что лежит в репозитории

```text
.
├── ds_project/
│   ├── __init__.py
│   └── main.py
├── .github/workflows/checks.yml
├── .gitattributes
├── .gitignore
├── .pre-commit-config.yaml
├── pyproject.toml
├── requirements-dev.txt
├── CONTRIBUTING.md
└── README.md
```

Настройки Ruff находятся в `pyproject.toml`, список проверок перед коммитом в
`.pre-commit-config.yaml`. Версии Ruff и pre-commit закреплены в
`requirements-dev.txt`, версии хуков указаны в их конфигурации.

## Как подготовить окружение

Нужны Git и Python 3.11 или новее. Сначала склонируйте репозиторий с GitHub.
В его папке откройте PowerShell и выполните:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pre_commit install
```

После клонирования на другом компьютере окружение и хук нужно установить заново.
Команды для macOS и Linux приведены в [CONTRIBUTING.md](CONTRIBUTING.md).

## Как запустить пример

```powershell
.\.venv\Scripts\python.exe -m ds_project.main
```

Программа выводит количество чисел в списке и их среднее значение. Дополнительные
библиотеки для неё не нужны.

## Как проверить код

```powershell
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m ruff format --check .
.\.venv\Scripts\python.exe -m pre_commit run --all-files
```

Первая команда запускает линтер, вторая проверяет форматирование. Последняя
выполняет весь набор проверок и может исправлять файлы. Подробности и команды для
исправлений есть в [CONTRIBUTING.md](CONTRIBUTING.md).

## Как ведём репозиторий

Используем GitHub Flow. Основная ветка называется `main`, в неё попадают готовые
изменения. Для каждой задачи создаём отдельную ветку, например
`feature/add-calculation` или `fix/readme-command`.

Работаем небольшими коммитами с понятными сообщениями. Перед коммитом проверяем
код, затем отправляем ветку на GitHub и открываем Pull Request. В описании пишем,
что изменили и как это проверили. После просмотра изменений и успешных проверок
объединяем ветку с `main`.

Новые функции добавляем в `ds_project`. Если меняются команды запуска или
зависимости, обновляем и документацию. Папка `.venv` и кеши инструментов исключены
из Git через `.gitignore`.

## Проверки на GitHub

В GitHub Actions настроен процесс `Checks`. Он запускается после отправки
изменений и при работе с Pull Request, выполняет pre-commit и запускает пример.
Результат можно посмотреть на вкладке **Actions**.

Загрузка через сайт GitHub не запускает локальные хуки. Проверку таких изменений
выполняет GitHub Actions.
