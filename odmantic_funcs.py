"""مولّد تلقائياً — مكتبة odmantic لـ APL.

مكتبة odmantic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية odmantic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ODMANTIC_FUNCS = {
    "ودمانتيك_إعداد_ODM_إعداد_قاموس": "odmantic.config.ODMConfigDict",
    "ودمانتيك_إعداد_فاليدات_إعداد": "odmantic.config.validate_config",
    "ودمانتيك_بسون_أساس_BSON_موديل": "odmantic.bson.BaseBSONModel",
    "ودمانتيك_بسون_بيناري": "odmantic.bson.Binary",
    "ودمانتيك_بسون_ديسيمال_128": "odmantic.bson.Decimal128",
    "ودمانتيك_بسون_ريجيكس": "odmantic.bson.Regex",
    "ودمانتيك_بسون_صحيح_64": "odmantic.bson.Int64",
    "ودمانتيك_بسون_فاليدات_باتيرن_فروم_ريجيكس": "odmantic.bson.validate_pattern_from_regex",
    "ودمانتيك_بسون_فاليدات_باتيرن_فروم_نص": "odmantic.bson.validate_pattern_from_str",
    "ودمانتيك_بسون_فاليدات_ريجيكس_فروم_باتيرن": "odmantic.bson.validate_regex_from_pattern",
    "ودمانتيك_بسون_وبجيكت_يد": "odmantic.bson.ObjectId",
    "ودمانتيك_بسون_ويث_بسون_سيرياليزير": "odmantic.bson.WithBsonSerializer",
    "ودمانتيك_تيبينج_جلب_أول_نوع_ارجومينت_سوبكلاسينج": "odmantic.typing.get_first_type_argument_subclassing",
    "ودمانتيك_تيبينج_هل_نوع_ارجومينت_سوبكلاس": "odmantic.typing.is_type_argument_subclass",
    "ودمانتيك_ريفيرينك_ODM_ريفيرينك_معلومات": "odmantic.reference.ODMReferenceInfo",
    "ودمانتيك_ريفيرينك_ريفيرينك": "odmantic.reference.Reference",
    "ودمانتيك_سيسيون_AIO_ترانساكتيون": "odmantic.session.AIOTransaction",
    "ودمانتيك_سيسيون_AIO_ترانساكتيون_ابورت": "odmantic.session.AIOTransaction.abort",
    "ودمانتيك_سيسيون_AIO_ترانساكتيون_بدء": "odmantic.session.AIOTransaction.start",
    "ودمانتيك_سيسيون_AIO_ترانساكتيون_جلب_دريفير_سيسيون": "odmantic.session.AIOTransaction.get_driver_session",
    "ودمانتيك_سيسيون_AIO_ترانساكتيون_كوميت": "odmantic.session.AIOTransaction.commit",
    "ودمانتيك_سيسيون_AIO_سيسيون": "odmantic.session.AIOSession",
    "ودمانتيك_سيسيون_AIO_سيسيون_أساس": "odmantic.session.AIOSessionBase",
    "ودمانتيك_سيسيون_AIO_سيسيون_أساس_احذف": "odmantic.session.AIOSessionBase.delete",
    "ودمانتيك_سيسيون_AIO_سيسيون_أساس_احذف_2": "odmantic.session.AIOSessionBase.remove",
    "ودمانتيك_سيسيون_AIO_سيسيون_أساس_جد": "odmantic.session.AIOSessionBase.find",
    "ودمانتيك_سيسيون_AIO_سيسيون_أساس_جد_واحد": "odmantic.session.AIOSessionBase.find_one",
    "ودمانتيك_سيسيون_AIO_سيسيون_أساس_ساف": "odmantic.session.AIOSessionBase.save",
    "ودمانتيك_سيسيون_AIO_سيسيون_أساس_ساف_كل": "odmantic.session.AIOSessionBase.save_all",
    "ودمانتيك_سيسيون_AIO_سيسيون_أساس_عدد": "odmantic.session.AIOSessionBase.count",
    "ودمانتيك_سيسيون_AIO_سيسيون_بدء": "odmantic.session.AIOSession.start",
    "ودمانتيك_سيسيون_AIO_سيسيون_ترانساكتيون": "odmantic.session.AIOSession.transaction",
    "ودمانتيك_سيسيون_AIO_سيسيون_جلب_دريفير_سيسيون": "odmantic.session.AIOSession.get_driver_session",
    "ودمانتيك_سيسيون_AIO_سيسيون_نهاية": "odmantic.session.AIOSession.end",
    "ودمانتيك_سيسيون_تزامن_ترانساكتيون": "odmantic.session.SyncTransaction",
    "ودمانتيك_سيسيون_تزامن_ترانساكتيون_ابورت": "odmantic.session.SyncTransaction.abort",
    "ودمانتيك_سيسيون_تزامن_ترانساكتيون_بدء": "odmantic.session.SyncTransaction.start",
    "ودمانتيك_سيسيون_تزامن_ترانساكتيون_جلب_دريفير_سيسيون": "odmantic.session.SyncTransaction.get_driver_session",
    "ودمانتيك_سيسيون_تزامن_ترانساكتيون_كوميت": "odmantic.session.SyncTransaction.commit",
    "ودمانتيك_سيسيون_تزامن_سيسيون": "odmantic.session.SyncSession",
    "ودمانتيك_سيسيون_تزامن_سيسيون_أساس": "odmantic.session.SyncSessionBase",
    "ودمانتيك_سيسيون_تزامن_سيسيون_أساس_احذف": "odmantic.session.SyncSessionBase.delete",
    "ودمانتيك_سيسيون_تزامن_سيسيون_أساس_احذف_2": "odmantic.session.SyncSessionBase.remove",
    "ودمانتيك_سيسيون_تزامن_سيسيون_أساس_جد": "odmantic.session.SyncSessionBase.find",
    "ودمانتيك_سيسيون_تزامن_سيسيون_أساس_جد_واحد": "odmantic.session.SyncSessionBase.find_one",
    "ودمانتيك_سيسيون_تزامن_سيسيون_أساس_ساف": "odmantic.session.SyncSessionBase.save",
    "ودمانتيك_سيسيون_تزامن_سيسيون_أساس_ساف_كل": "odmantic.session.SyncSessionBase.save_all",
    "ودمانتيك_سيسيون_تزامن_سيسيون_أساس_عدد": "odmantic.session.SyncSessionBase.count",
    "ودمانتيك_سيسيون_تزامن_سيسيون_بدء": "odmantic.session.SyncSession.start",
    "ودمانتيك_سيسيون_تزامن_سيسيون_ترانساكتيون": "odmantic.session.SyncSession.transaction",
    "ودمانتيك_سيسيون_تزامن_سيسيون_جلب_دريفير_سيسيون": "odmantic.session.SyncSession.get_driver_session",
    "ودمانتيك_سيسيون_تزامن_سيسيون_نهاية": "odmantic.session.SyncSession.end",
    "ودمانتيك_فهرس_ODM_أساس_فهرس": "odmantic.index.ODMBaseIndex",
    "ودمانتيك_فهرس_ODM_أساس_فهرس_جلب_بيمونجو_فهرس": "odmantic.index.ODMBaseIndex.get_pymongo_index",
    "ودمانتيك_فهرس_ODM_أساس_فهرس_جلب_فهرس_سبيسيفير": "odmantic.index.ODMBaseIndex.get_index_specifier",
    "ودمانتيك_فهرس_ODM_سينجل_فيلد_فهرس": "odmantic.index.ODMSingleFieldIndex",
    "ودمانتيك_فهرس_ODM_سينجل_فيلد_فهرس_جلب_فهرس_سبيسيفير": "odmantic.index.ODMSingleFieldIndex.get_index_specifier",
    "ودمانتيك_فهرس_ODM_كومباوند_فهرس": "odmantic.index.ODMCompoundIndex",
    "ودمانتيك_فهرس_ODM_كومباوند_فهرس_جلب_فهرس_سبيسيفير": "odmantic.index.ODMCompoundIndex.get_index_specifier",
    "ودمانتيك_فهرس_فهرس": "odmantic.index.Index",
    "ودمانتيك_فهرس_فهرس_إلى_ودم_فهرس": "odmantic.index.Index.to_odm_index",
    "ودمانتيك_فيلد_ODM_أساس_فيلد": "odmantic.field.ODMBaseField",
    "ودمانتيك_فيلد_ODM_أساس_فيلد_بيند_بيدانتيك_فيلد": "odmantic.field.ODMBaseField.bind_pydantic_field",
    "ودمانتيك_فيلد_ODM_أساس_فيلد_هل_ريكويريد_ين_دوك": "odmantic.field.ODMBaseField.is_required_in_doc",
    "ودمانتيك_فيلد_ODM_أساس_ينديكسابل_فيلد": "odmantic.field.ODMBaseIndexableField",
    "ودمانتيك_فيلد_ODM_ريفيرينك": "odmantic.field.ODMReference",
    "ودمانتيك_فيلد_ODM_فيلد": "odmantic.field.ODMField",
    "ودمانتيك_فيلد_ODM_فيلد_جلب_افتراضي_يمبورتينج_قيمة": "odmantic.field.ODMField.get_default_importing_value",
    "ودمانتيك_فيلد_ODM_فيلد_معلومات": "odmantic.field.ODMFieldInfo",
    "ودمانتيك_فيلد_ODM_يمبيديد": "odmantic.field.ODMEmbedded",
    "ودمانتيك_فيلد_ODM_يمبيديد_جينيريك": "odmantic.field.ODMEmbeddedGeneric",
    "ودمانتيك_فيلد_فيلد": "odmantic.field.Field",
    "ودمانتيك_فيلد_فيلد_بروكسي": "odmantic.field.FieldProxy",
    "ودمانتيك_فيلد_فيلد_بروكسي_اسك": "odmantic.field.FieldProxy.asc",
    "ودمانتيك_فيلد_فيلد_بروكسي_جت": "odmantic.field.FieldProxy.gt",
    "ودمانتيك_فيلد_فيلد_بروكسي_جت_2": "odmantic.field.FieldProxy.gte",
    "ودمانتيك_فيلد_فيلد_بروكسي_ديسك": "odmantic.field.FieldProxy.desc",
    "ودمانتيك_فيلد_فيلد_بروكسي_طابق": "odmantic.field.FieldProxy.match",
    "ودمانتيك_فيلد_فيلد_بروكسي_لت": "odmantic.field.FieldProxy.lt",
    "ودمانتيك_فيلد_فيلد_بروكسي_لت_2": "odmantic.field.FieldProxy.lte",
    "ودمانتيك_فيلد_فيلد_بروكسي_نوت_ين": "odmantic.field.FieldProxy.not_in",
    "ودمانتيك_فيلد_فيلد_بروكسي_ني": "odmantic.field.FieldProxy.ne",
    "ودمانتيك_فيلد_فيلد_بروكسي_يق": "odmantic.field.FieldProxy.eq",
    "ودمانتيك_فيلد_فيلد_بروكسي_ين": "odmantic.field.FieldProxy.in_",
    "ودمانتيك_فيلد_مفتاح_اسم_بروكسي": "odmantic.field.KeyNameProxy",
    "ودمانتيك_كويري_اسك": "odmantic.query.asc",
    "ودمانتيك_كويري_اند": "odmantic.query.and_",
    "ودمانتيك_كويري_جت": "odmantic.query.gt",
    "ودمانتيك_كويري_جت_2": "odmantic.query.gte",
    "ودمانتيك_كويري_ديسك": "odmantic.query.desc",
    "ودمانتيك_كويري_رتّب_يكسبريسيون": "odmantic.query.SortExpression",
    "ودمانتيك_كويري_طابق": "odmantic.query.match",
    "ودمانتيك_كويري_كويري_يكسبريسيون": "odmantic.query.QueryExpression",
    "ودمانتيك_كويري_لت": "odmantic.query.lt",
    "ودمانتيك_كويري_لت_2": "odmantic.query.lte",
    "ودمانتيك_كويري_نوت_ين": "odmantic.query.not_in",
    "ودمانتيك_كويري_نور": "odmantic.query.nor_",
    "ودمانتيك_كويري_ني": "odmantic.query.ne",
    "ودمانتيك_كويري_ور": "odmantic.query.or_",
    "ودمانتيك_كويري_يق": "odmantic.query.eq",
    "ودمانتيك_كويري_ين": "odmantic.query.in_",
    "ودمانتيك_موديل_أساس_موديل_ميتاكلاس": "odmantic.model.BaseModelMetaclass",
    "ودمانتيك_موديل_جد_دوبليكات_مفتاح": "odmantic.model.find_duplicate_key",
    "ودمانتيك_موديل_شاولد_تاوتش_فيلد": "odmantic.model.should_touch_field",
    "ودمانتيك_موديل_فاليدات_نوع": "odmantic.model.validate_type",
    "ودمانتيك_موديل_موديل": "odmantic.model.Model",
    "ودمانتيك_موديل_موديل_حدّث": "odmantic.model.Model.update",
    "ودمانتيك_موديل_موديل_موديل_حدّث": "odmantic.model.Model.model_update",
    "ودمانتيك_موديل_موديل_ميتاكلاس": "odmantic.model.ModelMetaclass",
    "ودمانتيك_موديل_هل_نوع_فوربيدين": "odmantic.model.is_type_forbidden",
    "ودمانتيك_موديل_هل_نوع_موتابل": "odmantic.model.is_type_mutable",
    "ودمانتيك_موديل_يمبيديد_موديل": "odmantic.model.EmbeddedModel",
    "ودمانتيك_موديل_يمبيديد_موديل_ميتاكلاس": "odmantic.model.EmbeddedModelMetaclass",
    "ودمانتيك_وتيلس_إلى_سناك_كاس": "odmantic.utils.to_snake_case",
    "ودمانتيك_وتيلس_ريس_عند_ينفاليد_كوليكتيون_اسم": "odmantic.utils.raise_on_invalid_collection_name",
    "ودمانتيك_وتيلس_ريس_عند_ينفاليد_مفتاح_اسم": "odmantic.utils.raise_on_invalid_key_name",
    "ودمانتيك_وتيلس_هل_دوندير": "odmantic.utils.is_dunder",
    "ودمانتيك_وتيلس_ونديفينيد": "odmantic.utils.Undefined",
    "ودمانتيك_يكسيبتيونس_OD_مانتيك_كوستوم_خطأ": "odmantic.exceptions.ODManticCustomError",
    "ودمانتيك_يكسيبتيونس_أساس_ينجين_استثناء": "odmantic.exceptions.BaseEngineException",
    "ودمانتيك_يكسيبتيونس_دوبليكات_مفتاح_خطأ": "odmantic.exceptions.DuplicateKeyError",
    "ودمانتيك_يكسيبتيونس_دوكومينت_بارسينج_خطأ": "odmantic.exceptions.DocumentParsingError",
    "ودمانتيك_يكسيبتيونس_دوكومينت_نوت_فاوند_خطأ": "odmantic.exceptions.DocumentNotFoundError",
    "ودمانتيك_يكسيبتيونس_ريفيرينسيد_دوكومينت_نوت_فاوند_خطأ": "odmantic.exceptions.ReferencedDocumentNotFoundError",
    "ودمانتيك_يكسيبتيونس_مفتاح_نوت_فاوند_ين_دوكومينت_خطأ": "odmantic.exceptions.KeyNotFoundInDocumentError",
    "ودمانتيك_يكسيبتيونس_ينكوريكت_جينيريك_يمبيديد_موديل_قيمة": "odmantic.exceptions.IncorrectGenericEmbeddedModelValue",
    "ودمانتيك_ينجين_AIO_كورسور": "odmantic.engine.AIOCursor",
    "ودمانتيك_ينجين_AIO_ينجين": "odmantic.engine.AIOEngine",
    "ودمانتيك_ينجين_AIO_ينجين_احذف": "odmantic.engine.AIOEngine.delete",
    "ودمانتيك_ينجين_AIO_ينجين_احذف_2": "odmantic.engine.AIOEngine.remove",
    "ودمانتيك_ينجين_AIO_ينجين_ترانساكتيون": "odmantic.engine.AIOEngine.transaction",
    "ودمانتيك_ينجين_AIO_ينجين_جد": "odmantic.engine.AIOEngine.find",
    "ودمانتيك_ينجين_AIO_ينجين_جد_واحد": "odmantic.engine.AIOEngine.find_one",
    "ودمانتيك_ينجين_AIO_ينجين_جلب_كوليكتيون": "odmantic.engine.AIOEngine.get_collection",
    "ودمانتيك_ينجين_AIO_ينجين_ساف": "odmantic.engine.AIOEngine.save",
    "ودمانتيك_ينجين_AIO_ينجين_ساف_كل": "odmantic.engine.AIOEngine.save_all",
    "ودمانتيك_ينجين_AIO_ينجين_سيسيون": "odmantic.engine.AIOEngine.session",
    "ودمانتيك_ينجين_AIO_ينجين_عدد": "odmantic.engine.AIOEngine.count",
    "ودمانتيك_ينجين_AIO_ينجين_كونفيجور_داتاباس": "odmantic.engine.AIOEngine.configure_database",
    "ودمانتيك_ينجين_أساس_كورسور": "odmantic.engine.BaseCursor",
    "ودمانتيك_ينجين_أساس_ينجين": "odmantic.engine.BaseEngine",
    "ودمانتيك_ينجين_تزامن_كورسور": "odmantic.engine.SyncCursor",
    "ودمانتيك_ينجين_تزامن_ينجين": "odmantic.engine.SyncEngine",
    "ودمانتيك_ينجين_تزامن_ينجين_احذف": "odmantic.engine.SyncEngine.delete",
    "ودمانتيك_ينجين_تزامن_ينجين_احذف_2": "odmantic.engine.SyncEngine.remove",
    "ودمانتيك_ينجين_تزامن_ينجين_ترانساكتيون": "odmantic.engine.SyncEngine.transaction",
    "ودمانتيك_ينجين_تزامن_ينجين_جد": "odmantic.engine.SyncEngine.find",
    "ودمانتيك_ينجين_تزامن_ينجين_جد_واحد": "odmantic.engine.SyncEngine.find_one",
    "ودمانتيك_ينجين_تزامن_ينجين_جلب_كوليكتيون": "odmantic.engine.SyncEngine.get_collection",
    "ودمانتيك_ينجين_تزامن_ينجين_ساف": "odmantic.engine.SyncEngine.save",
    "ودمانتيك_ينجين_تزامن_ينجين_ساف_كل": "odmantic.engine.SyncEngine.save_all",
    "ودمانتيك_ينجين_تزامن_ينجين_سيسيون": "odmantic.engine.SyncEngine.session",
    "ودمانتيك_ينجين_تزامن_ينجين_عدد": "odmantic.engine.SyncEngine.count",
    "ودمانتيك_ينجين_تزامن_ينجين_كونفيجور_داتاباس": "odmantic.engine.SyncEngine.configure_database",
}

ODMANTIC_CONSTS = {
    "ودمانتيك_إعداد_TYPE_تشيكينج": "odmantic.config.TYPE_CHECKING",
    "ودمانتيك_تيبينج_TYPE_تشيكينج": "odmantic.typing.TYPE_CHECKING",
    "ودمانتيك_فيلد_TYPE_تشيكينج": "odmantic.field.TYPE_CHECKING",
    "ودمانتيك_كويري_TYPE_تشيكينج": "odmantic.query.TYPE_CHECKING",
    "ودمانتيك_موديل_TYPE_تشيكينج": "odmantic.model.TYPE_CHECKING",
    "ودمانتيك_يكسيبتيونس_TYPE_تشيكينج": "odmantic.exceptions.TYPE_CHECKING",
}

IMPORT_MODULES = ['odmantic', 'odmantic.bson', 'odmantic.config', 'odmantic.engine', 'odmantic.exceptions', 'odmantic.field', 'odmantic.index', 'odmantic.model', 'odmantic.query', 'odmantic.reference', 'odmantic.session', 'odmantic.typing', 'odmantic.utils']
IMPORT_CHECK = r"(?<![\w.])(?:odmantic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ODMANTIC_HELP = [
    "# odmantic - مكتبة odmantic للغة APL",
]

_ODMANTIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _odmantic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ODMANTIC_CONSTS:
        return ODMANTIC_CONSTS[word]
    if word in ODMANTIC_FUNCS:
        return ODMANTIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ODMANTIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ODMANTIC_TOKEN.sub(_odmantic_replace, text)
