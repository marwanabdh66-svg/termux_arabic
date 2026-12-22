#!/usr/bin/env python3
"""Apply a conservative Arabic brand overlay to a checked-out Termux source tree."""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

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

# Enable Android RTL layouts; terminal command output remains naturally LTR.
manifest = root / "app/src/main/AndroidManifest.xml"
m = manifest.read_text(encoding="utf-8")
if 'android:supportsRtl="false"' in m:
    m = m.replace('android:supportsRtl="false"', 'android:supportsRtl="true"', 1)
elif 'android:supportsRtl="true"' not in m:
    raise SystemExit("تعذر التحقق من إعداد RTL في AndroidManifest.xml.")
manifest.write_text(m, encoding="utf-8")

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
    <string name="shared_user_label">مستخدم ترمكس عربي</string>
    <string name="permission_run_command_label">تنفيذ الأوامر في بيئة ترمكس عربي</string>
    <string name="permission_run_command_description">تنفيذ الأوامر والوصول إلى الملفات داخل بيئة ترمكس عربي</string>
    <string name="bootstrap_installer_body">جارٍ تثبيت حزم التشغيل الأساسية…</string>
    <string name="bootstrap_error_title">تعذر تثبيت بيئة التشغيل</string>
    <string name="bootstrap_error_body">تعذر تثبيت حزم التشغيل الأساسية.</string>
    <string name="bootstrap_error_abort">إلغاء</string>
    <string name="bootstrap_error_try_again">إعادة المحاولة</string>
    <string name="title_max_terminals_reached">تم بلوغ الحد الأقصى للجلسات</string>
    <string name="msg_max_terminals_reached">أغلق جلسة موجودة قبل إنشاء جلسة جديدة.</string>
    <string name="title_rename_session">تغيير اسم الجلسة</string>
    <string name="action_rename_session_confirm">حفظ</string>
    <string name="title_create_named_session">إنشاء جلسة باسم</string>
    <string name="action_create_named_session_confirm">إنشاء</string>
    <string name="msg_enabling_terminal_toolbar">جارٍ تفعيل شريط أدوات الطرفية</string>
    <string name="msg_disabling_terminal_toolbar">جارٍ إيقاف شريط أدوات الطرفية</string>
    <string name="title_select_url_dialog">اضغط على الرابط لنسخه أو اضغط مطولاً لفتحه</string>
    <string name="title_select_url_none_found">لم يتم العثور على رابط في الطرفية.</string>
    <string name="msg_select_url_copied_to_clipboard">تم نسخ الرابط</string>
    <string name="title_share_transcript">سجل الطرفية</string>
    <string name="title_share_transcript_with">إرسال السجل إلى:</string>
    <string name="title_share_selected_text">النص المحدد</string>
    <string name="title_share_selected_text_with">إرسال النص المحدد إلى:</string>
    <string name="action_autofill_username">تعبئة اسم المستخدم تلقائياً</string>
    <string name="action_autofill_password">تعبئة كلمة المرور تلقائياً</string>
    <string name="msg_terminal_reset">تمت إعادة ضبط الطرفية</string>
    <string name="title_confirm_kill_process">هل تريد إنهاء هذه الجلسة؟</string>
    <string name="msg_generating_report">جارٍ إنشاء التقرير</string>
    <string name="msg_add_termux_debug_info">هل تريد إضافة معلومات تشخيص ترمكس إلى التقرير؟</string>
    <string name="error_styling_not_installed">إضافة المظهر غير مثبتة.</string>
    <string name="action_styling_install">تثبيت</string>
    <string name="termux_preferences_title">ترمكس عربي</string>
    <string name="termux_preferences_summary">إعدادات تطبيق ترمكس عربي</string>
    <string name="termux_debugging_preferences_title">تصحيح الأخطاء</string>
    <string name="termux_debugging_preferences_summary">إعدادات تشخيص التطبيق</string>
    <string name="termux_logging_header">السجلات</string>
    <string name="termux_log_level_title">مستوى التسجيل</string>
    <string name="termux_terminal_view_key_logging_enabled_title">تسجيل ضغطات مفاتيح الطرفية</string>
    <string name="termux_plugin_error_notifications_enabled_title">إشعارات أخطاء الإضافات</string>
    <string name="termux_crash_report_notifications_enabled_title">إشعارات تقارير الأعطال</string>
    <string name="termux_terminal_io_preferences_title">إدخال وإخراج الطرفية</string>
    <string name="termux_terminal_io_preferences_summary">إعدادات إدخال وإخراج الطرفية</string>
    <string name="termux_keyboard_header">لوحة المفاتيح</string>
    <string name="termux_soft_keyboard_enabled_title">تفعيل لوحة المفاتيح</string>
    <string name="termux_terminal_view_preferences_title">عرض الطرفية</string>
    <string name="termux_terminal_view_preferences_summary">إعدادات عرض الطرفية</string>
    <string name="termux_terminal_view_view_header">العرض</string>
    <string name="about_preference_title">حول التطبيق</string>
    <string name="donate_preference_title">دعم المشروع</string>
</resources>
""", encoding="utf-8")
# Validate the generated XML and ensure every translated key exists upstream.
try:
    overlay_root = ET.parse(ar / "strings.xml").getroot()
except ET.ParseError as exc:
    raise SystemExit(f"ملف الترجمة العربية غير صالح XML: {exc}")
upstream_keys = set(re.findall(r'<string\s+name="([^"]+)"', s))
overlay_keys = {item.attrib.get("name") for item in overlay_root.findall("string")}
unknown_keys = sorted(key for key in overlay_keys if key not in upstream_keys)
if unknown_keys:
    raise SystemExit("مفاتيح ترجمة غير موجودة في المصدر: " + ", ".join(unknown_keys))
print(f"تم التحقق من XML ومن {len(overlay_keys)} مفتاح ترجمة عربية.")
print("تم تطبيق اسم التطبيق وترجمة مجموعة من الأوامر الأساسية.")
print("بقية النصوص غير المترجمة ستظهر بلغة المصدر حتى تكتمل ترجمتها.")
