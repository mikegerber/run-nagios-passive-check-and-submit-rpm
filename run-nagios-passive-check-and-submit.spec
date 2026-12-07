# Python 3.12 is the default on Rocky 10, use the same version on 8+9
%if 0%{?rhel} == 8 || 0%{?rhel} == 9
%global python3_pkgversion 3.12
%endif

Name:           run-nagios-passive-check-and-submit
Version:        0.1.6
Release:        3%{?dist}
Summary:        Run a Nagios passive check and submit its result via the Nagios CGI
License:        UNKNOWN
URL:            https://github.com/mikegerber/%{name}
Source0:        %{url}/archive/%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildArch:      noarch

BuildRequires:  pyproject-rpm-macros
BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-setuptools
BuildRequires:  python%{python3_pkgversion}-wheel
BuildRequires:  python%{python3_pkgversion}-pip
BuildRequires:  python%{python3_pkgversion}-packaging

%description
Run a Nagios passive check and submit its result via the Nagios CGI.

%prep
%autosetup

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files run_nagios

%files -f %{pyproject_files}
%{_bindir}/run-nagios-passive-check-and-submit

%changelog
* Sun Dec 06 2026 Mike Gerber <mike@mike-gerber.de> - 0.1.6-3
- Add packaging BuildRequires to fix the build on Rocky 9

* Sat Nov 07 2026 Mike Gerber <mike@mike-gerber.de> - 0.1.6-2
- Rebuild for Python 3.12 on Rocky 8+9

* Thu Nov 05 2026 Mike Gerber <mike@mike-gerber.de> - 0.1.6-1
- Update to 0.1.6
- Switch to pyproject.toml packaging

* Tue Nov 03 2026 Mike Gerber <mike@mike-gerber.de> - 0.1.5-4
- Rebuild for Fedora 45
- Change Source0 to provide a filename with %name
