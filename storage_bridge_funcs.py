"""مولّد تلقائياً — مكتبة storage_bridge لـ APL.

مكتبة storage_bridge للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية storage_bridge، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STORAGE_BRIDGE_FUNCS = {
    "مكتبة_اسينتشرو_لوكال_اسينك_لوكال_ستوراج": "storage_bridge.asynchro.local.AsyncLocalStorage",
    "مكتبة_اسينتشرو_لوكال_اسينك_لوكال_ستوراج_اسينك_دونلود": "storage_bridge.asynchro.local.AsyncLocalStorage.async_download",
    "مكتبة_اسينتشرو_لوكال_اسينك_لوكال_ستوراج_اسينك_قائمة_فيليس": "storage_bridge.asynchro.local.AsyncLocalStorage.async_list_files",
    "مكتبة_اسينتشرو_لوكال_اسينك_لوكال_ستوراج_اسينك_وبلود": "storage_bridge.asynchro.local.AsyncLocalStorage.async_upload",
    "مكتبة_تزامن_س_3_S_3_ستوراج": "storage_bridge.sync.s3.S3Storage",
    "مكتبة_تزامن_س_3_S_3_ستوراج_دونلود": "storage_bridge.sync.s3.S3Storage.download",
    "مكتبة_تزامن_س_3_S_3_ستوراج_وبلود": "storage_bridge.sync.s3.S3Storage.upload",
    "مكتبة_تزامن_لوكال_لوكال_ستوراج": "storage_bridge.sync.local.LocalStorage",
    "مكتبة_تزامن_لوكال_لوكال_ستوراج_دونلود": "storage_bridge.sync.local.LocalStorage.download",
    "مكتبة_تزامن_لوكال_لوكال_ستوراج_قائمة_فيليس": "storage_bridge.sync.local.LocalStorage.list_files",
    "مكتبة_تزامن_لوكال_لوكال_ستوراج_وبلود": "storage_bridge.sync.local.LocalStorage.upload",
    "مكتبة_تيبيكلاس_اسينكستوراج_اسينك_ستوراج": "storage_bridge.typeclass.asyncstorage.AsyncStorage",
    "مكتبة_تيبيكلاس_اسينكستوراج_اسينك_ستوراج_اسينك_دونلود": "storage_bridge.typeclass.asyncstorage.AsyncStorage.async_download",
    "مكتبة_تيبيكلاس_اسينكستوراج_اسينك_ستوراج_اسينك_قائمة_فيليس": "storage_bridge.typeclass.asyncstorage.AsyncStorage.async_list_files",
    "مكتبة_تيبيكلاس_ستوراج_ستوراج": "storage_bridge.typeclass.storage.Storage",
    "مكتبة_تيبيكلاس_ستوراج_ستوراج_دونلود": "storage_bridge.typeclass.storage.Storage.download",
    "مكتبة_تيبيكلاس_ستوراج_ستوراج_وبلود": "storage_bridge.typeclass.storage.Storage.upload",
}

STORAGE_BRIDGE_CONSTS = {
}

IMPORT_MODULES = ['storage_bridge', 'storage_bridge.asynchro.local', 'storage_bridge.sync.local', 'storage_bridge.sync.s3', 'storage_bridge.typeclass.asyncstorage', 'storage_bridge.typeclass.storage']
IMPORT_CHECK = r"(?<![\w.])(?:storage_bridge)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STORAGE_BRIDGE_HELP = [
    "# storage_bridge - مكتبة storage_bridge للغة APL",
]

_STORAGE_BRIDGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _storage_bridge_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STORAGE_BRIDGE_CONSTS:
        return STORAGE_BRIDGE_CONSTS[word]
    if word in STORAGE_BRIDGE_FUNCS:
        return STORAGE_BRIDGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STORAGE_BRIDGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STORAGE_BRIDGE_TOKEN.sub(_storage_bridge_replace, text)
