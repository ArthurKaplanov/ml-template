# Cookiecutter поддерживает хуки pre_gen_project и post_gen_project:
# первый запускается до генерации проекта, второй после генерации.
# Это удобно, например, чтобы проверить корректность имени Python-пакета или удалить лишние файлы после выбора опций.

import re
import sys

MODULE_REGEX = r"^[_a-zA-Z][_a-zA-Z0-9]+$"

package_name = "{{ cookiecutter.package_name }}"

if not re.match(MODULE_REGEX, package_name):
    print(f"ERROR: {package_name} is not a valid Python package name.")
    sys.exit(1)