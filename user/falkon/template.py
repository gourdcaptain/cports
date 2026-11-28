pkgname = "falkon"
pkgver = "26.11.90"
pkgrel = 0
build_style = "cmake"
configure_args = ["-DBUILD_PYTHON_SUPPORT=OFF"]
make_check_env = {"QT_QPA_PLATFORM": "offscreen"}
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "gettext",
    "ninja",
]
makedepends = [
    "karchive-devel",
    "kcoreaddons-devel",
    "kcrash-devel",
    "ki18n-devel",
    "kio-devel",
    "kjobwidgets-devel",
    "kwallet-devel",
    "openssl3-devel",
    "purpose-devel",
    "qt6-qtbase-devel",
    "qt6-qtbase-private-devel",
    "qt6-qttools-devel",
    "qt6-qtwebengine-devel",
]
pkgdesc = "KDE web browser using QTWebEngine"
license = "GPL-3.0-only"
url = "https://www.falkon.org"
source = f"https://invent.kde.org/network/falkon/-/archive/v{pkgver}/falkon-v{pkgver}.tar.gz"
sha256 = "5be21b8269188b69ffd19922153c4b39f86eb79ae38253e60faece683e923e79"
