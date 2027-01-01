%global commit 5f9dbf00cb23d17385a509cdd257ffca47a3132c
%global upstream_version 0.1.0

Name:           hyprtoolkit-lua
Version:        %{upstream_version}^35.git%{sub %{commit} 1 7}
Release:        %autorelease -b3
Summary:        Lua bindings and script runner for Hyprtoolkit

License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprtoolkit-lua
Source:         %{url}/archive/%{commit}/%{name}-%{commit}.tar.gz

ExcludeArch:    %{ix86}

BuildRequires:  cmake >= 4.3
BuildRequires:  gcc-c++
BuildRequires:  lua
BuildRequires:  ninja-build
# Textbox editing and window fullscreen bindings use the 0.9 API.
BuildRequires:  pkgconfig(hyprtoolkit) >= 0.9.0
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(lua) >= 5.5
BuildRequires:  pkgconfig(lua) < 5.6

Requires:       lua(abi) = 5.5

%description
Lua bindings for building Hyprtoolkit interfaces, with a loadable Lua module,
a standalone script runner, and a shared library for embedding the bindings.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers and pkg-config metadata for applications that embed the Lua bindings.

%prep
%autosetup -n %{name}-%{commit} -p1
# Fedora provides the active ABI as lua.pc.
sed -i 's/lua5\.5$/lua >= 5.5, lua < 5.6/' %{name}.pc.in

%build
%cmake -GNinja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_SKIP_INSTALL_RPATH=ON \
    -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install

%check
%ctest
PKG_CONFIG_PATH=%{buildroot}%{_libdir}/pkgconfig pkg-config --exact-version=%{upstream_version} %{name}

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%{_libdir}/lib%{name}.so.*
%{_libdir}/lua/5.5/hyprtoolkit.so

%files devel
%{_includedir}/%{name}/
%{_libdir}/lib%{name}.so
%{_libdir}/pkgconfig/%{name}.pc

%changelog
%autochangelog
