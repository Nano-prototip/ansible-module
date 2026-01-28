## ШАГИ с 1 по 6

Для проверки скрипта использовались файлы:

`./ansible/test_module_vars.json`

`./ansible/create_file.py`

Команда: `python3 create_file.py < ./test_module_vars.json`

Далее был создан тестовый плейбук `test_create_file.yml`, а также создана дирректория для модулей `./modules`, куда поместили скрипт `create_file.py`
Была проведена проверка работы на идемпотентность посредством команды: `ansible-playbook test_create_file.yml --module-path ./modules`


## ШАГИ с 8 по 16

**Шаг  8** Инициализировал коллекцию командой: `ansible-galaxy collection init szykov.yandex_cloud_elk`
**Шаг  9** В дирректорию `./szykov/yandex_cloud_elk/plugins/modules` поместил `create_file.py`
**Шаг 10** Создал в дирректории `./szykov/yandex_cloud_elk/roles/create_file_role` дирректории `default` (добавлен файл main.yml с соответствующими дефолтными значениями) и `tasks` (добавлен файл main.yml с тасками)  
**Шаг 11** Создал плейбук в корне проекта `playbook.yml`
**Шаг 12** Создана документация в дирректориях `./szykov/yandex_cloud_elk/docs` и `./szykov/yandex_cloud_elk/meta`
**Шаг 13** Сбилжен архив `./szykov/yandex_cloud_elk/szykov-yandex_cloud_elk-1.0.0.tar.gz`
**Шаг 14** Настроен `ansible.cfg` в корне проекта. 
**Шаг 15** Установлен коллекция командой: `ansible-galaxy collection install ./szykov/yandex_cloud_elk/szykov-yandex_cloud_elk-1.0.0.tar.gz`