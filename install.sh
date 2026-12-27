#!/bin/sh
# Installs brex, a Rex client for Linux: sh install.sh
#
# BREX_VERSION       release tag to install (default: the latest release)
# BREX_PREFIX        where it goes (default: ~/.local)
# BREX_DOWNLOAD_URL  directory holding the release's files (default: GitHub)
#
# The GitHub CLI does the download when it is logged in, so this also works while the repository
# is private. Otherwise curl does.
#
# Everything runs from main, called on the last line, so a truncated download of this script does
# nothing.
set -eu

repo=vieitesss/brex
archive=brex_linux_x86_64.tar.gz

fail() {
    echo "brex install: $*" >&2
    exit 1
}

check_machine() {
    [ "$(uname -s)" = Linux ] || fail "brex runs on Linux only"
    [ "$(uname -m)" = x86_64 ] || fail "brex ships for x86_64 only, and this is $(uname -m)"
}

download() { # DIRECTORY
    if [ -n "${BREX_DOWNLOAD_URL:-}" ]; then
        fetch "$BREX_DOWNLOAD_URL" "$1"
    elif command -v gh >/dev/null 2>&1 && gh auth status --hostname github.com >/dev/null 2>&1; then
        # Without a tag, gh takes the latest release.
        gh release download ${BREX_VERSION:+"$BREX_VERSION"} --repo "$repo" --dir "$1" \
            --pattern "$archive" --pattern checksums.txt || fail "the download failed"
    elif [ -n "${BREX_VERSION:-}" ]; then
        fetch "https://github.com/$repo/releases/download/$BREX_VERSION" "$1"
    else
        fetch "https://github.com/$repo/releases/latest/download" "$1"
    fi
}

fetch() { # URL DIRECTORY
    command -v curl >/dev/null 2>&1 || fail "it needs curl, or the GitHub CLI logged in"
    for file in "$archive" checksums.txt; do
        curl -fsSL "$1/$file" -o "$2/$file" || fail "can't download $1/$file"
    done
}

verify() { # DIRECTORY
    want=$(awk -v file="$archive" '$2 == file { print $1 }' "$1/checksums.txt")
    [ -n "$want" ] || fail "checksums.txt doesn't list $archive"
    got=$(sha256sum "$1/$archive" | cut -d' ' -f1)
    [ "$got" = "$want" ] || fail "the checksum of $archive doesn't match"
}

# Launchers may not have PREFIX/bin on their PATH, so the desktop entry names the whole path.
write_desktop_entry() { # SOURCE PREFIX
    entry=$2/share/applications/brex.desktop
    mkdir -p "$2/share/applications"
    while IFS= read -r line; do
        case $line in
        Exec=*) printf 'Exec="%s"\n' "$2/bin/brex" ;;
        *) printf '%s\n' "$line" ;;
        esac
    done <"$1/share/applications/brex.desktop" >"$entry.new"
    mv -f "$entry.new" "$entry"
}

# Each file goes in under another name and is then renamed, so a brex that is running keeps its own.
put() { # SOURCE TARGET MODE
    mkdir -p "$(dirname "$2")"
    cp "$1" "$2.new"
    chmod "$3" "$2.new"
    mv -f "$2.new" "$2"
}

install_files() { # SOURCE PREFIX
    put "$1/lib/brex/libwgpu_native.so" "$2/lib/brex/libwgpu_native.so" 755
    put "$1/lib/brex/brex" "$2/lib/brex/brex" 755

    mkdir -p "$2/bin" "$2/share/licenses"
    ln -sfn ../lib/brex/brex "$2/bin/brex"
    cp -R "$1/share/licenses/brex" "$2/share/licenses/"

    icon=share/icons/hicolor/scalable/apps/brex.svg
    if [ -f "$1/$icon" ]; then put "$1/$icon" "$2/$icon" 644; fi
    write_desktop_entry "$1" "$2"
}

main() {
    check_machine
    prefix=${BREX_PREFIX:-$HOME/.local}
    case $prefix in
    /*) ;;
    *) fail "BREX_PREFIX must be a whole path, not '$prefix'" ;;
    esac

    tmp=$(mktemp -d)
    trap 'rm -rf "$tmp"' EXIT
    trap 'exit 130' INT
    trap 'exit 143' TERM

    download "$tmp"
    verify "$tmp"
    tar -xzf "$tmp/$archive" -C "$tmp"

    # Before touching what is installed, so a missing library doesn't replace a brex that works.
    version=$("$tmp/brex/bin/brex" --version) || fail "brex doesn't start here; see the requirements in the README"
    install_files "$tmp/brex" "$prefix"

    echo "installed $version in $prefix"
    case ":$PATH:" in
    *":$prefix/bin:"*) ;;
    *) echo "note: $prefix/bin isn't on your PATH; the app launcher doesn't need it" ;;
    esac
}

main "$@"
