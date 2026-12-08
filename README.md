# مكتبة spendline للغة APL

مكتبة spendline للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `spendline`.

## التثبيت

```
عمار مكتبة تحميل spendline
```

أو من داخل مشروعك:

```apl
استورد spendline
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `spendline`، فلازم تكون متسطبة:

```
pip install spendline
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 13، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبيندلين_اوتوباتش_باتش` | `spendline.autopatch.patch` | دالة |
| `سبيندلين_باتش_باتش_بوفير` | `spendline.batch.BatchBuffer` | دالة |
| `سبيندلين_باتش_باتش_بوفير_أضف` | `spendline.batch.BatchBuffer.add` | دالة |
| `سبيندلين_كلينت_جلب_كلينت` | `spendline.client.get_client` | دالة |
| `سبيندلين_كلينت_سبيندلين` | `spendline.client.Spendline` | دالة |
| `سبيندلين_كلينت_سبيندلين_تراك` | `spendline.client.Spendline.track` | دالة |
| `سبيندلين_كوستس_جلب_كوست_طبّق` | `spendline.costs.getCostMap` | دالة |
| `سبيندلين_كوستس_كالكولات_كوست` | `spendline.costs.calculate_cost` | دالة |
| `سبيندلين_كوستس_يكستراكت_وساج` | `spendline.costs.extract_usage` | دالة |
| `سبيندلين_لانجتشين_سبيندلين_رد_نداء_هاندلير` | `spendline.langchain.SpendlineCallbackHandler` | دالة |
| `سبيندلين_لانجتشين_سبيندلين_رد_نداء_هاندلير_عند_لم_بدء` | `spendline.langchain.SpendlineCallbackHandler.on_llm_start` | دالة |
| `سبيندلين_لانجتشين_سبيندلين_رد_نداء_هاندلير_عند_لم_خطأ` | `spendline.langchain.SpendlineCallbackHandler.on_llm_error` | دالة |
| `سبيندلين_لانجتشين_سبيندلين_رد_نداء_هاندلير_عند_لم_نهاية` | `spendline.langchain.SpendlineCallbackHandler.on_llm_end` | دالة |
| `سبيندلين_كلينت_افتراضي_API_URL` | `spendline.client.DEFAULT_API_URL` | ثابت |
| `سبيندلين_كوستس_API_URL` | `spendline.costs.API_URL` | ثابت |
| `سبيندلين_كوستس_CACHE_TTL` | `spendline.costs.CACHE_TTL` | ثابت |
