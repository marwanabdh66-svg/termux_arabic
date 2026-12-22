#!/usr/bin/env bash
set -Eeuo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SOURCE_DIR="${ROOT_DIR}/upstream/termux-app"
UPSTREAM_URL="https://github.com/termux/termux-app.git"

for command_name in git bash; do
  if ! command -v "$command_name" >/dev/null 2>&1; then
    printf 'الأداة المطلوبة غير مثبتة: %s\n' "$command_name" >&2
    exit 1
  fi
done

mkdir -p "${ROOT_DIR}/upstream"

if [ -d "${SOURCE_DIR}/.git" ]; then
  printf 'تحديث مصدر Termux الرسمي...\n'
  git -C "$SOURCE_DIR" fetch --depth=1 origin
  git -C "$SOURCE_DIR" checkout FETCH_HEAD
else
  printf 'تنزيل مصدر Termux الرسمي...\n'
  git clone --depth=1 "$UPSTREAM_URL" "$SOURCE_DIR"
fi

printf '\nتم تجهيز المصدر في: %s\n' "$SOURCE_DIR"
printf 'الإصدار/الالتزام: '
git -C "$SOURCE_DIR" rev-parse --short HEAD
printf '\nتنبيه: هذه الخطوة تجلب المصدر فقط ولا تنتج APK ولا تغيّر هوية التطبيق.\n'
printf 'لا تغيّر applicationId أو TERMUX_PACKAGE_NAME قبل تجهيز bootstrap متوافق.\n'
