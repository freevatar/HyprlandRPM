%global commit 71f36adbbc6a7bde43b662d0db268f06ed5b14bf
%global upstream_version 0.1.0

%if 0%{?fedora} && 0%{?fedora} < 45
%global lua_min_version 5.4
%global lua_next_version 5.5
%else
%global lua_min_version 5.5
%global lua_next_version 5.6
%endif

Name:           hyprtoolkit-lua
Version:        %{upstream_version}^2.git%{sub %{commit} 1 7}
Release:        %autorelease -b2
Summary:        Lua bindings and script runner for Hyprtoolkit

License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprtoolkit-lua
Source:         %{url}/archive/%{commit}/%{name}-%{commit}.tar.gz

ExcludeArch:    %{ix86}

BuildRequires:  cmake >= 4.3
BuildRequires:  gcc-c++
BuildRequires:  lua
BuildRequires:  ninja-build
BuildRequires:  pkgconfig(hyprtoolkit) >= 0.8.0
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(lua) >= %{lua_min_version}
BuildRequires:  pkgconfig(lua) < %{lua_next_version}

Requires:       lua(abi) = %{lua_min_version}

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
# Select the system Lua ABI in the CMake library and interpreter checks.
sed -i 's/Lua 5\.5/Lua %{lua_min_version}/g' CMakeLists.txt %{name}.pc.in
# Fedora provides the active ABI as lua.pc.
sed -i 's/lua5\.5$/lua >= %{lua_min_version}, lua < %{lua_next_version}/' %{name}.pc.in

%build
%cmake -GNinja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_SKIP_INSTALL_RPATH=ON \
    -DBUILD_TESTING=ON \
    -DLUA_EXECUTABLE=%{_bindir}/lua \
    -DHYPRTOOLKIT_LUA_INSTALL_CMOD_DIR=%{_libdir}/lua/%{lua_min_version}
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
%{_libdir}/lua/%{lua_min_version}/hyprtoolkit.so

%files devel
%{_includedir}/%{name}/
%{_libdir}/lib%{name}.so
%{_libdir}/pkgconfig/%{name}.pc

%changelog
%autochangelog
