"""مولّد تلقائياً — مكتبة mozdevice لـ APL.

مكتبة mozdevice للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mozdevice، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOZDEVICE_FUNCS = {
    "موزديفيك_ادب_ADB_بروسيس": "mozdevice.adb.ADBProcess",
    "موزديفيك_ادب_ADB_بروسيس_خطأ": "mozdevice.adb.ADBProcessError",
    "موزديفيك_ادب_ADB_خطأ": "mozdevice.adb.ADBError",
    "موزديفيك_ادب_ADB_ديفيك": "mozdevice.adb.ADBDevice",
    "موزديفيك_ادب_ADB_ديفيك_أضف_تشانج_ديفيك_سيتينجس": "mozdevice.adb.ADBDevice.add_change_device_settings",
    "موزديفيك_ادب_ADB_ديفيك_أضف_موك_لوكاتيون": "mozdevice.adb.ADBDevice.add_mock_location",
    "موزديفيك_ادب_ADB_ديفيك_إنشاء_سوكيت_كونيكتيون": "mozdevice.adb.ADBDevice.create_socket_connection",
    "موزديفيك_ادب_ADB_ديفيك_إيقاف_ابليكاتيون": "mozdevice.adb.ADBDevice.stop_application",
    "موزديفيك_ادب_ADB_ديفيك_احذف_ريفيرسيس": "mozdevice.adb.ADBDevice.remove_reverses",
    "موزديفيك_ادب_ADB_ديفيك_احذف_سوكيت_كونيكتيونس": "mozdevice.adb.ADBDevice.remove_socket_connections",
    "موزديفيك_ادب_ADB_ديفيك_احذف_فورواردس": "mozdevice.adb.ADBDevice.remove_forwards",
    "موزديفيك_ادب_ADB_ديفيك_اعكس": "mozdevice.adb.ADBDevice.reverse",
    "موزديفيك_ادب_ADB_ديفيك_امسح_لوجكات": "mozdevice.adb.ADBDevice.clear_logcat",
    "موزديفيك_ادب_ADB_ديفيك_باتش_يكسيكوت": "mozdevice.adb.ADBDevice.batch_execute",
    "موزديفيك_ادب_ADB_ديفيك_بروسيس_يكسيست": "mozdevice.adb.ADBDevice.process_exist",
    "موزديفيك_ادب_ADB_ديفيك_بكيل": "mozdevice.adb.ADBDevice.pkill",
    "موزديفيك_ادب_ADB_ديفيك_بوش": "mozdevice.adb.ADBDevice.push",
    "موزديفيك_ادب_ADB_ديفيك_بول": "mozdevice.adb.ADBDevice.pull",
    "موزديفيك_ادب_ADB_ديفيك_بول_كوف": "mozdevice.adb.ADBDevice.pull_ccov",
    "موزديفيك_ادب_ADB_ديفيك_بوير_عند": "mozdevice.adb.ADBDevice.power_on",
    "موزديفيك_ادب_ADB_ديفيك_بيدوف": "mozdevice.adb.ADBDevice.pidof",
    "موزديفيك_ادب_ADB_ديفيك_تشمود": "mozdevice.adb.ADBDevice.chmod",
    "موزديفيك_ادب_ADB_ديفيك_تشون": "mozdevice.adb.ADBDevice.chown",
    "موزديفيك_ادب_ADB_ديفيك_جرانت_رونتيم_بيرميسيونس": "mozdevice.adb.ADBDevice.grant_runtime_permissions",
    "موزديفيك_ادب_ADB_ديفيك_جلب_باتيري_بيرسينتاج": "mozdevice.adb.ADBDevice.get_battery_percentage",
    "موزديفيك_ادب_ADB_ديفيك_جلب_بروب": "mozdevice.adb.ADBDevice.get_prop",
    "موزديفيك_ادب_ADB_ديفيك_جلب_بروسيس_قائمة": "mozdevice.adb.ADBDevice.get_process_list",
    "موزديفيك_ادب_ADB_ديفيك_جلب_توب_اكتيفيتي": "mozdevice.adb.ADBDevice.get_top_activity",
    "موزديفيك_ادب_ADB_ديفيك_جلب_حالة": "mozdevice.adb.ADBDevice.get_state",
    "موزديفيك_ادب_ADB_ديفيك_جلب_سيسينفو": "mozdevice.adb.ADBDevice.get_sysinfo",
    "موزديفيك_ادب_ADB_ديفيك_جلب_لوجكات": "mozdevice.adb.ADBDevice.get_logcat",
    "موزديفيك_ادب_ADB_ديفيك_جلب_معلومات": "mozdevice.adb.ADBDevice.get_info",
    "موزديفيك_ادب_ADB_ديفيك_جلب_ملف": "mozdevice.adb.ADBDevice.get_file",
    "موزديفيك_ادب_ADB_ديفيك_جلب_يب_ادريس": "mozdevice.adb.ADBDevice.get_ip_address",
    "موزديفيك_ادب_ADB_ديفيك_حدّث_اب": "mozdevice.adb.ADBDevice.update_app",
    "موزديفيك_ادب_ADB_ديفيك_ديسابل_نوتيفيكاتيونس": "mozdevice.adb.ADBDevice.disable_notifications",
    "موزديفيك_ادب_ADB_ديفيك_رم": "mozdevice.adb.ADBDevice.rm",
    "موزديفيك_ادب_ADB_ديفيك_رمدير": "mozdevice.adb.ADBDevice.rmdir",
    "موزديفيك_ادب_ADB_ديفيك_ريبوت": "mozdevice.adb.ADBDevice.reboot",
    "موزديفيك_ادب_ADB_ديفيك_ريماونت": "mozdevice.adb.ADBDevice.remount",
    "موزديفيك_ادب_ADB_ديفيك_شيل": "mozdevice.adb.ADBDevice.shell",
    "موزديفيك_ادب_ADB_ديفيك_شيل_اوتبوت": "mozdevice.adb.ADBDevice.shell_output",
    "موزديفيك_ادب_ADB_ديفيك_شيل_منطقي": "mozdevice.adb.ADBDevice.shell_bool",
    "موزديفيك_ادب_ADB_ديفيك_فاكتوري": "mozdevice.adb.ADBDeviceFactory",
    "موزديفيك_ادب_ADB_ديفيك_فاكتوري_خطأ": "mozdevice.adb.ADBDeviceFactoryError",
    "موزديفيك_ادب_ADB_ديفيك_فوروارد": "mozdevice.adb.ADBDevice.forward",
    "موزديفيك_ادب_ADB_ديفيك_قائمة_ريفيرسيس": "mozdevice.adb.ADBDevice.list_reverses",
    "موزديفيك_ادب_ADB_ديفيك_قائمة_سوكيت_كونيكتيونس": "mozdevice.adb.ADBDevice.list_socket_connections",
    "موزديفيك_ادب_ADB_ديفيك_قائمة_فورواردس": "mozdevice.adb.ADBDevice.list_forwards",
    "موزديفيك_ادب_ADB_ديفيك_قائمة_فيليس": "mozdevice.adb.ADBDevice.list_files",
    "موزديفيك_ادب_ADB_ديفيك_كب": "mozdevice.adb.ADBDevice.cp",
    "موزديفيك_ادب_ADB_ديفيك_كوماند": "mozdevice.adb.ADBDevice.command",
    "موزديفيك_ادب_ADB_ديفيك_كوماند_اوتبوت": "mozdevice.adb.ADBDevice.command_output",
    "موزديفيك_ادب_ADB_ديفيك_كونفيرم_امسح_اب_بيانات": "mozdevice.adb.ADBDevice.confirm_clear_app_data",
    "موزديفيك_ادب_ADB_ديفيك_كيل": "mozdevice.adb.ADBDevice.kill",
    "موزديفيك_ادب_ADB_ديفيك_لاونتش_ابليكاتيون": "mozdevice.adb.ADBDevice.launch_application",
    "موزديفيك_ادب_ADB_ديفيك_لاونتش_اكتيفيتي": "mozdevice.adb.ADBDevice.launch_activity",
    "موزديفيك_ادب_ADB_ديفيك_لاونتش_سيرفيك": "mozdevice.adb.ADBDevice.launch_service",
    "موزديفيك_ادب_ADB_ديفيك_لاونتش_فينيك": "mozdevice.adb.ADBDevice.launch_fennec",
    "موزديفيك_ادب_ADB_ديفيك_لس": "mozdevice.adb.ADBDevice.ls",
    "موزديفيك_ادب_ADB_ديفيك_مف": "mozdevice.adb.ADBDevice.mv",
    "موزديفيك_ادب_ADB_ديفيك_مكدير": "mozdevice.adb.ADBDevice.mkdir",
    "موزديفيك_ادب_ADB_ديفيك_هل_اب_ينستاليد": "mozdevice.adb.ADBDevice.is_app_installed",
    "موزديفيك_ادب_ADB_ديفيك_هل_باكاج_ديبوجابل": "mozdevice.adb.ADBDevice.is_package_debuggable",
    "موزديفيك_ادب_ADB_ديفيك_هل_دير": "mozdevice.adb.ADBDevice.is_dir",
    "موزديفيك_ادب_ADB_ديفيك_هل_ديفيك_ريدي": "mozdevice.adb.ADBDevice.is_device_ready",
    "موزديفيك_ادب_ADB_ديفيك_هل_مسار_ينتيرنال_ستوراج": "mozdevice.adb.ADBDevice.is_path_internal_storage",
    "موزديفيك_ادب_ADB_ديفيك_هل_ملف": "mozdevice.adb.ADBDevice.is_file",
    "موزديفيك_ادب_ADB_ديفيك_ونينستال_اب": "mozdevice.adb.ADBDevice.uninstall_app",
    "موزديفيك_ادب_ADB_ديفيك_يكسيستس": "mozdevice.adb.ADBDevice.exists",
    "موزديفيك_ادب_ADB_ديفيك_ينابل_شغّل_اس_فور_مسار": "mozdevice.adb.ADBDevice.enable_run_as_for_path",
    "موزديفيك_ادب_ADB_ديفيك_ينابل_نوتيفيكاتيونس": "mozdevice.adb.ADBDevice.enable_notifications",
    "موزديفيك_ادب_ADB_ديفيك_ينستال_اب": "mozdevice.adb.ADBDevice.install_app",
    "موزديفيك_ادب_ADB_ديفيك_ينستال_اب_باسيلين_بروفيل": "mozdevice.adb.ADBDevice.install_app_baseline_profile",
    "موزديفيك_ادب_ADB_ديفيك_ينستال_اب_بوندل": "mozdevice.adb.ADBDevice.install_app_bundle",
    "موزديفيك_ادب_ADB_قائمة_ديفيسيس_خطأ": "mozdevice.adb.ADBListDevicesError",
    "موزديفيك_ادب_ADB_كوماند": "mozdevice.adb.ADBCommand",
    "موزديفيك_ادب_ADB_كوماند_كوماند": "mozdevice.adb.ADBCommand.command",
    "موزديفيك_ادب_ADB_كوماند_كوماند_اوتبوت": "mozdevice.adb.ADBCommand.command_output",
    "موزديفيك_ادب_ADB_مهلة_خطأ": "mozdevice.adb.ADBTimeoutError",
    "موزديفيك_ادب_ADB_هوست": "mozdevice.adb.ADBHost",
    "موزديفيك_ادب_ADB_هوست_بدء_سيرفير": "mozdevice.adb.ADBHost.start_server",
    "موزديفيك_ادب_ADB_هوست_ديفيسيس": "mozdevice.adb.ADBHost.devices",
    "موزديفيك_ادب_ADB_هوست_كوماند": "mozdevice.adb.ADBHost.command",
    "موزديفيك_ادب_ADB_هوست_كوماند_اوتبوت": "mozdevice.adb.ADBHost.command_output",
    "موزديفيك_ادب_ADB_هوست_كيل_سيرفير": "mozdevice.adb.ADBHost.kill_server",
    "موزديفيك_ادب_اندرويد_ADB_اندرويد": "mozdevice.adb_android.ADBAndroid",
    "موزديفيك_ريموت_بروسيس_مونيتور_ريموت_بروسيس_مونيتور": "mozdevice.remote_process_monitor.RemoteProcessMonitor",
    "موزديفيك_ريموت_بروسيس_مونيتور_ريموت_بروسيس_مونيتور_اقرأ_ستداوت": "mozdevice.remote_process_monitor.RemoteProcessMonitor.read_stdout",
    "موزديفيك_ريموت_بروسيس_مونيتور_ريموت_بروسيس_مونيتور_انتظار": "mozdevice.remote_process_monitor.RemoteProcessMonitor.wait",
    "موزديفيك_ريموت_بروسيس_مونيتور_ريموت_بروسيس_مونيتور_سجل_تيست_نهاية": "mozdevice.remote_process_monitor.RemoteProcessMonitor.log_test_end",
    "موزديفيك_ريموت_بروسيس_مونيتور_ريموت_بروسيس_مونيتور_كيل": "mozdevice.remote_process_monitor.RemoteProcessMonitor.kill",
    "موزديفيك_ريموت_بروسيس_مونيتور_ريموت_بروسيس_مونيتور_لاونتش": "mozdevice.remote_process_monitor.RemoteProcessMonitor.launch",
    "موزديفيك_ريموت_بروسيس_مونيتور_ريموت_بروسيس_مونيتور_يلف_ارم": "mozdevice.remote_process_monitor.RemoteProcessMonitor.elf_arm",
    "موزديفيك_يوس_يوس_ديفيك": "mozdevice.ios.IosDevice",
    "موزديفيك_يوس_يوس_ديفيك_ريل": "mozdevice.ios.IosDeviceReal",
    "موزديفيك_يوس_يوس_ديفيك_ريل_كل_ديفيسيس": "mozdevice.ios.IosDeviceReal.all_devices",
    "موزديفيك_يوس_يوس_ديفيك_ريل_ينستال": "mozdevice.ios.IosDeviceReal.install",
    "موزديفيك_يوس_يوس_ديفيك_سيليكت_ديفيك": "mozdevice.ios.IosDevice.select_device",
    "موزديفيك_يوس_يوس_ديفيك_سيمولاتور": "mozdevice.ios.IosDeviceSimulator",
    "موزديفيك_يوس_يوس_ديفيك_سيمولاتور_إيقاف_ابليكاتيون": "mozdevice.ios.IosDeviceSimulator.stop_application",
    "موزديفيك_يوس_يوس_ديفيك_سيمولاتور_بوش": "mozdevice.ios.IosDeviceSimulator.push",
    "موزديفيك_يوس_يوس_ديفيك_سيمولاتور_بول": "mozdevice.ios.IosDeviceSimulator.pull",
    "موزديفيك_يوس_يوس_ديفيك_سيمولاتور_تشمود": "mozdevice.ios.IosDeviceSimulator.chmod",
    "موزديفيك_يوس_يوس_ديفيك_سيمولاتور_تيست_روت": "mozdevice.ios.IosDeviceSimulator.test_root",
    "موزديفيك_يوس_يوس_ديفيك_سيمولاتور_جلب_ملف": "mozdevice.ios.IosDeviceSimulator.get_file",
    "موزديفيك_يوس_يوس_ديفيك_سيمولاتور_رم": "mozdevice.ios.IosDeviceSimulator.rm",
    "موزديفيك_يوس_يوس_ديفيك_سيمولاتور_كسكود_ديستيناتيون_سبيسيفير": "mozdevice.ios.IosDeviceSimulator.xcode_destination_specifier",
    "موزديفيك_يوس_يوس_ديفيك_سيمولاتور_كل_ديفيسيس": "mozdevice.ios.IosDeviceSimulator.all_devices",
    "موزديفيك_يوس_يوس_ديفيك_سيمولاتور_لاونتش_بروسيس": "mozdevice.ios.IosDeviceSimulator.launch_process",
    "موزديفيك_يوس_يوس_ديفيك_سيمولاتور_مكدير": "mozdevice.ios.IosDeviceSimulator.mkdir",
    "موزديفيك_يوس_يوس_ديفيك_سيمولاتور_هل_دير": "mozdevice.ios.IosDeviceSimulator.is_dir",
    "موزديفيك_يوس_يوس_ديفيك_سيمولاتور_هل_ملف": "mozdevice.ios.IosDeviceSimulator.is_file",
    "موزديفيك_يوس_يوس_ديفيك_سيمولاتور_ينستال": "mozdevice.ios.IosDeviceSimulator.install",
    "موزديفيك_يوس_يوس_ديفيك_كل_ديفيسيس": "mozdevice.ios.IosDevice.all_devices",
}

MOZDEVICE_CONSTS = {
    "موزديفيك_ادب_ADB_ديفيك_سوكيت_ديريكتيون_اعكس": "mozdevice.adb.ADBDevice.SOCKET_DIRECTION_REVERSE",
    "موزديفيك_ادب_ADB_ديفيك_سوكيت_ديريكتيون_فوروارد": "mozdevice.adb.ADBDevice.SOCKET_DIRECTION_FORWARD",
    "موزديفيك_ريموت_بروسيس_مونيتور_ريموت_بروسيس_مونيتور_NO_TEST": "mozdevice.remote_process_monitor.RemoteProcessMonitor.NO_TEST",
    "موزديفيك_فيرسيون_كوديس_BASE": "mozdevice.version_codes.BASE",
    "موزديفيك_فيرسيون_كوديس_BASE_1_1": "mozdevice.version_codes.BASE_1_1",
    "موزديفيك_فيرسيون_كوديس_CUR_ديفيلوبمينت": "mozdevice.version_codes.CUR_DEVELOPMENT",
    "موزديفيك_فيرسيون_كوديس_DONUT": "mozdevice.version_codes.DONUT",
    "موزديفيك_فيرسيون_كوديس_FROYO": "mozdevice.version_codes.FROYO",
    "موزديفيك_فيرسيون_كوديس_ICE_CREAM_ساندويتش": "mozdevice.version_codes.ICE_CREAM_SANDWICH",
    "موزديفيك_فيرسيون_كوديس_ICE_CREAM_ساندويتش_MR1": "mozdevice.version_codes.ICE_CREAM_SANDWICH_MR1",
    "موزديفيك_فيرسيون_كوديس_JELLY_BEAN": "mozdevice.version_codes.JELLY_BEAN",
    "موزديفيك_فيرسيون_كوديس_JELLY_BEAN_MR1": "mozdevice.version_codes.JELLY_BEAN_MR1",
    "موزديفيك_فيرسيون_كوديس_JELLY_BEAN_MR2": "mozdevice.version_codes.JELLY_BEAN_MR2",
    "موزديفيك_فيرسيون_كوديس_M": "mozdevice.version_codes.M",
    "موزديفيك_فيرسيون_كوديس_N": "mozdevice.version_codes.N",
    "موزديفيك_فيرسيون_كوديس_N_MR1": "mozdevice.version_codes.N_MR1",
    "موزديفيك_فيرسيون_كوديس_O": "mozdevice.version_codes.O",
    "موزديفيك_فيرسيون_كوديس_O_MR1": "mozdevice.version_codes.O_MR1",
    "موزديفيك_فيرسيون_كوديس_P": "mozdevice.version_codes.P",
    "موزديفيك_فيرسيون_كوديس_Q": "mozdevice.version_codes.Q",
    "موزديفيك_فيرسيون_كوديس_R": "mozdevice.version_codes.R",
    "موزديفيك_فيرسيون_كوديس_S": "mozdevice.version_codes.S",
    "موزديفيك_فيرسيون_كوديس_S_V2": "mozdevice.version_codes.S_V2",
    "موزديفيك_فيرسيون_كوديس_باكلافا": "mozdevice.version_codes.BAKLAVA",
    "موزديفيك_فيرسيون_كوديس_تيراميسو": "mozdevice.version_codes.TIRAMISU",
    "موزديفيك_فيرسيون_كوديس_جينجيربريد": "mozdevice.version_codes.GINGERBREAD",
    "موزديفيك_فيرسيون_كوديس_جينجيربريد_MR1": "mozdevice.version_codes.GINGERBREAD_MR1",
    "موزديفيك_فيرسيون_كوديس_فانيلا_ICE_CREAM": "mozdevice.version_codes.VANILLA_ICE_CREAM",
    "موزديفيك_فيرسيون_كوديس_كوبكاك": "mozdevice.version_codes.CUPCAKE",
    "موزديفيك_فيرسيون_كوديس_كيتكات": "mozdevice.version_codes.KITKAT",
    "موزديفيك_فيرسيون_كوديس_كيتكات_WATCH": "mozdevice.version_codes.KITKAT_WATCH",
    "موزديفيك_فيرسيون_كوديس_لوليبوب": "mozdevice.version_codes.LOLLIPOP",
    "موزديفيك_فيرسيون_كوديس_لوليبوب_MR1": "mozdevice.version_codes.LOLLIPOP_MR1",
    "موزديفيك_فيرسيون_كوديس_هونيكومب": "mozdevice.version_codes.HONEYCOMB",
    "موزديفيك_فيرسيون_كوديس_هونيكومب_MR1": "mozdevice.version_codes.HONEYCOMB_MR1",
    "موزديفيك_فيرسيون_كوديس_هونيكومب_MR2": "mozdevice.version_codes.HONEYCOMB_MR2",
    "موزديفيك_فيرسيون_كوديس_وبسيد_DOWN_CAKE": "mozdevice.version_codes.UPSIDE_DOWN_CAKE",
    "موزديفيك_فيرسيون_كوديس_يكلير": "mozdevice.version_codes.ECLAIR",
    "موزديفيك_فيرسيون_كوديس_يكلير_0_1": "mozdevice.version_codes.ECLAIR_0_1",
    "موزديفيك_فيرسيون_كوديس_يكلير_MR1": "mozdevice.version_codes.ECLAIR_MR1",
}

IMPORT_MODULES = ['mozdevice', 'mozdevice.adb', 'mozdevice.adb_android', 'mozdevice.ios', 'mozdevice.remote_process_monitor', 'mozdevice.version_codes']
IMPORT_CHECK = r"(?<![\w.])(?:mozdevice)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOZDEVICE_HELP = [
    "# mozdevice - مكتبة mozdevice للغة APL",
]

_MOZDEVICE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mozdevice_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOZDEVICE_CONSTS:
        return MOZDEVICE_CONSTS[word]
    if word in MOZDEVICE_FUNCS:
        return MOZDEVICE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOZDEVICE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOZDEVICE_TOKEN.sub(_mozdevice_replace, text)
