Name:           python3-setuptools_scm
Version:        8.1.0
Release:        1%{?dist}
Summary:        A utility for managing Python package versions using version control systems
Summary(ru):    Утилита для управления версиями Python-пакетов с использованием систем контроля версий

License:        MIT
URL:            https://pypi.python.org/pypi/setuptools_scm
Source0:        https://files.pythonhosted.org/packages/source/s/setuptools_scm/setuptools_scm-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3
BuildRequires:  python3-devel
BuildRequires:  python3-libs
BuildRequires:  python3-packaging
BuildRequires:  python3-setuptools

Requires:       python3
Requires:       python3-libs
Requires:       python3-setuptools

%description
setuptools_scm is a Python library that derives a package version from the
underlying version control system metadata (such as Git or Mercurial). It helps
keep project versions consistent with VCS tags and simplifies release workflows.

%description -l ru
setuptools_scm — библиотека Python, которая автоматически определяет версию
пакета на основе метаданных системы контроля версий (например, Git или
Mercurial). Это упрощает управление версиями и позволяет поддерживать номер
версии в соответствии с тегами VCS.

%prep
%autosetup -n setuptools_scm-%{version}

%build
pip3 wheel -w dist --no-build-isolation --no-deps --no-cache-dir $PWD

%install
pip3 install --ignore-installed --no-deps --root=%{buildroot} --no-index --no-user --find-links=dist setuptools_scm
if [ -d "%{buildroot}%{python3_sitelib}" ]; then
  find "%{buildroot}%{python3_sitelib}" -type f -name '*.pyc' -delete || :
  find "%{buildroot}%{python3_sitelib}" -type d -name '__pycache__' -prune -exec rm -rf {} + || :
fi

%check
%{__python3} -m unittest discover

%files
%{python3_sitelib}/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 8.1.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
