# مكتبة trakit للغة APL

مكتبة trakit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `trakit`.

## التثبيت

```
عمار مكتبة تحميل trakit
```

أو من داخل مشروعك:

```apl
استورد trakit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `trakit`، فلازم تكون متسطبة:

```
pip install trakit
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 31، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تراكيت_إعداد_إعداد` | `trakit.config.Config` | دالة |
| `تراكيت_ابي_تراك_يت_ابي` | `trakit.api.TrakItApi` | دالة |
| `تراكيت_ابي_تراك_يت_ابي_تراكيت` | `trakit.api.TrakItApi.trakit` | دالة |
| `تراكيت_ابي_تراكيت` | `trakit.api.trakit` | دالة |
| `تراكيت_باتيرنس_احذف_كلمة_نوت_عند_بدء_ور_التالي_إلى_لانجواج` | `trakit.patterns.RemoveWordNotAtStartOrNextToLanguage` | دالة |
| `تراكيت_باتيرنس_احذف_كلمة_نوت_عند_بدء_ور_التالي_إلى_لانجواج_وهين` | `trakit.patterns.RemoveWordNotAtStartOrNextToLanguage.when` | دالة |
| `تراكيت_باتيرنس_احذف_كود_ويثاوت_لانجواج` | `trakit.patterns.RemoveCodeWithoutLanguage` | دالة |
| `تراكيت_باتيرنس_احذف_كود_ويثاوت_لانجواج_وهين` | `trakit.patterns.RemoveCodeWithoutLanguage.when` | دالة |
| `تراكيت_باتيرنس_كونفيجور` | `trakit.patterns.configure` | دالة |
| `تراكيت_كلمات_إلى_توافيق` | `trakit.words.to_combinations` | دالة |
| `تراكيت_كلمات_إلى_سينتينك` | `trakit.words.to_sentence` | دالة |
| `تراكيت_كلمات_إلى_طابق` | `trakit.words.to_match` | دالة |
| `تراكيت_كلمات_إلى_كلمات` | `trakit.words.to_words` | دالة |
| `تراكيت_كلمات_بلانك` | `trakit.words.blank` | دالة |
| `تراكيت_كلمات_بلانك_أساس_اسم_اند_يكستينسيون` | `trakit.words.blank_base_name_and_extension` | دالة |
| `تراكيت_كلمات_بلانك_تيتشنيكال_تيرمس` | `trakit.words.blank_technical_terms` | دالة |
| `تراكيت_كلمات_بلانك_ريليس_ناميس` | `trakit.words.blank_release_names` | دالة |
| `تراكيت_كلمات_بلانك_طابق` | `trakit.words.blank_match` | دالة |
| `تراكيت_كونتيكست_كونتيكست` | `trakit.context.Context` | دالة |
| `تراكيت_كونتيكست_كونتيكست_اكسيبت` | `trakit.context.Context.accept` | دالة |
| `تراكيت_كونفيرتيرس_كاونتري_جويس_كاونتري_كونفيرتير` | `trakit.converters.country.GuessCountryConverter` | دالة |
| `تراكيت_كونفيرتيرس_كاونتري_جويس_كاونتري_كونفيرتير_اعكس` | `trakit.converters.country.GuessCountryConverter.reverse` | دالة |
| `تراكيت_كونفيرتيرس_كاونتري_جويس_كاونتري_كونفيرتير_كونفيرت` | `trakit.converters.country.GuessCountryConverter.convert` | دالة |
| `تراكيت_كونفيرتيرس_لانجواج_جويس_لانجواج_كونفيرتير` | `trakit.converters.language.GuessLanguageConverter` | دالة |
| `تراكيت_كونفيرتيرس_لانجواج_جويس_لانجواج_كونفيرتير_اعكس` | `trakit.converters.language.GuessLanguageConverter.reverse` | دالة |
| `تراكيت_كونفيرتيرس_لانجواج_جويس_لانجواج_كونفيرتير_كونفيرت` | `trakit.converters.language.GuessLanguageConverter.convert` | دالة |
| `تراكيت_لانجواج_لانجواج` | `trakit.language.language` | دالة |
| `تراكيت_لانجواج_لانجواج_فيندير` | `trakit.language.LanguageFinder` | دالة |
| `تراكيت_لانجواج_لانجواج_فيندير_اكسيبت_كلمة` | `trakit.language.LanguageFinder.accept_word` | دالة |
| `تراكيت_لانجواج_لانجواج_فيندير_جد` | `trakit.language.LanguageFinder.find` | دالة |
| `تراكيت_لانجواج_لانجواج_فيندير_جد_لانجواج` | `trakit.language.LanguageFinder.find_language` | دالة |
