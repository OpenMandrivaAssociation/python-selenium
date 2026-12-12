%undefine _debugsource_packages
%define module	selenium
%define oname	selenium

Name:		python-selenium
Version:	4.55.0
Release:	2
Summary:	Python language bindings for Selenium WebDriver
License:	Apache-2.0
Group:		Development/Python
URL:		https://pypi.org/project/selenium
Source0:	https://files.pythonhosted.org/packages/source/s/selenium/%{oname}-%{version}.tar.gz

BuildSystem: python
BuildArch:	noarch
BuildRequires:	python
BuildRequires:  pkgconfig(python3)
BuildRequires:	python%{pyver}dist(certifi) >= 2026.10.23
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:  python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(trio)
BuildRequires:	python%{pyver}dist(trio-websocket)
BuildRequires:	python%{pyver}dist(typing-extensions)
BuildRequires:	python%{pyver}dist(urllib3)
BuildRequires:	python%{pyver}dist(websockets)
BuildRequires:	python%{pyver}dist(websocket-client)
BuildRequires:	python%{pyver}dist(wheel)

Requires:	python%{pyver}dist(certifi) >= 2026.10.23
Requires:	python%{pyver}dist(pysocks)
Requires:	python%{pyver}dist(trio) >= 0.31
Requires:	python%{pyver}dist(trio-websocket) >= 0.12.2
Requires:	python%{pyver}dist(typing-extensions) >= 4.15
Requires:	python%{pyver}dist(urllib3) >= 2.6.3
Requires:	python%{pyver}dist(websocket-client) >= 1.8

%description
Python language bindings for Selenium WebDriver.

The selenium package is used to automate web browser interaction from Python.
It uses the system certifi CA bundle. selenium-manager is a Rust program and
is not built here; the bindings use selenium-manager from PATH when it is installed.

%prep -a
# Do not compile the bundled selenium-manager. That needs a crate vendor
# tree or a crate repository, and cooker has neither available at build time.
sed -i 's/"setuptools", "setuptools-rust"/"setuptools"/' pyproject.toml
sed -i '/\[\[tool.setuptools-rust.ext-modules\]\]/,/^$/d' pyproject.toml
python - << 'PY'
from pathlib import Path
p = Path("selenium/webdriver/common/selenium_manager.py")
text = p.read_text()
old = "import json\nimport logging\nimport os\n"
new = "import json\nimport logging\nimport os\nimport shutil\n"
if old not in text:
    raise SystemExit("selenium_manager imports changed")
text = text.replace(old, new, 1)
old = """        elif compiled_path.is_file():
            path = compiled_path
        else:
"""
new = """        elif compiled_path.is_file():
            path = compiled_path
        elif (found := shutil.which("selenium-manager")) is not None:
            logger.debug("Selenium Manager found on PATH: %s", found)
            path = Path(found)
        else:
"""
if old not in text:
    raise SystemExit("selenium_manager lookup changed")
p.write_text(text.replace(old, new, 1))
PY

%files
%doc README.rst
%license LICENSE
%{py_puresitedir}/%{module}
%{py_puresitedir}/%{module}-%{version}.dist-info
