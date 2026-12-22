#!/usr/bin/env python3
"""Apply a conservative Arabic brand overlay to a checked-out Termux source tree."""
from pathlib import Path
from collections import Counter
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
    <string name="bootstrap_error_not_primary_user_message">لا يمكن تشغيل ترمكس عربي إلا للمستخدم الأساسي. ملفات التشغيل مرتبطة بمسار $PREFIX ولا يمكن تثبيتها في مسار آخر: %1$s.</string>
    <string name="bootstrap_error_installed_on_portable_sd">لا يمكن تثبيت ترمكس عربي على بطاقة ذاكرة خارجية قابلة للإزالة. ملفات التشغيل مرتبطة بمسار $PREFIX ولا يمكن تثبيتها في مسار آخر: %1$s.</string>
    <string name="error_display_over_other_apps_permission_not_granted_to_start_terminal">يحتاج التطبيق إلى إذن الظهور فوق التطبيقات لبدء جلسات الطرفية من الخلفية على Android 10 أو أحدث.</string>
    <string name="error_termux_service_invalid_execution_command_runner">مشغّل تنفيذ الأوامر غير صالح لخدمة الطرفية: %1$s</string>
    <string name="error_termux_service_unsupported_execution_command_runner">مشغّل تنفيذ الأوامر غير مدعوم لخدمة الطرفية: %1$s</string>
    <string name="error_termux_service_unsupported_execution_command_shell_create_mode">وضع إنشاء الصدفة غير مدعوم: %1$s</string>
    <string name="error_termux_service_execution_command_shell_name_unset">لم يتم تحديد اسم الصدفة لوضع الإنشاء: %1$s</string>
    <string name="error_run_command_service_invalid_intent_action">إجراء Intent غير صالح لخدمة تنفيذ الأوامر: %1$s</string>
    <string name="error_run_command_service_invalid_execution_command_runner">مشغّل تنفيذ الأوامر غير صالح: %1$s</string>
    <string name="error_run_command_service_mandatory_extra_missing">بيانات إضافية مطلوبة غير موجودة: %1$s</string>
    <string name="error_run_command_service_api_help">راجع %1$s لمزيد من المعلومات حول استخدام RUN_COMMAND.</string>
    <string name="title_file_received">حفظ الملف في ~/downloads/</string>
    <string name="action_file_received_edit">تعديل</string>
    <string name="action_file_received_open_directory">فتح المجلد</string>
    <string name="error_termux_service_start_failed_general">تعذر تشغيل خدمة الطرفية. راجع سجل النظام لمعرفة سبب الخطأ.</string>
    <string name="error_termux_service_start_failed_bg">تعذر تشغيل خدمة الطرفية في الخلفية بسبب قيود Android.</string>
    <string name="termux_terminal_view_key_logging_enabled_off">لن يتضمن السجل تفاصيل ضغطات مفاتيح الطرفية. (افتراضي)</string>
    <string name="termux_terminal_view_key_logging_enabled_on">سيتضمن سجل النظام تفاصيل ضغطات مفاتيح الطرفية. قد يؤثر ذلك في الأداء؛ استخدمه للتشخيص فقط.</string>
    <string name="termux_plugin_error_notifications_enabled_off">إيقاف التنبيهات والإشعارات الخاصة بأخطاء الإضافات.</string>
    <string name="termux_plugin_error_notifications_enabled_on">إظهار التنبيهات والإشعارات الخاصة بأخطاء الإضافات. (افتراضي)</string>
    <string name="termux_crash_report_notifications_enabled_off">إيقاف إشعارات تقارير الأعطال.</string>
    <string name="termux_crash_report_notifications_enabled_on">إظهار إشعارات تقارير الأعطال. (افتراضي)</string>
    <string name="termux_soft_keyboard_enabled_off">سيتم إيقاف لوحة المفاتيح على الشاشة.</string>
    <string name="termux_soft_keyboard_enabled_on">سيتم تفعيل لوحة المفاتيح على الشاشة. (افتراضي)</string>
    <string name="termux_soft_keyboard_enabled_only_if_no_hardware_title">تفعيل لوحة المفاتيح عند عدم وجود لوحة فعلية فقط</string>
    <string name="termux_soft_keyboard_enabled_only_if_no_hardware_off">ستعمل لوحة المفاتيح على الشاشة حتى عند توصيل لوحة مفاتيح فعلية. (افتراضي)</string>
    <string name="termux_soft_keyboard_enabled_only_if_no_hardware_on">ستعمل لوحة المفاتيح على الشاشة فقط عند عدم توصيل لوحة مفاتيح فعلية.</string>
    <string name="termux_terminal_view_terminal_margin_adjustment_title">ضبط هوامش الطرفية</string>
    <string name="termux_terminal_view_terminal_margin_adjustment_off">سيتم إيقاف ضبط هوامش الطرفية.</string>
    <string name="termux_terminal_view_terminal_margin_adjustment_on">سيتم تفعيل ضبط الهوامش لمحاولة حل مشكلة تغطية لوحة المفاتيح لبعض أزرار الطرفية. أوقفه إذا تسبب في وميض الشاشة. (افتراضي)</string>
    <string name="termux_api_preferences_title">إعدادات Termux:API</string>
    <string name="termux_api_preferences_summary">إعدادات إضافة Termux:API</string>
    <string name="termux_float_preferences_title">إعدادات Termux:Float</string>
    <string name="termux_float_preferences_summary">إعدادات إضافة Termux:Float</string>
    <string name="termux_tasker_preferences_title">إعدادات Termux:Tasker</string>
    <string name="termux_tasker_preferences_summary">إعدادات إضافة Termux:Tasker</string>
    <string name="termux_widget_preferences_title">إعدادات Termux:Widget</string>
    <string name="termux_widget_preferences_summary">إعدادات إضافة Termux:Widget</string>
</resources>
""", encoding="utf-8")
# Validate the generated XML and ensure every translated key exists upstream.
try:
    overlay_root = ET.parse(ar / "strings.xml").getroot()
except ET.ParseError as exc:
    raise SystemExit(f"ملف الترجمة العربية غير صالح XML: {exc}")
upstream_keys = set(re.findall(r'<string\s+name="([^"]+)"', s))
overlay_names = [item.attrib.get("name") for item in overlay_root.findall("string")]
counts = Counter(overlay_names)
duplicates = sorted(key for key, count in counts.items() if count > 1)
if duplicates:
    raise SystemExit("مفاتيح ترجمة مكررة: " + ", ".join(duplicates))
overlay_keys = set(overlay_names)
unknown_keys = sorted(key for key in overlay_keys if key not in upstream_keys)
if unknown_keys:
    raise SystemExit("مفاتيح ترجمة غير موجودة في المصدر: " + ", ".join(unknown_keys))

# Keep Android format arguments compatible with the upstream resource.
upstream_strings = {
    match.group(1): match.group(2)
    for match in re.finditer(
        r'<string\s+name="([^"]+)"[^>]*>(.*?)</string>', s, re.DOTALL
    )
}
placeholder_pattern = re.compile(r"%(?!%)(?:[0-9]+\$)?[a-zA-Z]")
placeholder_errors = []
for item in overlay_root.findall("string"):
    key = item.attrib["name"]
    translated_value = "".join(item.itertext())
    source_value = upstream_strings.get(key, "")
    translated_args = Counter(placeholder_pattern.findall(translated_value))
    source_args = Counter(placeholder_pattern.findall(source_value))
    if translated_args != source_args:
        placeholder_errors.append(
            f"{key}: العربية={dict(translated_args)}، المصدر={dict(source_args)}"
        )
if placeholder_errors:
    raise SystemExit(
        "اختلاف معاملات التنسيق في الترجمات:\\n" + "\\n".join(placeholder_errors)
    )

print(f"تم التحقق من XML ومن {len(overlay_keys)} مفتاح ترجمة عربية دون تكرار.")
print("تم التحقق أيضًا من تطابق معاملات التنسيق مع المصدر الأصلي.")

# Translate resources owned by the shared UI and terminal selection modules too.
extra_overlays = {
    "termux-shared": """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="msg_directory_absolute_path">المسار المطلق لمجلد %1$s: "%2$s"</string>
    <string name="error_app_not_installed_or_disabled_warning">التطبيق %1$s (%2$s) غير مثبت أو معطّل.</string>
    <string name="error_get_package_context_failed_title">تعذر الحصول على سياق الحزمة</string>
    <string name="error_get_package_context_failed_message">تعذر الحصول على سياق الحزمة "%1$s". قد يكون التطبيق غير مثبت أو أن توقيع ملف APK الخاص به يختلف عن توقيع التطبيق الحالي.</string>
    <string name="error_get_package_context_failed_help_url_message">راجع %1$s لمزيد من التفاصيل.</string>
    <string name="error_get_component_state_failed">تعذر الحصول على حالة المكوّن %1$s/%2$s</string>
    <string name="error_enable_component_failed">تعذر تفعيل المكوّن %1$s/%2$s</string>
    <string name="error_disable_component_failed">تعذر إيقاف المكوّن %1$s/%2$s</string>
    <string name="message_sudo_please_grant_permissions">يرجى منح الأذونات المطلوبة.</string>
    <string name="error_failed_to_request_permissions">تعذر طلب الأذونات، رمز الطلب %1$d: %2$s</string>
    <string name="error_attempted_to_check_for_permissions_not_requested">محاولة التحقق من أذونات غير مطلوبة في ملف Manifest: %1$s</string>
    <string name="error_attempted_to_ask_for_permissions_not_requested">محاولة طلب أذونات غير مدرجة في ملف Manifest: %1$s</string>
    <string name="error_has_not_requested_legacy_external_storage">الحزمة "%1$s" تستهدف targetSdkVersion %2$d وتعمل على Android SDK %3$d، لكنها لم تفعّل requestLegacyExternalStorage في ملف Manifest.</string>
    <string name="msg_requires_dump_and_package_usage_stats_permissions">يتطلب إذني DUMP وPACKAGE_USAGE_STATS.</string>
    <string name="error_display_over_other_apps_permission_not_granted">يحتاج %1$s إلى إذن "الظهور فوق التطبيقات" لبدء الأنشطة والخدمات من الخلفية على Android 10 أو أحدث. امنح الإذن من إعدادات Android ← التطبيقات ← %1$s ← متقدم ← الظهور فوق التطبيقات. قد يختلف اسم الإذن حسب الجهاز.</string>
    <string name="error_allow_external_apps_ungranted">يتطلب %1$s ضبط الخاصية allow-external-apps على true في الملف %2$s.</string>
    <string name="title_report_text">نص التقرير</string>
    <string name="msg_report_truncated">**تم اختصار التقرير**\n\nالتقرير كبير جدًا لعرضه هنا. استخدم خيار "حفظ في ملف" من قائمة الخيارات (النقاط الثلاث أعلى اليمين)، ثم افتحه في تطبيق تحرير نصوص خارجي.\n\n##\n\n</string>
    <string name="title_share_with">مشاركة باستخدام</string>
    <string name="title_open_url_with">فتح الرابط باستخدام</string>
    <string name="msg_storage_permission_not_granted">لم يتم منح إذن الوصول إلى مساحة التخزين.</string>
    <string name="msg_file_saved_successfully">تم حفظ الملف %1$s بنجاح في "%2$s".</string>
    <string name="error_sending_sigkill_to_process">تم إرسال SIGKILL إلى العملية بناءً على طلب المستخدم أو لأن Android ينهي خدمة التنفيذ.</string>
    <string name="error_executable_unset">لم يتم تحديد الملف التنفيذي "%1$s" لأمر الصدفة.</string>
    <string name="error_execution_cancelled">تم إلغاء التنفيذ لأن خدمة التنفيذ يجري إيقافها.</string>
    <string name="error_failed_to_execute_termux_session_command">تعذر تنفيذ أمر جلسة ترمكس: "%1$s".</string>
    <string name="error_failed_to_execute_app_shell_command">تعذر تنفيذ أمر صدفة التطبيق: "%1$s".</string>
    <string name="error_exception_received_while_executing_termux_session_command">حدث استثناء أثناء تنفيذ أمر جلسة ترمكس "%1$s".\nالاستثناء: %2$s</string>
    <string name="error_exception_received_while_executing_app_shell_command">حدث استثناء أثناء تنفيذ أمر صدفة التطبيق "%1$s".\nالاستثناء: %2$s</string>
    <string name="msg_report_issue">إذا أردت الإبلاغ عن هذه المشكلة، فانسخ نصها من قائمة الخيارات (النقاط الثلاث أعلى اليمين)، ثم أرسل بلاغًا عبر أحد الروابط التالية.\n\nإذا كنت تبلغ عن تعطل تطبيق ترمكس، فاذكر ما كنت تفعله قبل حدوثه وكيفية إعادة المشكلة إن أمكن.\n\nانشر المشكلة في مستودع GitHub الخاص بالمكوّن المعني. قد تُغلق البلاغات التي تحتوي على لقطات شاشة بدل النص المنسوخ أو ملف التقرير تلقائيًا. يمكنك حذف معلومات الجهاز التي لا ترغب في مشاركتها.\n\nلا نقدم دعمًا لأدوات أو نصوص الاختراق. راجع %1$s/wiki/Hacking للتفاصيل.</string>
    <string name="msg_termux_app_required_by_app">يتطلب التطبيق %1$s وجود ترمكس عربي لتشغيل أوامر الطرفية.</string>
    <string name="error_termux_app_package_context_not_accessible">تعذر الوصول إلى سياق حزمة تطبيق ترمكس عربي.</string>
    <string name="error_termux_prefix_dir_path_not_accessible">تعذر على التطبيق %1$s الوصول إلى مجلد $PREFIX الخاص بترمكس عربي. قد يكون التطبيق %1$s غير مثبت أو لم تتم تهيئته، أو قد يختلف توقيع APK الخاص بالتطبيق %1$s عن توقيع التطبيق الآخر. كما قد يكون مجلد $PREFIX في المسار "/data/data/com.termux/files/usr" غير موجود أو لا يملك أذونات القراءة والكتابة والتنفيذ.</string>
    <string name="action_yes">نعم</string>
    <string name="action_no">لا</string>
    <string name="action_copy">نسخ</string>
    <string name="action_share">مشاركة</string>
    <string name="action_cancel">إلغاء</string>
    <string name="action_save_to_file">حفظ في ملف</string>
    <string name="msg_storage_permission_granted_on_request">منح المستخدم إذن التخزين عند الطلب.</string>
    <string name="msg_storage_permission_not_granted_on_request">لم يمنح المستخدم إذن التخزين عند الطلب.</string>
    <string name="action_enable_launcher_icon">تفعيل أيقونة التطبيق</string>
    <string name="action_disable_launcher_icon">إيقاف أيقونة التطبيق</string>
    <string name="msg_enabling_launcher_icon">جارٍ تفعيل أيقونة تشغيل التطبيق %1$s</string>
    <string name="msg_disabling_launcher_icon">جارٍ إيقاف أيقونة تشغيل التطبيق %1$s</string>
    <string name="setting_launcher_icon_title">أيقونة التطبيق مفعّلة</string>
    <string name="setting_launcher_icon_enabled_off">سيتم إيقاف أيقونة التطبيق.</string>
    <string name="setting_launcher_icon_enabled_on">سيتم تفعيل أيقونة التطبيق. (افتراضي)</string>
    <string name="log_level_title">مستوى السجل</string>
    <string name="log_level_off">إيقاف</string>
    <string name="log_level_normal">عادي</string>
    <string name="log_level_debug">تصحيح الأخطاء</string>
    <string name="log_level_verbose">تفصيلي</string>
    <string name="log_level_unknown">غير معروف</string>
    <string name="log_level_value">تم ضبط مستوى سجل النظام على "%1$s".</string>
</resources>
""",
    "terminal-view": """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="paste_text">لصق</string>
    <string name="copy_text">نسخ</string>
    <string name="text_selection_more">المزيد…</string>
</resources>
"""
}

for module, xml_content in extra_overlays.items():
    source_file = root / module / "src/main/res/values/strings.xml"
    if not source_file.is_file():
        raise SystemExit(f"لم يتم العثور على موارد المصدر للوحدة: {module}")
    overlay_dir = root / module / "src/main/res/values-ar"
    overlay_dir.mkdir(parents=True, exist_ok=True)
    overlay_file = overlay_dir / "strings.xml"
    overlay_file.write_text(xml_content, encoding="utf-8")
    try:
        module_overlay = ET.parse(overlay_file).getroot()
    except ET.ParseError as exc:
        raise SystemExit(f"ملف الترجمة العربية للوحدة {module} غير صالح XML: {exc}")
    source_text = source_file.read_text(encoding="utf-8")
    source_map = {
        match.group(1): match.group(2)
        for match in re.finditer(
            r'<string\s+name="([^"]+)"[^>]*>(.*?)</string>', source_text, re.DOTALL
        )
    }
    module_names = [item.attrib.get("name") for item in module_overlay.findall("string")]
    module_counts = Counter(module_names)
    module_duplicates = sorted(key for key, count in module_counts.items() if count > 1)
    if module_duplicates:
        raise SystemExit(f"مفاتيح مكررة في {module}: " + ", ".join(module_duplicates))
    module_unknown = sorted(key for key in module_names if key not in source_map)
    if module_unknown:
        raise SystemExit(f"مفاتيح غير موجودة في مصدر {module}: " + ", ".join(module_unknown))
    module_placeholder_errors = []
    for item in module_overlay.findall("string"):
        key = item.attrib["name"]
        translated_value = "".join(item.itertext())
        source_value = source_map.get(key, "")
        if Counter(placeholder_pattern.findall(translated_value)) != Counter(placeholder_pattern.findall(source_value)):
            module_placeholder_errors.append(key)
    if module_placeholder_errors:
        raise SystemExit(
            f"اختلاف معاملات التنسيق في {module}: " + ", ".join(module_placeholder_errors)
        )
    print(f"تم التحقق من {len(module_names)} ترجمة عربية في الوحدة {module} دون أخطاء.")

print("تم تطبيق اسم التطبيق وترجمة مجموعة من الأوامر الأساسية.")
print("بقية النصوص غير المترجمة ستظهر بلغة المصدر حتى تكتمل ترجمتها.")
