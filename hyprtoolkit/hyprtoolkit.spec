%global commit fbdf9aece8eb87921912ec88f459ed6fb5f4c632

Name:           hyprtoolkit
Version:        0.8.0^4.git%{sub %{commit} 1 7}
Release:        %autorelease
Summary:        A modern C++ Wayland-native GUI toolkit

License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprtoolkit
Source:         %{url}/archive/%{commit}/%{name}-%{commit}.tar.gz
# IWindow::setFullscreen changes the window vtables under SONAME 8.
# Drop this patch when upstream assigns a new SONAME to this ABI.
Patch0:         snapshot-soname.patch
# Hyprgraphics now also exposes SPixelBuffer through the renderer headers.
Patch1:         qualify-screencopy-buffer.patch

# https://fedoraproject.org/wiki/Changes/EncourageI686LeafRemoval
ExcludeArch:    %{ix86}

BuildRequires:  cmake >= 3.27
BuildRequires:  cmake(hyprwayland-scanner) >= 0.4.0
BuildRequires:  gcc-c++
BuildRequires:  ninja-build

BuildRequires:  pkgconfig(absl_flat_hash_map)
BuildRequires:  pkgconfig(aquamarine) >= 0.15.0
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(hyprgraphics) >= 0.8.0
BuildRequires:  pkgconfig(hyprlang) >= 0.6.0
BuildRequires:  pkgconfig(hyprutils) >= 0.14.2
BuildRequires:  pkgconfig(iniparser)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(pango)
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(pixman-1)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(xkbcommon)

%description
%{summary}.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig(aquamarine) >= 0.15.0
Requires:       pkgconfig(cairo)
Requires:       pkgconfig(hyprgraphics) >= 0.8.0
Requires:       pkgconfig(hyprlang) >= 0.6.0
Requires:       pkgconfig(hyprutils) >= 0.14.2
Requires:       pkgconfig(pango)
Requires:       pkgconfig(pangocairo)

%description    devel
Development files for %{name}.

%prep
%autosetup -n %{name}-%{commit} -p1

%build
%cmake -GNinja \
    -DCMAKE_BUILD_TYPE=Release \
    -DBUILD_TESTING=OFF
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_libdir}/lib%{name}.so.*

%files devel
%{_includedir}/%{name}/
%{_libdir}/lib%{name}.so
%{_libdir}/pkgconfig/%{name}.pc

%changelog
%autochangelog
