r"""Параметры для settings.py

RELEASE_SOURCE = r"D:\Games\FL_MOD"
RELEASE_LAUNCHER = r"D:\work\FLLauncher"
RELEASE_BASE_VERSION = "1.0.0"
RELEASE_VERSION = ""                 # Пусто — следующий номер
RELEASE_FULL_HASH = False
RELEASE_ONLY = None                  # Все добавления и замены или список путей
RELEASE_DELETE = []                  # Например ["DATA/old.wav"]

RELEASE_GIT_DIR = r"D:\Games\FL_MOD-Updates"  # Отдельная репа GitHub с origin
RELEASE_SIGNING_KEY = "NomadLauncher-Stable-v1"
RELEASE_STARTER_URL = ""             # HTTPS-страница торрента
RELEASE_MAX_DIFF_MIB = 2048
"""

from pathlib import Path
import sys


def check_settings(settings, action):
    names = ["RELEASE_SOURCE", "RELEASE_LAUNCHER"]
    if action in ("base", "zip", "zip_verify"):
        names.append("RELEASE_BASE_VERSION")
    if action == "release":
        names.extend([
            "RELEASE_VERSION", "RELEASE_FULL_HASH", "RELEASE_ONLY", "RELEASE_DELETE",
            "RELEASE_GIT_DIR", "RELEASE_SIGNING_KEY", "RELEASE_STARTER_URL", "RELEASE_MAX_DIFF_MIB",
        ])
    missing = [name for name in names if not hasattr(settings, name)]
    if missing:
        message = "В settings.py отсутствуют параметры " + ", ".join(missing)
        examples = [line for line in (__doc__ or "").splitlines() if line.partition(" = ")[0] in missing]
        raise RuntimeError(message + ". Пример заполнения\n" + "\n".join(examples))


def paths(values, name):
    if not isinstance(values, (list, tuple, set)):
        raise ValueError(f"{name} должен содержать список путей относительно папки игры.")
    return {path.replace("\\", "/").lower() for path in values}


def run(settings, action):
    if action not in ("base", "release", "zip", "zip_list", "zip_verify"):
        raise ValueError("Ожидается base, release, zip, zip_list или zip_verify.")
    check_settings(settings, action)
    tools = Path(settings.RELEASE_LAUNCHER) / "tools"
    if not (tools / "deploy.py").is_file():
        raise FileNotFoundError("Проверь RELEASE_LAUNCHER. В папке лаунчера нужен tools/deploy.py.")
    if not settings.RELEASE_SOURCE or not Path(settings.RELEASE_SOURCE).is_dir():
        raise FileNotFoundError("RELEASE_SOURCE должен указывать на папку готовой игры.")
    sys.path.insert(0, str(tools))
    import deploy

    if action in ("zip", "zip_list", "zip_verify"):
        import release_zip
        if action == "zip_list":
            release_zip.inventory(settings)
        elif action == "zip_verify":
            release_zip.verify_zip(settings)
        else:
            release_zip.build_zip(settings)
        return

    if action == "base":
        deploy.version_number(settings.RELEASE_BASE_VERSION)
        deploy.create_base(settings, settings.RELEASE_BASE_VERSION, print)
        return

    import git_release

    only = settings.RELEASE_ONLY
    if only is not None:
        only = paths(only, "RELEASE_ONLY")
    deleted = paths(settings.RELEASE_DELETE, "RELEASE_DELETE")
    git_release.publish(settings, only, deleted)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise ValueError("Укажи одно действие для release.py.")
    try:
        import settings
    except ModuleNotFoundError as error:
        if error.name != "settings":
            raise
        raise RuntimeError("Создай settings.py рядом с release.py. Примеры в начале скрипта.") from None
    run(settings, sys.argv[1])
