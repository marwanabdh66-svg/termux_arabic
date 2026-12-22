#!/usr/bin/env python3
"""Apply a conservative Arabic brand overlay to a checked-out Termux source tree."""
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
gradle = root / "app/build.gradle"
strings = root / "app/src/main/res/values/strings.xml"
if not gradle.is_file() or not strings.is_file():
    raise SystemExit("لم يتم العثور على مصدر Termux المتوقع؛ أوقفنا التعديل بأمان.")

g = gradle.read_text(encoding="utf-8")
old = 'manifestPlaceholders.TERMUX_APP_NAME = "Termux"'
new = 'manifestPlaceholders.TERMUX_APP_NAME = "ترمكس عربي"'
if old not in g:
    raise SystemExit("لم يتم العثور على سطر اسم التطبيق المتوقع في app/build.gradle.")
gradle.write_text(g.replace(old, new, 1), encoding="utf-8")

s = strings.read_text(encoding="utf-8")
old_entity = '<!ENTITY TERMUX_APP_NAME "Termux">'
new_entity = '<!ENTITY TERMUX_APP_NAME "ترمكس عربي">'
if old_entity not in s:
    raise SystemExit("لم يتم العثور على كيان اسم التطبيق المتوقع في strings.xml.")
strings.write_text(s.replace(old_entity, new_entity, 1), encoding="utf-8")

# Add a small Arabic resource overlay for high-visibility actions. Android falls
# back to the upstream default strings for every untranslated key.
ar = root / "app/src/main/res/values-ar"
ar.mkdir(parents=True, exist_ok=True)
(ar / "strings.xml").write_text("""<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="application_name">ترمكس عربي</string>
    <string name="action_new_session">جلسة جديدة</string>
    <string name="action_new_session_failsafe">وضع الإنقاذ</string>
    <string name="action_toggle_soft_keyboard">لوحة المفاتيح</string>
    <string name="action_select_url">تحديد رابط</string>
    <string name="action_share_transcript">مشاركة سجل الطرفية</string>
    <string name="action_share_selected_text">مشاركة النص المحدد</string>
    <string name="action_reset_terminal">إعادة ضبط</string>
    <string name="action_kill_process">إنهاء العملية (%d)</string>
    <string name="action_style_terminal">المظهر</string>
    <string name="action_toggle_keep_screen_on">إبقاء الشاشة قيد التشغيل</string>
    <string name="action_open_help">المساعدة</string>
    <string name="action_open_settings">الإعدادات</string>
    <string name="action_report_issue">الإبلاغ عن مشكلة</string>
    <string name="notification_action_exit">خروج</string>
    <string name="notification_action_wake_lock">منع السكون</string>
    <string name="notification_action_wake_unlock">السماح بالسكون</string>
    <string name="title_activity_termux_settings">إعدادات ترمكس عربي</string>
</resources>
""", encoding="utf-8")
print("تم تطبيق اسم التطبيق وترجمة مجموعة من الأوامر الأساسية.")
print("بقية النصوص غير المترجمة ستظهر بلغة المصدر حتى تكتمل ترجمتها.")
