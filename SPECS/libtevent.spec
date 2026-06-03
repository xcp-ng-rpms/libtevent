%global package_speccommit add1bc06a877f30e26a06bdff5775cd7b8d01739
%global usver 0.17.1
%global xsver 1
%global xsrel %{xsver}%{?xscount}%{?xshash}
%bcond_without python3

%global talloc_version 2.4.3

Name:           libtevent
Version:        0.17.1
Release: %{?xsrel}~XCPNG2698.2%{?dist}
Summary:        The tevent library
License:        LGPL-3.0-or-later
URL:            http://tevent.samba.org/
Source0: tevent-0.17.1.tar.gz

BuildRequires: gcc
BuildRequires: gnupg2
BuildRequires: libcmocka-devel >= 1.1.3
BuildRequires: libtalloc-devel >= %{talloc_version}
BuildRequires: libxslt
BuildRequires: make
%if %{with python3}
BuildRequires: python3-devel
BuildRequires: python3-talloc-devel >= %{talloc_version}
%endif

Provides: bundled(libreplace)
Obsoletes: python2-tevent < 0.10.0-1

%description
Tevent is an event system based on the talloc memory management library.
Tevent has support for many event types, including timers, signals, and
the classic file descriptor events.
Tevent also provide helpers to deal with asynchronous code providing the
tevent_req (Tevent Request) functions.

%package devel
Summary:        Developer tools for the Tevent library

Requires: libtevent%{?_isa} = %{version}-%{release}
Requires: libtalloc-devel%{?_isa} >= %{talloc_version}

%description devel
Header files needed to develop programs that link against the Tevent library.


%if %{with python3}
%package -n python3-tevent
Summary:        Python 3 bindings for the Tevent library

Requires: libtevent%{?_isa} = %{version}-%{release}
%{?python_provide:%python_provide python3-tevent}

%description -n python3-tevent
Python 3 bindings for libtevent
#endif with python
%endif

%prep
%autosetup -n tevent-%{version} -p1

%build
# workaround https://gitlab.com/ita1024/waf/-/issues/2472
export PYTHONARCHDIR=%{python3_sitearch}
%configure --disable-rpath \
           --bundled-libraries=NONE \
           --builtin-libraries=replace

%make_build

%check
%make_build check

%install
%make_install

%files
%license LICENSE
%{_libdir}/libtevent.so.*

%files devel
%{_includedir}/tevent.h
%{_libdir}/libtevent.so
%{_libdir}/pkgconfig/tevent.pc

%if %{with python3}
%files -n python3-tevent
%{python3_sitearch}/tevent.py
%{python3_sitearch}/__pycache__/tevent.*
%{python3_sitearch}/_tevent.cpython*.so
%endif

%ldconfig_scriptlets

%changelog
* Mon Sep 22 2025 Lin Liu <Lin.Liu01@cloud.com> - 0.17.1-1
- CP-310101: Update with samba

* Tue Jan 21 2025 XenServer Rebuild <rebuild@xenserver.com> - 0.14.1-2
- CP-53310: XenServer 9 rebuild

* Mon Dec 11 2023 Lin Liu <lin.liu@citrix.com> - 0.14.1-1
- Update to 0.14.1 for samba

* Wed Jul 05 2023 Lin Liu <lin.liu@citrix.com> - 0.13.0-1
- First imported release

