from pathlib import Path
from types import SimpleNamespace
import sys


def paths(values, name):
    if not isinstance(values, (list, tuple, set)):
        raise ValueError(f"{name} должен содержать список путей относительно папки игры.")
    return {path.replace("\\", "/").lower() for path in values}


def run(settings, action):
    if action not in ("base", "release", "zip", "zip_list", "zip_verify"):
        raise ValueError("Ожидается base, release, zip, zip_list или zip_verify.")
    settings = SimpleNamespace(
        RELEASE_SOURCE=getattr(settings, "RELEASE_SOURCE", r"D:\Games\FL_MOD"),
        RELEASE_LAUNCHER=getattr(settings, "RELEASE_LAUNCHER", r"D:\work\FLLauncher"),
        RELEASE_BASE_VERSION=getattr(settings, "RELEASE_BASE_VERSION", "1.0.0"),
        RELEASE_VERSION=getattr(settings, "RELEASE_VERSION", ""),
        RELEASE_FULL_HASH=getattr(settings, "RELEASE_FULL_HASH", False),
        RELEASE_ONLY=getattr(settings, "RELEASE_ONLY", None),
        RELEASE_DELETE=getattr(settings, "RELEASE_DELETE", []),
        RELEASE_GIT_DIR=getattr(settings, "RELEASE_GIT_DIR", r"D:\Games\FL_MOD-Updates"),
        RELEASE_SIGNING_KEY=getattr(settings, "RELEASE_SIGNING_KEY", "NomadLauncher-Stable-v1"),
        RELEASE_STARTER_URL=getattr(settings, "RELEASE_STARTER_URL", ""),
        RELEASE_MAX_DIFF_MIB=getattr(settings, "RELEASE_MAX_DIFF_MIB", 2048),
    )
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
        settings = None
    run(settings, sys.argv[1])
