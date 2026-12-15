# مكتبة odmantic للغة APL

مكتبة odmantic للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `odmantic`.

## التثبيت

```
عمار مكتبة تحميل odmantic
```

أو من داخل مشروعك:

```apl
استورد odmantic
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `odmantic`، فلازم تكون متسطبة:

```
pip install odmantic
```

## الكلمات اللي بتضيفها

**160 عنصراً عربياً** (الدوال: 154، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ودمانتيك_إعداد_ODM_إعداد_قاموس` | `odmantic.config.ODMConfigDict` | دالة |
| `ودمانتيك_إعداد_فاليدات_إعداد` | `odmantic.config.validate_config` | دالة |
| `ودمانتيك_بسون_أساس_BSON_موديل` | `odmantic.bson.BaseBSONModel` | دالة |
| `ودمانتيك_بسون_بيناري` | `odmantic.bson.Binary` | دالة |
| `ودمانتيك_بسون_ديسيمال_128` | `odmantic.bson.Decimal128` | دالة |
| `ودمانتيك_بسون_ريجيكس` | `odmantic.bson.Regex` | دالة |
| `ودمانتيك_بسون_صحيح_64` | `odmantic.bson.Int64` | دالة |
| `ودمانتيك_بسون_فاليدات_باتيرن_فروم_ريجيكس` | `odmantic.bson.validate_pattern_from_regex` | دالة |
| `ودمانتيك_بسون_فاليدات_باتيرن_فروم_نص` | `odmantic.bson.validate_pattern_from_str` | دالة |
| `ودمانتيك_بسون_فاليدات_ريجيكس_فروم_باتيرن` | `odmantic.bson.validate_regex_from_pattern` | دالة |
| `ودمانتيك_بسون_وبجيكت_يد` | `odmantic.bson.ObjectId` | دالة |
| `ودمانتيك_بسون_ويث_بسون_سيرياليزير` | `odmantic.bson.WithBsonSerializer` | دالة |
| `ودمانتيك_تيبينج_جلب_أول_نوع_ارجومينت_سوبكلاسينج` | `odmantic.typing.get_first_type_argument_subclassing` | دالة |
| `ودمانتيك_تيبينج_هل_نوع_ارجومينت_سوبكلاس` | `odmantic.typing.is_type_argument_subclass` | دالة |
| `ودمانتيك_ريفيرينك_ODM_ريفيرينك_معلومات` | `odmantic.reference.ODMReferenceInfo` | دالة |
| `ودمانتيك_ريفيرينك_ريفيرينك` | `odmantic.reference.Reference` | دالة |
| `ودمانتيك_سيسيون_AIO_ترانساكتيون` | `odmantic.session.AIOTransaction` | دالة |
| `ودمانتيك_سيسيون_AIO_ترانساكتيون_ابورت` | `odmantic.session.AIOTransaction.abort` | دالة |
| `ودمانتيك_سيسيون_AIO_ترانساكتيون_بدء` | `odmantic.session.AIOTransaction.start` | دالة |
| `ودمانتيك_سيسيون_AIO_ترانساكتيون_جلب_دريفير_سيسيون` | `odmantic.session.AIOTransaction.get_driver_session` | دالة |
| `ودمانتيك_سيسيون_AIO_ترانساكتيون_كوميت` | `odmantic.session.AIOTransaction.commit` | دالة |
| `ودمانتيك_سيسيون_AIO_سيسيون` | `odmantic.session.AIOSession` | دالة |
| `ودمانتيك_سيسيون_AIO_سيسيون_أساس` | `odmantic.session.AIOSessionBase` | دالة |
| `ودمانتيك_سيسيون_AIO_سيسيون_أساس_احذف` | `odmantic.session.AIOSessionBase.delete` | دالة |
| `ودمانتيك_سيسيون_AIO_سيسيون_أساس_احذف_2` | `odmantic.session.AIOSessionBase.remove` | دالة |
| `ودمانتيك_سيسيون_AIO_سيسيون_أساس_جد` | `odmantic.session.AIOSessionBase.find` | دالة |
| `ودمانتيك_سيسيون_AIO_سيسيون_أساس_جد_واحد` | `odmantic.session.AIOSessionBase.find_one` | دالة |
| `ودمانتيك_سيسيون_AIO_سيسيون_أساس_ساف` | `odmantic.session.AIOSessionBase.save` | دالة |
| `ودمانتيك_سيسيون_AIO_سيسيون_أساس_ساف_كل` | `odmantic.session.AIOSessionBase.save_all` | دالة |
| `ودمانتيك_سيسيون_AIO_سيسيون_أساس_عدد` | `odmantic.session.AIOSessionBase.count` | دالة |
| `ودمانتيك_سيسيون_AIO_سيسيون_بدء` | `odmantic.session.AIOSession.start` | دالة |
| `ودمانتيك_سيسيون_AIO_سيسيون_ترانساكتيون` | `odmantic.session.AIOSession.transaction` | دالة |
| `ودمانتيك_سيسيون_AIO_سيسيون_جلب_دريفير_سيسيون` | `odmantic.session.AIOSession.get_driver_session` | دالة |
| `ودمانتيك_سيسيون_AIO_سيسيون_نهاية` | `odmantic.session.AIOSession.end` | دالة |
| `ودمانتيك_سيسيون_تزامن_ترانساكتيون` | `odmantic.session.SyncTransaction` | دالة |
| `ودمانتيك_سيسيون_تزامن_ترانساكتيون_ابورت` | `odmantic.session.SyncTransaction.abort` | دالة |
| `ودمانتيك_سيسيون_تزامن_ترانساكتيون_بدء` | `odmantic.session.SyncTransaction.start` | دالة |
| `ودمانتيك_سيسيون_تزامن_ترانساكتيون_جلب_دريفير_سيسيون` | `odmantic.session.SyncTransaction.get_driver_session` | دالة |
| `ودمانتيك_سيسيون_تزامن_ترانساكتيون_كوميت` | `odmantic.session.SyncTransaction.commit` | دالة |
| `ودمانتيك_سيسيون_تزامن_سيسيون` | `odmantic.session.SyncSession` | دالة |
| `ودمانتيك_سيسيون_تزامن_سيسيون_أساس` | `odmantic.session.SyncSessionBase` | دالة |
| `ودمانتيك_سيسيون_تزامن_سيسيون_أساس_احذف` | `odmantic.session.SyncSessionBase.delete` | دالة |
| `ودمانتيك_سيسيون_تزامن_سيسيون_أساس_احذف_2` | `odmantic.session.SyncSessionBase.remove` | دالة |
| `ودمانتيك_سيسيون_تزامن_سيسيون_أساس_جد` | `odmantic.session.SyncSessionBase.find` | دالة |
| `ودمانتيك_سيسيون_تزامن_سيسيون_أساس_جد_واحد` | `odmantic.session.SyncSessionBase.find_one` | دالة |
| `ودمانتيك_سيسيون_تزامن_سيسيون_أساس_ساف` | `odmantic.session.SyncSessionBase.save` | دالة |
| `ودمانتيك_سيسيون_تزامن_سيسيون_أساس_ساف_كل` | `odmantic.session.SyncSessionBase.save_all` | دالة |
| `ودمانتيك_سيسيون_تزامن_سيسيون_أساس_عدد` | `odmantic.session.SyncSessionBase.count` | دالة |
| `ودمانتيك_سيسيون_تزامن_سيسيون_بدء` | `odmantic.session.SyncSession.start` | دالة |
| `ودمانتيك_سيسيون_تزامن_سيسيون_ترانساكتيون` | `odmantic.session.SyncSession.transaction` | دالة |
| `ودمانتيك_سيسيون_تزامن_سيسيون_جلب_دريفير_سيسيون` | `odmantic.session.SyncSession.get_driver_session` | دالة |
| `ودمانتيك_سيسيون_تزامن_سيسيون_نهاية` | `odmantic.session.SyncSession.end` | دالة |
| `ودمانتيك_فهرس_ODM_أساس_فهرس` | `odmantic.index.ODMBaseIndex` | دالة |
| `ودمانتيك_فهرس_ODM_أساس_فهرس_جلب_بيمونجو_فهرس` | `odmantic.index.ODMBaseIndex.get_pymongo_index` | دالة |
| `ودمانتيك_فهرس_ODM_أساس_فهرس_جلب_فهرس_سبيسيفير` | `odmantic.index.ODMBaseIndex.get_index_specifier` | دالة |
| `ودمانتيك_فهرس_ODM_سينجل_فيلد_فهرس` | `odmantic.index.ODMSingleFieldIndex` | دالة |
| `ودمانتيك_فهرس_ODM_سينجل_فيلد_فهرس_جلب_فهرس_سبيسيفير` | `odmantic.index.ODMSingleFieldIndex.get_index_specifier` | دالة |
| `ودمانتيك_فهرس_ODM_كومباوند_فهرس` | `odmantic.index.ODMCompoundIndex` | دالة |
| `ودمانتيك_فهرس_ODM_كومباوند_فهرس_جلب_فهرس_سبيسيفير` | `odmantic.index.ODMCompoundIndex.get_index_specifier` | دالة |
| `ودمانتيك_فهرس_فهرس` | `odmantic.index.Index` | دالة |
| `ودمانتيك_فهرس_فهرس_إلى_ودم_فهرس` | `odmantic.index.Index.to_odm_index` | دالة |
| `ودمانتيك_فيلد_ODM_أساس_فيلد` | `odmantic.field.ODMBaseField` | دالة |
| `ودمانتيك_فيلد_ODM_أساس_فيلد_بيند_بيدانتيك_فيلد` | `odmantic.field.ODMBaseField.bind_pydantic_field` | دالة |
| `ودمانتيك_فيلد_ODM_أساس_فيلد_هل_ريكويريد_ين_دوك` | `odmantic.field.ODMBaseField.is_required_in_doc` | دالة |
| `ودمانتيك_فيلد_ODM_أساس_ينديكسابل_فيلد` | `odmantic.field.ODMBaseIndexableField` | دالة |
| `ودمانتيك_فيلد_ODM_ريفيرينك` | `odmantic.field.ODMReference` | دالة |
| `ودمانتيك_فيلد_ODM_فيلد` | `odmantic.field.ODMField` | دالة |
| `ودمانتيك_فيلد_ODM_فيلد_جلب_افتراضي_يمبورتينج_قيمة` | `odmantic.field.ODMField.get_default_importing_value` | دالة |
| `ودمانتيك_فيلد_ODM_فيلد_معلومات` | `odmantic.field.ODMFieldInfo` | دالة |
| `ودمانتيك_فيلد_ODM_يمبيديد` | `odmantic.field.ODMEmbedded` | دالة |
| `ودمانتيك_فيلد_ODM_يمبيديد_جينيريك` | `odmantic.field.ODMEmbeddedGeneric` | دالة |
| `ودمانتيك_فيلد_فيلد` | `odmantic.field.Field` | دالة |
| `ودمانتيك_فيلد_فيلد_بروكسي` | `odmantic.field.FieldProxy` | دالة |
| `ودمانتيك_فيلد_فيلد_بروكسي_اسك` | `odmantic.field.FieldProxy.asc` | دالة |
| `ودمانتيك_فيلد_فيلد_بروكسي_جت` | `odmantic.field.FieldProxy.gt` | دالة |
| `ودمانتيك_فيلد_فيلد_بروكسي_جت_2` | `odmantic.field.FieldProxy.gte` | دالة |
| `ودمانتيك_فيلد_فيلد_بروكسي_ديسك` | `odmantic.field.FieldProxy.desc` | دالة |
| `ودمانتيك_فيلد_فيلد_بروكسي_طابق` | `odmantic.field.FieldProxy.match` | دالة |
| `ودمانتيك_فيلد_فيلد_بروكسي_لت` | `odmantic.field.FieldProxy.lt` | دالة |
| `ودمانتيك_فيلد_فيلد_بروكسي_لت_2` | `odmantic.field.FieldProxy.lte` | دالة |
| `ودمانتيك_فيلد_فيلد_بروكسي_نوت_ين` | `odmantic.field.FieldProxy.not_in` | دالة |
| `ودمانتيك_فيلد_فيلد_بروكسي_ني` | `odmantic.field.FieldProxy.ne` | دالة |
| `ودمانتيك_فيلد_فيلد_بروكسي_يق` | `odmantic.field.FieldProxy.eq` | دالة |
| `ودمانتيك_فيلد_فيلد_بروكسي_ين` | `odmantic.field.FieldProxy.in_` | دالة |
| `ودمانتيك_فيلد_مفتاح_اسم_بروكسي` | `odmantic.field.KeyNameProxy` | دالة |
| `ودمانتيك_كويري_اسك` | `odmantic.query.asc` | دالة |
| `ودمانتيك_كويري_اند` | `odmantic.query.and_` | دالة |
| `ودمانتيك_كويري_جت` | `odmantic.query.gt` | دالة |
| `ودمانتيك_كويري_جت_2` | `odmantic.query.gte` | دالة |
| `ودمانتيك_كويري_ديسك` | `odmantic.query.desc` | دالة |
| `ودمانتيك_كويري_رتّب_يكسبريسيون` | `odmantic.query.SortExpression` | دالة |
| `ودمانتيك_كويري_طابق` | `odmantic.query.match` | دالة |
| `ودمانتيك_كويري_كويري_يكسبريسيون` | `odmantic.query.QueryExpression` | دالة |
| `ودمانتيك_كويري_لت` | `odmantic.query.lt` | دالة |
| `ودمانتيك_كويري_لت_2` | `odmantic.query.lte` | دالة |
| `ودمانتيك_كويري_نوت_ين` | `odmantic.query.not_in` | دالة |
| `ودمانتيك_كويري_نور` | `odmantic.query.nor_` | دالة |
| `ودمانتيك_كويري_ني` | `odmantic.query.ne` | دالة |
| `ودمانتيك_كويري_ور` | `odmantic.query.or_` | دالة |
| `ودمانتيك_كويري_يق` | `odmantic.query.eq` | دالة |
| `ودمانتيك_كويري_ين` | `odmantic.query.in_` | دالة |
| `ودمانتيك_موديل_أساس_موديل_ميتاكلاس` | `odmantic.model.BaseModelMetaclass` | دالة |
| `ودمانتيك_موديل_جد_دوبليكات_مفتاح` | `odmantic.model.find_duplicate_key` | دالة |
| `ودمانتيك_موديل_شاولد_تاوتش_فيلد` | `odmantic.model.should_touch_field` | دالة |
| `ودمانتيك_موديل_فاليدات_نوع` | `odmantic.model.validate_type` | دالة |
| `ودمانتيك_موديل_موديل` | `odmantic.model.Model` | دالة |
| `ودمانتيك_موديل_موديل_حدّث` | `odmantic.model.Model.update` | دالة |
| `ودمانتيك_موديل_موديل_موديل_حدّث` | `odmantic.model.Model.model_update` | دالة |
| `ودمانتيك_موديل_موديل_ميتاكلاس` | `odmantic.model.ModelMetaclass` | دالة |
| `ودمانتيك_موديل_هل_نوع_فوربيدين` | `odmantic.model.is_type_forbidden` | دالة |
| `ودمانتيك_موديل_هل_نوع_موتابل` | `odmantic.model.is_type_mutable` | دالة |
| `ودمانتيك_موديل_يمبيديد_موديل` | `odmantic.model.EmbeddedModel` | دالة |
| `ودمانتيك_موديل_يمبيديد_موديل_ميتاكلاس` | `odmantic.model.EmbeddedModelMetaclass` | دالة |
| `ودمانتيك_وتيلس_إلى_سناك_كاس` | `odmantic.utils.to_snake_case` | دالة |
| `ودمانتيك_وتيلس_ريس_عند_ينفاليد_كوليكتيون_اسم` | `odmantic.utils.raise_on_invalid_collection_name` | دالة |
| `ودمانتيك_وتيلس_ريس_عند_ينفاليد_مفتاح_اسم` | `odmantic.utils.raise_on_invalid_key_name` | دالة |
| `ودمانتيك_وتيلس_هل_دوندير` | `odmantic.utils.is_dunder` | دالة |
| `ودمانتيك_وتيلس_ونديفينيد` | `odmantic.utils.Undefined` | دالة |
| `ودمانتيك_يكسيبتيونس_OD_مانتيك_كوستوم_خطأ` | `odmantic.exceptions.ODManticCustomError` | دالة |
| `ودمانتيك_يكسيبتيونس_أساس_ينجين_استثناء` | `odmantic.exceptions.BaseEngineException` | دالة |
| `ودمانتيك_يكسيبتيونس_دوبليكات_مفتاح_خطأ` | `odmantic.exceptions.DuplicateKeyError` | دالة |
| `ودمانتيك_يكسيبتيونس_دوكومينت_بارسينج_خطأ` | `odmantic.exceptions.DocumentParsingError` | دالة |
| `ودمانتيك_يكسيبتيونس_دوكومينت_نوت_فاوند_خطأ` | `odmantic.exceptions.DocumentNotFoundError` | دالة |
| `ودمانتيك_يكسيبتيونس_ريفيرينسيد_دوكومينت_نوت_فاوند_خطأ` | `odmantic.exceptions.ReferencedDocumentNotFoundError` | دالة |
| `ودمانتيك_يكسيبتيونس_مفتاح_نوت_فاوند_ين_دوكومينت_خطأ` | `odmantic.exceptions.KeyNotFoundInDocumentError` | دالة |
| `ودمانتيك_يكسيبتيونس_ينكوريكت_جينيريك_يمبيديد_موديل_قيمة` | `odmantic.exceptions.IncorrectGenericEmbeddedModelValue` | دالة |
| `ودمانتيك_ينجين_AIO_كورسور` | `odmantic.engine.AIOCursor` | دالة |
| `ودمانتيك_ينجين_AIO_ينجين` | `odmantic.engine.AIOEngine` | دالة |
| `ودمانتيك_ينجين_AIO_ينجين_احذف` | `odmantic.engine.AIOEngine.delete` | دالة |
| `ودمانتيك_ينجين_AIO_ينجين_احذف_2` | `odmantic.engine.AIOEngine.remove` | دالة |
| `ودمانتيك_ينجين_AIO_ينجين_ترانساكتيون` | `odmantic.engine.AIOEngine.transaction` | دالة |
| `ودمانتيك_ينجين_AIO_ينجين_جد` | `odmantic.engine.AIOEngine.find` | دالة |
| `ودمانتيك_ينجين_AIO_ينجين_جد_واحد` | `odmantic.engine.AIOEngine.find_one` | دالة |
| `ودمانتيك_ينجين_AIO_ينجين_جلب_كوليكتيون` | `odmantic.engine.AIOEngine.get_collection` | دالة |
| `ودمانتيك_ينجين_AIO_ينجين_ساف` | `odmantic.engine.AIOEngine.save` | دالة |
| `ودمانتيك_ينجين_AIO_ينجين_ساف_كل` | `odmantic.engine.AIOEngine.save_all` | دالة |
| `ودمانتيك_ينجين_AIO_ينجين_سيسيون` | `odmantic.engine.AIOEngine.session` | دالة |
| `ودمانتيك_ينجين_AIO_ينجين_عدد` | `odmantic.engine.AIOEngine.count` | دالة |
| `ودمانتيك_ينجين_AIO_ينجين_كونفيجور_داتاباس` | `odmantic.engine.AIOEngine.configure_database` | دالة |
| `ودمانتيك_ينجين_أساس_كورسور` | `odmantic.engine.BaseCursor` | دالة |
| `ودمانتيك_ينجين_أساس_ينجين` | `odmantic.engine.BaseEngine` | دالة |
| `ودمانتيك_ينجين_تزامن_كورسور` | `odmantic.engine.SyncCursor` | دالة |
| `ودمانتيك_ينجين_تزامن_ينجين` | `odmantic.engine.SyncEngine` | دالة |
| `ودمانتيك_ينجين_تزامن_ينجين_احذف` | `odmantic.engine.SyncEngine.delete` | دالة |
| `ودمانتيك_ينجين_تزامن_ينجين_احذف_2` | `odmantic.engine.SyncEngine.remove` | دالة |
| `ودمانتيك_ينجين_تزامن_ينجين_ترانساكتيون` | `odmantic.engine.SyncEngine.transaction` | دالة |
| `ودمانتيك_ينجين_تزامن_ينجين_جد` | `odmantic.engine.SyncEngine.find` | دالة |
| `ودمانتيك_ينجين_تزامن_ينجين_جد_واحد` | `odmantic.engine.SyncEngine.find_one` | دالة |
| `ودمانتيك_ينجين_تزامن_ينجين_جلب_كوليكتيون` | `odmantic.engine.SyncEngine.get_collection` | دالة |
| `ودمانتيك_ينجين_تزامن_ينجين_ساف` | `odmantic.engine.SyncEngine.save` | دالة |
| `ودمانتيك_ينجين_تزامن_ينجين_ساف_كل` | `odmantic.engine.SyncEngine.save_all` | دالة |
| `ودمانتيك_ينجين_تزامن_ينجين_سيسيون` | `odmantic.engine.SyncEngine.session` | دالة |
| `ودمانتيك_ينجين_تزامن_ينجين_عدد` | `odmantic.engine.SyncEngine.count` | دالة |
| `ودمانتيك_ينجين_تزامن_ينجين_كونفيجور_داتاباس` | `odmantic.engine.SyncEngine.configure_database` | دالة |
| `ودمانتيك_إعداد_TYPE_تشيكينج` | `odmantic.config.TYPE_CHECKING` | ثابت |
| `ودمانتيك_تيبينج_TYPE_تشيكينج` | `odmantic.typing.TYPE_CHECKING` | ثابت |
| `ودمانتيك_فيلد_TYPE_تشيكينج` | `odmantic.field.TYPE_CHECKING` | ثابت |
| `ودمانتيك_كويري_TYPE_تشيكينج` | `odmantic.query.TYPE_CHECKING` | ثابت |
| `ودمانتيك_موديل_TYPE_تشيكينج` | `odmantic.model.TYPE_CHECKING` | ثابت |
| `ودمانتيك_يكسيبتيونس_TYPE_تشيكينج` | `odmantic.exceptions.TYPE_CHECKING` | ثابت |
