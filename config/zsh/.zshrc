# ------------------------------------------------------------------------------
# Functions
# ------------------------------------------------------------------------------

# Remove macOS metadata (__MACOSX folders, .DS_Store files) from a zip archive.
# Usage: clean_zip archive.zip
clean_zip() {
    if [[ -z "$1" ]]; then
        print -P "%F{red}Lütfen bir zip dosyası belirtin.%f"
        return 1
    fi

    local zipfile="$1"

    if [[ ! -f "$zipfile" ]]; then
        print -P "%F{red}Dosya bulunamadı: $zipfile%f"
        return 1
    fi

    print -P "%F{blue}Temizleniyor: $zipfile%f"

    local listing macosx dsstore
    listing=$(unzip -Z1 "$zipfile")
    macosx=$(grep -c '^__MACOSX/' <<< "$listing")
    dsstore=$(grep -c '\(^\|/\)\.DS_Store$' <<< "$listing")

    if (( macosx > 0 )); then
        zip -dq "$zipfile" "__MACOSX/*"
        print -P "%F{green}__MACOSX klasörleri silindi.%f"
    fi

    if (( dsstore > 0 )); then
        # The first pattern matches the archive root, the second every subfolder.
        zip -dq "$zipfile" ".DS_Store" "*/.DS_Store" 2>/dev/null
        print -P "%F{green}.DS_Store dosyaları silindi.%f"
    fi

    if (( macosx == 0 && dsstore == 0 )); then
        print -P "%F{yellow}Silinecek hiçbir dosya bulunamadı.%f"
    fi
}

# ------------------------------------------------------------------------------
# Laravel Herd (these lines are written by Herd; keep them as they are)
# ------------------------------------------------------------------------------

# Herd CLI Tool
export PATH="/Users/tedem/Library/Application Support/Herd/bin/":$PATH

# Herd PHP INI Scan Directories
export HERD_PHP_74_INI_SCAN_DIR="/Users/tedem/Library/Application Support/Herd/config/php/74/"
export HERD_PHP_80_INI_SCAN_DIR="/Users/tedem/Library/Application Support/Herd/config/php/80/"
export HERD_PHP_81_INI_SCAN_DIR="/Users/tedem/Library/Application Support/Herd/config/php/81/"
export HERD_PHP_82_INI_SCAN_DIR="/Users/tedem/Library/Application Support/Herd/config/php/82/"
export HERD_PHP_83_INI_SCAN_DIR="/Users/tedem/Library/Application Support/Herd/config/php/83/"
export HERD_PHP_84_INI_SCAN_DIR="/Users/tedem/Library/Application Support/Herd/config/php/84/"
export HERD_PHP_85_INI_SCAN_DIR="/Users/tedem/Library/Application Support/Herd/config/php/85/"
export HERD_PHP_86_INI_SCAN_DIR="/Users/tedem/Library/Application Support/Herd/config/php/86/"
