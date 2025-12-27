#
# Conditional build:
%bcond_without	doc	# API documentation

Summary:	An Insipid Sphinx Theme
Summary(pl.UTF-8):	Motyw Sphinksa Insipid
Name:		python3-insipid_sphinx_theme
Version:	0.4.4
Release:	1
License:	BSD
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/insipid-sphinx-theme/
Source0:	https://files.pythonhosted.org/packages/source/i/insipid-sphinx-theme/insipid_sphinx_theme-%{version}.tar.gz
# Source0-md5:	8b43dac04a77f54b84e5fbd287d13073
URL:		https://pypi.org/project/insipid-sphinx-theme/
BuildRequires:	python3-build
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.6
BuildRequires:	python3-setuptools >= 1:61
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
%if %{with doc}
BuildRequires:	python3-docutils >= 0.18
BuildRequires:	python3-jinja2 >= 2.11
BuildRequires:	python3-sphinx_last_updated_by_git
BuildRequires:	sphinx-pdg-3 >= 5
%endif
Requires:	python3-modules >= 1:3.6
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
An Insipid Sphinx Theme. This Sphinx theme was very much inspired by
(i.o.w. ripped off of) mdBook.

%description -l pl.UTF-8
Motyw Sphinksa Insipid, w dużej części zainspirowany przez mdBook.

%package apidocs
Summary:	API documentation for Python insipid_sphinx_theme module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona insipid_sphinx_theme
Group:		Documentation

%description apidocs
API documentation for Python insipid_sphinx_theme module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona insipid_sphinx_theme.

%prep
%setup -q -n insipid_sphinx_theme-%{version}

%build
%py3_build_pyproject

%if %{with doc}
%{__python3} -m zipfile -e build-3/*.whl build-3-doc
PYTHONPATH=$(pwd)/build-3-doc \
sphinx-build-3 -b html doc doc/_build/html
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE NEWS.rst README.rst
%{py3_sitescriptdir}/insipid_sphinx_theme
%{py3_sitescriptdir}/insipid_sphinx_theme-%{version}.dist-info

%if %{with doc}
%files apidocs
%defattr(644,root,root,755)
%doc doc/_build/html/{_downloads,_images,_modules,_static,showcase,*.html,*.js}
%endif
