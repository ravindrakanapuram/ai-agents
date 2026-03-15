import importlib
import subprocess
import toml

print("checking installed packages from the toml file......")

data = toml.load("pyproject.toml")

deps = data.get("dependencies", [])

missing_packages = []

for pkg in deps:
    if pkg == "python":
        continue
    try:
        importlib.import_module(f"{pkg.replace('-', '_')}")
        print (f"{pkg} installed ")
    except ImportError:
        missing_packages.append(pkg)
        print (f"{pkg} not installed ")

if missing_packages:
    print("The following packages are missing:")
    for pkg in missing_packages:
        print(pkg)
        subprocess.run(["poetry", "add", pkg])
else:
    print("All packages are installed.")




