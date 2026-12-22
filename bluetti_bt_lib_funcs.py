"""مولّد تلقائياً — مكتبة bluetti_bt_lib لـ APL.

مكتبة bluetti_bt_lib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bluetti_bt_lib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BLUETTI_BT_LIB_FUNCS = {
    "باي_موجة_ثالثة_أساس_ديفيسيس_أساس_ديفيك_ف_1_أساس_ديفيك_V_1": "bluetti_bt_lib.base_devices.base_device_v1.BaseDeviceV1",
    "باي_موجة_ثالثة_أساس_ديفيسيس_أساس_ديفيك_ف_1_أساس_ديفيك_V_1_جلب_باك_سيليكتور": "bluetti_bt_lib.base_devices.base_device_v1.BaseDeviceV1.get_pack_selector",
    "باي_موجة_ثالثة_أساس_ديفيسيس_أساس_ديفيك_ف_1_أساس_ديفيك_V_1_جلب_ديفيك_سن_ريجيستيرس": "bluetti_bt_lib.base_devices.base_device_v1.BaseDeviceV1.get_device_sn_registers",
    "باي_موجة_ثالثة_أساس_ديفيسيس_أساس_ديفيك_ف_1_أساس_ديفيك_V_1_جلب_ديفيك_نوع_ريجيستيرس": "bluetti_bt_lib.base_devices.base_device_v1.BaseDeviceV1.get_device_type_registers",
    "باي_موجة_ثالثة_أساس_ديفيسيس_أساس_ديفيك_ف_1_أساس_ديفيك_V_1_جلب_فول_ريجيستيرس_مدى": "bluetti_bt_lib.base_devices.base_device_v1.BaseDeviceV1.get_full_registers_range",
    "باي_موجة_ثالثة_أساس_ديفيسيس_أساس_ديفيك_ف_1_أساس_ديفيك_V_1_جلب_يوت_فيرسيون": "bluetti_bt_lib.base_devices.base_device_v1.BaseDeviceV1.get_iot_version",
    "باي_موجة_ثالثة_أساس_ديفيسيس_أساس_ديفيك_ف_2_أساس_ديفيك_V_2": "bluetti_bt_lib.base_devices.base_device_v2.BaseDeviceV2",
    "باي_موجة_ثالثة_أساس_ديفيسيس_أساس_ديفيك_ف_2_أساس_ديفيك_V_2_جلب_ديفيك_سن_ريجيستيرس": "bluetti_bt_lib.base_devices.base_device_v2.BaseDeviceV2.get_device_sn_registers",
    "باي_موجة_ثالثة_أساس_ديفيسيس_أساس_ديفيك_ف_2_أساس_ديفيك_V_2_جلب_ديفيك_نوع_ريجيستيرس": "bluetti_bt_lib.base_devices.base_device_v2.BaseDeviceV2.get_device_type_registers",
    "باي_موجة_ثالثة_أساس_ديفيسيس_أساس_ديفيك_ف_2_أساس_ديفيك_V_2_جلب_فول_ريجيستيرس_مدى": "bluetti_bt_lib.base_devices.base_device_v2.BaseDeviceV2.get_full_registers_range",
    "باي_موجة_ثالثة_أساس_ديفيسيس_أساس_ديفيك_ف_2_أساس_ديفيك_V_2_جلب_يوت_فيرسيون": "bluetti_bt_lib.base_devices.base_device_v2.BaseDeviceV2.get_iot_version",
    "باي_موجة_ثالثة_أساس_ديفيسيس_بلويتي_ديفيك_بلويتي_ديفيك": "bluetti_bt_lib.base_devices.bluetti_device.BluettiDevice",
    "باي_موجة_ثالثة_أساس_ديفيسيس_بلويتي_ديفيك_بلويتي_ديفيك_بارس": "bluetti_bt_lib.base_devices.bluetti_device.BluettiDevice.parse",
    "باي_موجة_ثالثة_أساس_ديفيسيس_بلويتي_ديفيك_بلويتي_ديفيك_بويلد_اكتب_كوماند": "bluetti_bt_lib.base_devices.bluetti_device.BluettiDevice.build_write_command",
    "باي_موجة_ثالثة_أساس_ديفيسيس_بلويتي_ديفيك_بلويتي_ديفيك_جلب_باك_بولينج_ريجيستيرس": "bluetti_bt_lib.base_devices.bluetti_device.BluettiDevice.get_pack_polling_registers",
    "باي_موجة_ثالثة_أساس_ديفيسيس_بلويتي_ديفيك_بلويتي_ديفيك_جلب_باك_سيليكتور": "bluetti_bt_lib.base_devices.bluetti_device.BluettiDevice.get_pack_selector",
    "باي_موجة_ثالثة_أساس_ديفيسيس_بلويتي_ديفيك_بلويتي_ديفيك_جلب_بولينج_ريجيستيرس": "bluetti_bt_lib.base_devices.bluetti_device.BluettiDevice.get_polling_registers",
    "باي_موجة_ثالثة_أساس_ديفيسيس_بلويتي_ديفيك_بلويتي_ديفيك_جلب_ديفيك_سن_ريجيستيرس": "bluetti_bt_lib.base_devices.bluetti_device.BluettiDevice.get_device_sn_registers",
    "باي_موجة_ثالثة_أساس_ديفيسيس_بلويتي_ديفيك_بلويتي_ديفيك_جلب_ديفيك_نوع_ريجيستيرس": "bluetti_bt_lib.base_devices.bluetti_device.BluettiDevice.get_device_type_registers",
    "باي_موجة_ثالثة_أساس_ديفيسيس_بلويتي_ديفيك_بلويتي_ديفيك_جلب_سويتش_فيلدس": "bluetti_bt_lib.base_devices.bluetti_device.BluettiDevice.get_switch_fields",
    "باي_موجة_ثالثة_أساس_ديفيسيس_بلويتي_ديفيك_بلويتي_ديفيك_جلب_سيليكت_فيلدس": "bluetti_bt_lib.base_devices.bluetti_device.BluettiDevice.get_select_fields",
    "باي_موجة_ثالثة_أساس_ديفيسيس_بلويتي_ديفيك_بلويتي_ديفيك_جلب_سينسور_فيلدس": "bluetti_bt_lib.base_devices.bluetti_device.BluettiDevice.get_sensor_fields",
    "باي_موجة_ثالثة_أساس_ديفيسيس_بلويتي_ديفيك_بلويتي_ديفيك_جلب_فول_ريجيستيرس_مدى": "bluetti_bt_lib.base_devices.bluetti_device.BluettiDevice.get_full_registers_range",
    "باي_موجة_ثالثة_أساس_ديفيسيس_بلويتي_ديفيك_بلويتي_ديفيك_جلب_منطقي_فيلدس": "bluetti_bt_lib.base_devices.bluetti_device.BluettiDevice.get_bool_fields",
    "باي_موجة_ثالثة_أساس_ديفيسيس_بلويتي_ديفيك_بلويتي_ديفيك_جلب_يوت_فيرسيون": "bluetti_bt_lib.base_devices.bluetti_device.BluettiDevice.get_iot_version",
    "باي_موجة_ثالثة_بلويتوث_ديفيك_ريدير_ديفيك_ريدير": "bluetti_bt_lib.bluetooth.device_reader.DeviceReader",
    "باي_موجة_ثالثة_بلويتوث_ديفيك_ريدير_ديفيك_ريدير_إعداد": "bluetti_bt_lib.bluetooth.device_reader.DeviceReaderConfig",
    "باي_موجة_ثالثة_بلويتوث_ديفيك_ريدير_ديفيك_ريدير_اقرأ": "bluetti_bt_lib.bluetooth.device_reader.DeviceReader.read",
    "باي_موجة_ثالثة_بلويتوث_ديفيك_ريكوجنيزير_ديفيك_ريكوجنيزير_نتيجة": "bluetti_bt_lib.bluetooth.device_recognizer.DeviceRecognizerResult",
    "باي_موجة_ثالثة_بلويتوث_ديفيك_ريكوجنيزير_ريكوجنيز_ديفيك": "bluetti_bt_lib.bluetooth.device_recognizer.recognize_device",
    "باي_موجة_ثالثة_بلويتوث_ديفيك_وريتير_ديفيك_وريتير": "bluetti_bt_lib.bluetooth.device_writer.DeviceWriter",
    "باي_موجة_ثالثة_بلويتوث_ديفيك_وريتير_ديفيك_وريتير_إعداد": "bluetti_bt_lib.bluetooth.device_writer.DeviceWriterConfig",
    "باي_موجة_ثالثة_بلويتوث_ديفيك_وريتير_ديفيك_وريتير_اكتب": "bluetti_bt_lib.bluetooth.device_writer.DeviceWriter.write",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_بلويتي_ينكريبتيون": "bluetti_bt_lib.bluetooth.encryption.BluettiEncryption",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_بلويتي_ينكريبتيون_ايس_ديكريبت": "bluetti_bt_lib.bluetooth.encryption.BluettiEncryption.aes_decrypt",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_بلويتي_ينكريبتيون_ايس_ينكريبت": "bluetti_bt_lib.bluetooth.encryption.BluettiEncryption.aes_encrypt",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_بلويتي_ينكريبتيون_جلب_مفتاح_يف": "bluetti_bt_lib.bluetooth.encryption.BluettiEncryption.getKeyIv",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_بلويتي_ينكريبتيون_ريسيت": "bluetti_bt_lib.bluetooth.encryption.BluettiEncryption.reset",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_بلويتي_ينكريبتيون_مسج_بير_بوبكي": "bluetti_bt_lib.bluetooth.encryption.BluettiEncryption.msg_peer_pubkey",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_بلويتي_ينكريبتيون_مسج_تشالينج": "bluetti_bt_lib.bluetooth.encryption.BluettiEncryption.msg_challenge",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_بلويتي_ينكريبتيون_مسج_مفتاح_اكسيبتيد": "bluetti_bt_lib.bluetooth.encryption.BluettiEncryption.msg_key_accepted",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_بوبكي_إلى_بايتات": "bluetti_bt_lib.bluetooth.encryption.pubkey_to_bytes",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_بوبكي_فروم_بايتات": "bluetti_bt_lib.bluetooth.encryption.pubkey_from_bytes",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_جينيرات_كيبير": "bluetti_bt_lib.bluetooth.encryption.generate_keypair",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_دير_إلى_راو_يكدسا": "bluetti_bt_lib.bluetooth.encryption.der_to_raw_ecdsa",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_راو_يكدسا_إلى_دير": "bluetti_bt_lib.bluetooth.encryption.raw_ecdsa_to_der",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_فيريفي_اند_يكستراكت_سيجنيد_بيانات": "bluetti_bt_lib.bluetooth.encryption.verify_and_extract_signed_data",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_ميساج": "bluetti_bt_lib.bluetooth.encryption.Message",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_ميساج_فيريفي_تشيكسوم": "bluetti_bt_lib.bluetooth.encryption.Message.verify_checksum",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_ميساج_نوع": "bluetti_bt_lib.bluetooth.encryption.MessageType",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_هيكسكسور": "bluetti_bt_lib.bluetooth.encryption.hexxor",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_هيكسوم": "bluetti_bt_lib.bluetooth.encryption.hexsum",
    "باي_موجة_ثالثة_ديفيسيس_اب_300_AP300": "bluetti_bt_lib.devices.ap300.AP300",
    "باي_موجة_ثالثة_ديفيسيس_اك_180_AC180": "bluetti_bt_lib.devices.ac180.AC180",
    "باي_موجة_ثالثة_ديفيسيس_اك_180_ب_اك180ب": "bluetti_bt_lib.devices.ac180p.AC180P",
    "باي_موجة_ثالثة_ديفيسيس_اك_180_ت_اك180ت": "bluetti_bt_lib.devices.ac180t.AC180T",
    "باي_موجة_ثالثة_ديفيسيس_اك_200_بل_اك20بل": "bluetti_bt_lib.devices.ac200pl.AC200PL",
    "باي_موجة_ثالثة_ديفيسيس_اك_200_ل_اك20ل": "bluetti_bt_lib.devices.ac200l.AC200L",
    "باي_موجة_ثالثة_ديفيسيس_اك_200_م_اك20م": "bluetti_bt_lib.devices.ac200m.AC200M",
    "باي_موجة_ثالثة_ديفيسيس_اك_2_ا_AC2A": "bluetti_bt_lib.devices.ac2a.AC2A",
    "باي_موجة_ثالثة_ديفيسيس_اك_2_ب_AC2P": "bluetti_bt_lib.devices.ac2p.AC2P",
    "باي_موجة_ثالثة_ديفيسيس_اك_300_AC300": "bluetti_bt_lib.devices.ac300.AC300",
    "باي_موجة_ثالثة_ديفيسيس_اك_500_AC500": "bluetti_bt_lib.devices.ac500.AC500",
    "باي_موجة_ثالثة_ديفيسيس_اك_50_ب_AC50B": "bluetti_bt_lib.devices.ac50b.AC50B",
    "باي_موجة_ثالثة_ديفيسيس_اك_60_AC60": "bluetti_bt_lib.devices.ac60.AC60",
    "باي_موجة_ثالثة_ديفيسيس_اك_60_ب_AC60P": "bluetti_bt_lib.devices.ac60p.AC60P",
    "باي_موجة_ثالثة_ديفيسيس_اك_70_AC70": "bluetti_bt_lib.devices.ac70.AC70",
    "باي_موجة_ثالثة_ديفيسيس_اك_70_ب_AC70P": "bluetti_bt_lib.devices.ac70p.AC70P",
    "باي_موجة_ثالثة_ديفيسيس_بر_100_ف_2_بر10ف2": "bluetti_bt_lib.devices.pr100v2.PR100V2",
    "باي_موجة_ثالثة_ديفيسيس_بر_30_ف_2_بر30ف2": "bluetti_bt_lib.devices.pr30v2.PR30V2",
    "باي_موجة_ثالثة_ديفيسيس_هاندسفري_1_هاندسفري_1": "bluetti_bt_lib.devices.handsfree1.Handsfree1",
    "باي_موجة_ثالثة_ديفيسيس_يب_2000_يب20": "bluetti_bt_lib.devices.ep2000.EP2000",
    "باي_موجة_ثالثة_ديفيسيس_يب_3_ا_EB3A": "bluetti_bt_lib.devices.eb3a.EB3A",
    "باي_موجة_ثالثة_ديفيسيس_يب_500_EP500": "bluetti_bt_lib.devices.ep500.EP500",
    "باي_موجة_ثالثة_ديفيسيس_يب_500_ب_يب50ب": "bluetti_bt_lib.devices.ep500p.EP500P",
    "باي_موجة_ثالثة_ديفيسيس_يب_600_EP600": "bluetti_bt_lib.devices.ep600.EP600",
    "باي_موجة_ثالثة_ديفيسيس_يب_760_EP760": "bluetti_bt_lib.devices.ep760.EP760",
    "باي_موجة_ثالثة_ديفيسيس_يب_800_EP800": "bluetti_bt_lib.devices.ep800.EP800",
    "باي_موجة_ثالثة_ديفيسيس_يل_100_ف_2_يل10ف2": "bluetti_bt_lib.devices.el100v2.EL100V2",
    "باي_موجة_ثالثة_ديفيسيس_يل_10_EL10": "bluetti_bt_lib.devices.el10.EL10",
    "باي_موجة_ثالثة_ديفيسيس_يل_30_ف_2_يل30ف2": "bluetti_bt_lib.devices.el30v2.EL30V2",
    "باي_موجة_ثالثة_سكريبتس_أنواع_ريدال_بيانات": "bluetti_bt_lib.scripts.types.ReadallData",
    "باي_موجة_ثالثة_سكريبتس_أنواع_ريدال_بيانات_إلى_JSON": "bluetti_bt_lib.scripts.types.ReadallData.toJSON",
    "باي_موجة_ثالثة_سكريبتس_بلويتي_اقرأ_اسينك_اقرأ_ديفيك": "bluetti_bt_lib.scripts.bluetti_read.async_read_device",
    "باي_موجة_ثالثة_سكريبتس_بلويتي_اقرأ_بدء": "bluetti_bt_lib.scripts.bluetti_read.start",
    "باي_موجة_ثالثة_سكريبتس_بلويتي_اكتب_اسينك_اكتب": "bluetti_bt_lib.scripts.bluetti_write.async_write",
    "باي_موجة_ثالثة_سكريبتس_بلويتي_اكتب_بدء": "bluetti_bt_lib.scripts.bluetti_write.start",
    "باي_موجة_ثالثة_سكريبتس_بلويتي_بارس_اسينك_بارس_ملف": "bluetti_bt_lib.scripts.bluetti_parse.async_parse_file",
    "باي_موجة_ثالثة_سكريبتس_بلويتي_بارس_بدء": "bluetti_bt_lib.scripts.bluetti_parse.start",
    "باي_موجة_ثالثة_سكريبتس_بلويتي_ديتيكت_اسينك_ديتيكت_ديفيك": "bluetti_bt_lib.scripts.bluetti_detect.async_detect_device",
    "باي_موجة_ثالثة_سكريبتس_بلويتي_ديتيكت_بدء": "bluetti_bt_lib.scripts.bluetti_detect.start",
    "باي_موجة_ثالثة_سكريبتس_بلويتي_ريدال_اسينك_اقرأ_ديفيك": "bluetti_bt_lib.scripts.bluetti_readall.async_read_device",
    "باي_موجة_ثالثة_سكريبتس_بلويتي_ريدال_بدء": "bluetti_bt_lib.scripts.bluetti_readall.start",
    "باي_موجة_ثالثة_سكريبتس_بلويتي_ريدال_يكسبورت_جسون_ملف": "bluetti_bt_lib.scripts.bluetti_readall.export_json_file",
    "باي_موجة_ثالثة_سكريبتس_بلويتي_ريدال_يكسبورت_هيكسدومب_ملف": "bluetti_bt_lib.scripts.bluetti_readall.export_hexdump_file",
    "باي_موجة_ثالثة_سكريبتس_بلويتي_سكان_بدء": "bluetti_bt_lib.scripts.bluetti_scan.start",
    "باي_موجة_ثالثة_سكريبتس_بلويتي_سكان_سكان_اسينك": "bluetti_bt_lib.scripts.bluetti_scan.scan_async",
    "باي_موجة_ثالثة_فيلدس_فيلد_ونيت_جلب_ونيت": "bluetti_bt_lib.fields.FieldUnit.get_unit",
    "باي_موجة_ثالثة_وتيلس_بريفاسي_ماك_لوجابل": "bluetti_bt_lib.utils.privacy.mac_loggable",
    "باي_موجة_ثالثة_وتيلس_بليك_كلينت_موك_بليك_كلينت_موك": "bluetti_bt_lib.utils.bleak_client_mock.BleakClientMock",
    "باي_موجة_ثالثة_وتيلس_بليك_كلينت_موك_بليك_كلينت_موك_أضف_باك": "bluetti_bt_lib.utils.bleak_client_mock.BleakClientMock.add_pack",
    "باي_موجة_ثالثة_وتيلس_بليك_كلينت_موك_بليك_كلينت_موك_أضف_ر_ستر": "bluetti_bt_lib.utils.bleak_client_mock.BleakClientMock.add_r_sstr",
    "باي_موجة_ثالثة_وتيلس_بليك_كلينت_موك_بليك_كلينت_موك_أضف_ر_سن": "bluetti_bt_lib.utils.bleak_client_mock.BleakClientMock.add_r_sn",
    "باي_موجة_ثالثة_وتيلس_بليك_كلينت_موك_بليك_كلينت_موك_أضف_ر_صحيح": "bluetti_bt_lib.utils.bleak_client_mock.BleakClientMock.add_r_int",
    "باي_موجة_ثالثة_وتيلس_بليك_كلينت_موك_بليك_كلينت_موك_أضف_ر_نص": "bluetti_bt_lib.utils.bleak_client_mock.BleakClientMock.add_r_str",
    "باي_موجة_ثالثة_وتيلس_بليك_كلينت_موك_بليك_كلينت_موك_إيقاف_نوتيفي": "bluetti_bt_lib.utils.bleak_client_mock.BleakClientMock.stop_notify",
    "باي_موجة_ثالثة_وتيلس_بليك_كلينت_موك_بليك_كلينت_موك_اكتب_جات_حرف": "bluetti_bt_lib.utils.bleak_client_mock.BleakClientMock.write_gatt_char",
    "باي_موجة_ثالثة_وتيلس_بليك_كلينت_موك_بليك_كلينت_موك_بدء_نوتيفي": "bluetti_bt_lib.utils.bleak_client_mock.BleakClientMock.start_notify",
    "باي_موجة_ثالثة_وتيلس_بليك_كلينت_موك_بليك_كلينت_موك_ديسكونيكت": "bluetti_bt_lib.utils.bleak_client_mock.BleakClientMock.disconnect",
    "باي_موجة_ثالثة_وتيلس_بليك_كلينت_موك_ر_ستر": "bluetti_bt_lib.utils.bleak_client_mock.r_sstr",
    "باي_موجة_ثالثة_وتيلس_بليك_كلينت_موك_ر_سن": "bluetti_bt_lib.utils.bleak_client_mock.r_sn",
    "باي_موجة_ثالثة_وتيلس_بليك_كلينت_موك_ر_صحيح": "bluetti_bt_lib.utils.bleak_client_mock.r_int",
    "باي_موجة_ثالثة_وتيلس_بليك_كلينت_موك_ر_نص": "bluetti_bt_lib.utils.bleak_client_mock.r_str",
    "باي_موجة_ثالثة_وتيلس_بليك_كلينت_موك_سواب_بايتات": "bluetti_bt_lib.utils.bleak_client_mock.swap_bytes",
    "باي_موجة_ثالثة_وتيلس_بليك_كلينت_موك_كلينت_موك_نو_ينكريبتيون": "bluetti_bt_lib.utils.bleak_client_mock.ClientMockNoEncryption",
    "باي_موجة_ثالثة_وتيلس_ديفيك_بويلدير_بويلد_ديفيك": "bluetti_bt_lib.utils.device_builder.build_device",
    "باي_موجة_ثالثة_وتيلس_ديفيك_معلومات_جلب_نوع_حسب_بت_اسم": "bluetti_bt_lib.utils.device_info.get_type_by_bt_name",
    "باي_موجة_ثالثة_ينومس_اوتبوت_نمط_اوتبوت_نمط": "bluetti_bt_lib.enums.output_mode.OutputMode",
    "باي_موجة_ثالثة_ينومس_تشارجينج_نمط_تشارجينج_نمط": "bluetti_bt_lib.enums.charging_mode.ChargingMode",
    "باي_موجة_ثالثة_ينومس_ديسبلي_نمط_ديسبلي_نمط": "bluetti_bt_lib.enums.display_mode.DisplayMode",
    "باي_موجة_ثالثة_ينومس_فريكوينسي_نمط_فريكوينسي_نمط": "bluetti_bt_lib.enums.frequency_mode.FrequencyMode",
    "باي_موجة_ثالثة_ينومس_قسّم_فاس_نمط_قسّم_فاس_نمط": "bluetti_bt_lib.enums.split_phase_mode.SplitPhaseMode",
    "باي_موجة_ثالثة_ينومس_ليد_نمط_ليد_نمط": "bluetti_bt_lib.enums.led_mode.LedMode",
    "باي_موجة_ثالثة_ينومس_وبس_نمط_وبس_نمط": "bluetti_bt_lib.enums.ups_mode.UpsMode",
    "باي_موجة_ثالثة_ينومس_يكو_نمط_يكو_نمط": "bluetti_bt_lib.enums.eco_mode.EcoMode",
}

BLUETTI_BT_LIB_CONSTS = {
    "باي_موجة_ثالثة_بلويتوث_AES_BLOCK_SIZE": "bluetti_bt_lib.bluetooth.AES_BLOCK_SIZE",
    "باي_موجة_ثالثة_بلويتوث_WRITE_UUID": "bluetti_bt_lib.bluetooth.WRITE_UUID",
    "باي_موجة_ثالثة_بلويتوث_ديفيك_ريدير_AES_BLOCK_SIZE": "bluetti_bt_lib.bluetooth.device_reader.AES_BLOCK_SIZE",
    "باي_موجة_ثالثة_بلويتوث_ديفيك_ريدير_WRITE_UUID": "bluetti_bt_lib.bluetooth.device_reader.WRITE_UUID",
    "باي_موجة_ثالثة_بلويتوث_ديفيك_ريدير_نوتيفي_UUID": "bluetti_bt_lib.bluetooth.device_reader.NOTIFY_UUID",
    "باي_موجة_ثالثة_بلويتوث_ديفيك_وريتير_WRITE_UUID": "bluetti_bt_lib.bluetooth.device_writer.WRITE_UUID",
    "باي_موجة_ثالثة_بلويتوث_نوتيفي_UUID": "bluetti_bt_lib.bluetooth.NOTIFY_UUID",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_AES_BLOCK_SIZE": "bluetti_bt_lib.bluetooth.encryption.AES_BLOCK_SIZE",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_KEX_MAGIC": "bluetti_bt_lib.bluetooth.encryption.KEX_MAGIC",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_LOCAL_AES_KEY": "bluetti_bt_lib.bluetooth.encryption.LOCAL_AES_KEY",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_SECP_256R1_بوبليك_بريفيكس": "bluetti_bt_lib.bluetooth.encryption.SECP_256R1_PUBLIC_PREFIX",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_بريفات_KEY_L1": "bluetti_bt_lib.bluetooth.encryption.PRIVATE_KEY_L1",
    "باي_موجة_ثالثة_بلويتوث_ينكريبتيون_بوبليك_KEY_K2": "bluetti_bt_lib.bluetooth.encryption.PUBLIC_KEY_K2",
    "باي_موجة_ثالثة_كونست_WRITE_UUID": "bluetti_bt_lib.const.WRITE_UUID",
    "باي_موجة_ثالثة_كونست_نوتيفي_UUID": "bluetti_bt_lib.const.NOTIFY_UUID",
}

IMPORT_MODULES = ['bluetti_bt_lib', 'bluetti_bt_lib.base_devices.base_device_v1', 'bluetti_bt_lib.base_devices.base_device_v2', 'bluetti_bt_lib.base_devices.bluetti_device', 'bluetti_bt_lib.bluetooth', 'bluetti_bt_lib.bluetooth.device_reader', 'bluetti_bt_lib.bluetooth.device_recognizer', 'bluetti_bt_lib.bluetooth.device_writer', 'bluetti_bt_lib.bluetooth.encryption', 'bluetti_bt_lib.const', 'bluetti_bt_lib.devices.ac180', 'bluetti_bt_lib.devices.ac180p', 'bluetti_bt_lib.devices.ac180t', 'bluetti_bt_lib.devices.ac200l', 'bluetti_bt_lib.devices.ac200m', 'bluetti_bt_lib.devices.ac200pl', 'bluetti_bt_lib.devices.ac2a', 'bluetti_bt_lib.devices.ac2p', 'bluetti_bt_lib.devices.ac300', 'bluetti_bt_lib.devices.ac500', 'bluetti_bt_lib.devices.ac50b', 'bluetti_bt_lib.devices.ac60', 'bluetti_bt_lib.devices.ac60p', 'bluetti_bt_lib.devices.ac70', 'bluetti_bt_lib.devices.ac70p', 'bluetti_bt_lib.devices.ap300', 'bluetti_bt_lib.devices.eb3a', 'bluetti_bt_lib.devices.el10', 'bluetti_bt_lib.devices.el100v2', 'bluetti_bt_lib.devices.el30v2', 'bluetti_bt_lib.devices.ep2000', 'bluetti_bt_lib.devices.ep500', 'bluetti_bt_lib.devices.ep500p', 'bluetti_bt_lib.devices.ep600', 'bluetti_bt_lib.devices.ep760', 'bluetti_bt_lib.devices.ep800', 'bluetti_bt_lib.devices.handsfree1', 'bluetti_bt_lib.devices.pr100v2', 'bluetti_bt_lib.devices.pr30v2', 'bluetti_bt_lib.enums.charging_mode', 'bluetti_bt_lib.enums.display_mode', 'bluetti_bt_lib.enums.eco_mode', 'bluetti_bt_lib.enums.frequency_mode', 'bluetti_bt_lib.enums.led_mode', 'bluetti_bt_lib.enums.output_mode', 'bluetti_bt_lib.enums.split_phase_mode', 'bluetti_bt_lib.enums.ups_mode', 'bluetti_bt_lib.fields.BoolField', 'bluetti_bt_lib.fields.BoolFieldNonZero', 'bluetti_bt_lib.fields.DecimalArrayField', 'bluetti_bt_lib.fields.DecimalField', 'bluetti_bt_lib.fields.DeviceField', 'bluetti_bt_lib.fields.EnumField', 'bluetti_bt_lib.fields.FieldName', 'bluetti_bt_lib.fields.FieldUnit', 'bluetti_bt_lib.fields.SelectField', 'bluetti_bt_lib.fields.SerialNumberField', 'bluetti_bt_lib.fields.StringField', 'bluetti_bt_lib.fields.SwapStringField', 'bluetti_bt_lib.fields.SwitchField', 'bluetti_bt_lib.fields.UIntField', 'bluetti_bt_lib.fields.VersionField', 'bluetti_bt_lib.registers.DeviceRegister', 'bluetti_bt_lib.registers.ReadableRegisters', 'bluetti_bt_lib.registers.WriteableRegister', 'bluetti_bt_lib.scripts.bluetti_detect', 'bluetti_bt_lib.scripts.bluetti_parse', 'bluetti_bt_lib.scripts.bluetti_read', 'bluetti_bt_lib.scripts.bluetti_readall', 'bluetti_bt_lib.scripts.bluetti_scan', 'bluetti_bt_lib.scripts.bluetti_write', 'bluetti_bt_lib.scripts.types', 'bluetti_bt_lib.utils.bleak_client_mock', 'bluetti_bt_lib.utils.device_builder', 'bluetti_bt_lib.utils.device_info', 'bluetti_bt_lib.utils.privacy']
IMPORT_CHECK = r"(?<![\w.])(?:bluetti_bt_lib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BLUETTI_BT_LIB_HELP = [
    "# bluetti_bt_lib - مكتبة bluetti_bt_lib للغة APL",
]

_BLUETTI_BT_LIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bluetti_bt_lib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BLUETTI_BT_LIB_CONSTS:
        return BLUETTI_BT_LIB_CONSTS[word]
    if word in BLUETTI_BT_LIB_FUNCS:
        return BLUETTI_BT_LIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BLUETTI_BT_LIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BLUETTI_BT_LIB_TOKEN.sub(_bluetti_bt_lib_replace, text)
