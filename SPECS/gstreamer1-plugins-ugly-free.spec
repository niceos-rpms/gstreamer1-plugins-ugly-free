%global majorminor 1.0
%bcond_with     32bit


Name:           gstreamer1-plugins-ugly-free
Version:        1.28.0
Release:        1%{?dist}
Summary:        GStreamer streaming media framework "ugly" plugins
Summary(ru):    Плагины «ugly» для мультимедийного фреймворка GStreamer

License:        LGPL-2.0-or-later AND LGPL-2.1-or-later AND CC0-1.0
URL:            http://gstreamer.freedesktop.org/
Source0:        https://gstreamer.freedesktop.org/src/gst-plugins-ugly/gst-plugins-ugly-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  check
BuildRequires:  gcc
BuildRequires:  gettext-devel
BuildRequires:  liba52-devel
BuildRequires:  libcdio-devel
BuildRequires:  libdvdread-devel
BuildRequires:  libmpeg2-devel
BuildRequires:  meson >= 0.48.0
BuildRequires:  pkgconfig
BuildRequires:  gstreamer1-devel >= %{version}
BuildRequires:  gstreamer1-plugins-base-devel >= %{version}

# RU: Когда asfdemux, dvdlpcmdec, dvdsub и realmedia были перенесены сюда.
# EN: When asfdemux, dvdlpcmdec, dvdsub and realmedia were moved here.
Conflicts:      gstreamer1-plugins-ugly < 1.22.7-2

%description
GStreamer is a streaming media framework, based on graphs of elements which operate on media data.

This package contains plug-ins whose license is not fully compatible with LGPL.

%description -l ru
GStreamer — мультимедийный фреймворк для потоковой обработки, основанный на графах элементов, которые обрабатывают медиаданные.

Пакет содержит плагины, лицензии которых не полностью совместимы с LGPL.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -n gst-plugins-ugly-%{version}

%build
# RU: libsidplay удалён как устаревший.
# EN: libsidplay was removed as obsolete.
%meson \
    -Dpackage-name="NiceOS GStreamer-plugins-ugly package" \
    -Dpackage-origin="https://niceos.ru" \
    -Ddoc=disabled \
    -Dsidplay=disabled \
    -Dx264=disabled \
    -Dgpl=enabled
%meson_build

%if %{with 32bit}
%meson32 \
    -Dpackage-name="NiceOS GStreamer-plugins-ugly package" \
    -Dpackage-origin="https://niceos.ru" \
    -Ddoc=disabled \
    -Dsidplay=disabled \
    -Dx264=disabled \
    -Dgpl=enabled
%meson32_build
%endif

%install
%meson_install
%if %{with 32bit}
%meson32_install
%endif

# RU: Регистрируем AppStream-компонент, чтобы пакет был виден в центре приложений.
# EN: Register an AppStream component so the package is visible in software centers.
install -d %{buildroot}%{_metainfodir}
cat > %{buildroot}%{_metainfodir}/gstreamer-ugly-free.metainfo.xml <<'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<!-- Copyright 2013 Richard Hughes <richard@hughsie.com> -->
<component type="codec">
  <id>gstreamer-ugly-free</id>
  <metadata_license>CC0-1.0</metadata_license>
  <name>GStreamer Multimedia Codecs - Extra</name>
  <summary>Multimedia playback for CD, DVD, and MP3</summary>
  <description>
    <p>
      This addon includes several additional codecs that have good quality and
      correct functionality, but whose license is not fully compatible with LGPL.
    </p>
    <p>
      These codecs can be used to encode and decode media files where the
      format is not patent encumbered.
    </p>
    <p>
      A codec decodes audio and video for for playback or editing and is also
      used for transmission or storage.
      Different codecs are used in video-conferencing, streaming media and
      video editing applications.
    </p>
  </description>
  <keywords>
    <keyword>CD</keyword>
    <keyword>DVD</keyword>
    <keyword>MP3</keyword>
  </keywords>
  <url type="homepage">http://gstreamer.freedesktop.org/</url>
  <url type="bugtracker">https://bugzilla.gnome.org/enter_bug.cgi?product=GStreamer</url>
  <url type="help">http://gstreamer.freedesktop.org/documentation/</url>
  <url type="donation">http://www.gnome.org/friends/</url>
  <update_contact><!-- upstream-contact_at_email.com --></update_contact>
</component>
EOF

%find_lang gst-plugins-ugly-%{majorminor}

# RU: Удаляем la-файлы.
# EN: Remove .la files.
find %{buildroot} -name '*.la' -delete

%files -f gst-plugins-ugly-%{majorminor}.lang
%license COPYING
%doc NEWS README.md README.static-linking RELEASE
%{_metainfodir}/*.metainfo.xml

# RU: Плагины без внешних зависимостей.
# EN: Plugins without external dependencies.
%{_libdir}/gstreamer-%{majorminor}/libgstasf.so
%{_libdir}/gstreamer-%{majorminor}/libgstdvdlpcmdec.so
%{_libdir}/gstreamer-%{majorminor}/libgstdvdsub.so
%{_libdir}/gstreamer-%{majorminor}/libgstrealmedia.so

# RU: Плагины с внешними зависимостями.
# EN: Plugins with external dependencies.
%{_libdir}/gstreamer-%{majorminor}/libgsta52dec.so
%{_libdir}/gstreamer-%{majorminor}/libgstcdio.so
%{_libdir}/gstreamer-%{majorminor}/libgstdvdread.so
%{_libdir}/gstreamer-%{majorminor}/libgstmpeg2dec.so

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Sat Jan 31 2026 NiceOS Team <niceos@ncsgp.ru> - 1.28.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
