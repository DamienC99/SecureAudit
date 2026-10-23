import importlib
import pkgutil
import checks
from checks.base import BaseCheck

def load_all_checks():
    checks_list = []
    for finder, name, _ in pkgutil.walk_packages(
        path=checks.__path__,
        prefix=checks.__name__ + '.',
    ):
        module = importlib.import_module(name)
        for cls in module.__dict__.values():
            if isinstance(cls, type):
                if issubclass(cls, BaseCheck):
                   if cls is not BaseCheck:
                       checks_list.append(cls())
    return checks_list

if __name__ == "__main__":
    checks_list = load_all_checks()
    print(f"[*] {len(checks_list)} checks charges :")
    for check in checks_list:
        print(f"  [{check.severity}] {check.id} - {check.name}")
