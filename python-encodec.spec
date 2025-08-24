Name:		python-encodec
Version:	0.1.1
Release:	1
Source0:	https://files.pythonhosted.org/packages/source/e/encodec/encodec-%{version}.tar.gz
Summary:	High fidelity neural audio codec
URL:		https://pypi.org/project/encodec/
License:	Creative Commons Attribution-NonCommercial 4.0 International
Group:		Development/Python
BuildRequires:	python
BuildSystem:	python
BuildArch:	noarch

%description
High fidelity neural audio codec

%files
%{_bindir}/encodec
%{py_sitedir}/encodec
%{py_sitedir}/encodec-*.*-info
