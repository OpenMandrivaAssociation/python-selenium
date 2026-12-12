%undefine _debugsource_packages
%define module	selenium
# oname required for vendoring script
%define oname	selenium

# NOTE	Run create_vendored_crate_archive.sh script to create vendor archive-
# NOTE	when you update this package, submit archive to to abf and update-
# NOTE	Source1 & yml.

Name:		python-selenium
Version:	4.55.0
Release:	1
Summary:	Python language bindings for Selenium WebDriver
License:	Apache-2.0
Group:		Development/Python
URL:		https://pypi.org/project/selenium
Source0:	https://files.pythonhosted.org/packages/source/s/selenium/%{oname}-%{version}.tar.gz
Source1:	%{oname}-%{version}-vendor.tar.xz

BuildSystem: python
BuildRequires:	python
BuildRequires:  pkgconfig(python3)
BuildRequires:	python%{pyver}dist(certifi)
BuildRequires:	python%{pyver}dist(maturin)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:  python%{pyver}dist(setuptools)
BuildRequires:  python%{pyver}dist(setuptools-rust)
BuildRequires:	python%{pyver}dist(trio)
BuildRequires:	python%{pyver}dist(trio-websocket)
BuildRequires:	python%{pyver}dist(typing-extensions)
BuildRequires:	python%{pyver}dist(urllib3)
BuildRequires:	python%{pyver}dist(websockets)
BuildRequires:	python%{pyver}dist(websocket-client)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	cargo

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

%prep -a
# Extract vendored crates. rust-packaging pulls python-rust2rpm, which
# still requires Python 3.14.
tar xf %{S:1}
rm -f Cargo.toml.orig
mkdir -p .cargo
cat > .cargo/config.toml << 'EOF'
[net]
offline = true

[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF

%build -p
export CARGO_HOME=$PWD/.cargo
export CARGO_NET_OFFLINE=true
# Cargo.toml sets lto = true. Combined with the distro
# -C linker-plugin-lto, rustc aborts in LLVM on __rust_alloc.
export CARGO_PROFILE_RELEASE_LTO=off
%build -a
cargo tree --locked --offline --edges no-build,no-dev,no-proc-macro \
	--prefix none --format '{l}: {p}' \
	| sed -e "s: ($(pwd)[^)]*)::g" -e 's: / :/:g' -e 's:/: OR :g' \
	| sort -u > LICENSES.dependencies

%files
%doc README.rst
%license LICENSE LICENSES.dependencies
%{python_sitearch}/%{module}
%{python_sitearch}/%{module}-%{version}.dist-info
