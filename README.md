Last updated: 2026-12-08

# مكتبة pyeutils للغة APL

مكتبة pyeutils للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyeutils`.

## التثبيت

```
عمار مكتبة تحميل pyeutils
```

أو من داخل مشروعك:

```apl
استورد pyeutils
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyeutils`، فلازم تكون متسطبة:

```
pip install pyeutils
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 36، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيوتيلس_تاكسونومي_مجرد_وريتير` | `pyeutils.taxonomy.AbstractWriter` | دالة |
| `بيوتيلس_تاكسونومي_مجرد_وريتير_اكتب` | `pyeutils.taxonomy.AbstractWriter.write` | دالة |
| `بيوتيلس_تاكسونومي_مجرد_وريتير_ضبط_لوكاتيون` | `pyeutils.taxonomy.AbstractWriter.set_location` | دالة |
| `بيوتيلس_تاكسونومي_وريتير_إلى_S_3` | `pyeutils.taxonomy.WriterToS3` | دالة |
| `بيوتيلس_تاكسونومي_وريتير_إلى_S_3_اكتب` | `pyeutils.taxonomy.WriterToS3.write` | دالة |
| `بيوتيلس_تاكسونومي_وريتير_إلى_ملف` | `pyeutils.taxonomy.WriterToFile` | دالة |
| `بيوتيلس_تاكسونومي_وريتير_إلى_ملف_اكتب` | `pyeutils.taxonomy.WriterToFile.write` | دالة |
| `بيوتيلس_تاكسونومي_وريتير_إلى_ميموري` | `pyeutils.taxonomy.WriterToMemory` | دالة |
| `بيوتيلس_تاكسونومي_وريتير_إلى_ميموري_اكتب` | `pyeutils.taxonomy.WriterToMemory.write` | دالة |
| `بيوتيلس_تاكسونومي_يكستراكت_NCBI_تاكسونومي` | `pyeutils.taxonomy.ExtractNCBITaxonomy` | دالة |
| `بيوتيلس_تاكسونومي_يكستراكت_NCBI_تاكسونومي_ملف_وريتير` | `pyeutils.taxonomy.ExtractNCBITaxonomy.file_writer` | دالة |
| `بيوتيلس_تاكسونومي_يكستراكت_NCBI_تاكسونومي_ميموري_لودير` | `pyeutils.taxonomy.ExtractNCBITaxonomy.memory_loader` | دالة |
| `بيوتيلس_تاكسونومي_يكستراكت_NCBI_تاكسونومي_يكستراكت` | `pyeutils.taxonomy.ExtractNCBITaxonomy.extract` | دالة |
| `بيوتيلس_كور_كور_NCBI_اسيمبلي` | `pyeutils.core.core.NCBIAssembly` | دالة |
| `بيوتيلس_كور_كور_NCBI_اسيمبلي_جلب_بروتين_فا` | `pyeutils.core.core.NCBIAssembly.get_protein_faa` | دالة |
| `بيوتيلس_كور_كور_NCBI_اسيمبلي_جلب_جف` | `pyeutils.core.core.NCBIAssembly.get_gff` | دالة |
| `بيوتيلس_كور_كور_NCBI_اسيمبلي_جلب_جينوميك_فنا` | `pyeutils.core.core.NCBIAssembly.get_genomic_fna` | دالة |
| `بيوتيلس_كور_كور_NCBI_اسيمبلي_فيتش_نكبي_فتب_بيانات` | `pyeutils.core.core.NCBIAssembly.fetch_ncbi_ftp_data` | دالة |
| `بيوتيلس_كور_يسيرتش_نتيجة_E_سيرتش_نتيجة` | `pyeutils.core.esearch_result.ESearchResult` | دالة |
| `بيوتيلس_كور_يسيرتش_نتيجة_E_سيرتش_نتيجة_فروم_كسمل` | `pyeutils.core.esearch_result.ESearchResult.from_xml` | دالة |
| `بيوتيلس_يوتيلس_بارس_بيوسامبل` | `pyeutils.eutils.parse_biosample` | دالة |
| `بيوتيلس_يوتيلس_بارس_دوك_مجموع` | `pyeutils.eutils.parse_doc_sum` | دالة |
| `بيوتيلس_يوتيلس_بارس_دوكومينت_سوماري` | `pyeutils.eutils.parse_document_summary` | دالة |
| `بيوتيلس_يوتيلس_بارس_دوكومينت_سوماري_ضبط` | `pyeutils.eutils.parse_document_summary_set` | دالة |
| `بيوتيلس_يوتيلس_بارس_لينك_ضبط` | `pyeutils.eutils.parse_link_set` | دالة |
| `بيوتيلس_يوتيلس_بارس_لينك_ضبط_دب` | `pyeutils.eutils.parse_link_set_db` | دالة |
| `بيوتيلس_يوتيلس_جلب_لينك_ضبط` | `pyeutils.eutils.get_link_set` | دالة |
| `بيوتيلس_يوتيلس_نكبي_يوتيلس` | `pyeutils.eutils.NcbiEutils` | دالة |
| `بيوتيلس_يوتيلس_نكبي_يوتيلس_بويلد_ورل_بارامس` | `pyeutils.eutils.NcbiEutils.build_url_params` | دالة |
| `بيوتيلس_يوتيلس_نكبي_يوتيلس_ذاكرة_مؤقتة_مونجو` | `pyeutils.eutils.NcbiEutilsCacheMongo` | دالة |
| `بيوتيلس_يوتيلس_نكبي_يوتيلس_ذاكرة_مؤقتة_مونجو_يسوماري` | `pyeutils.eutils.NcbiEutilsCacheMongo.esummary` | دالة |
| `بيوتيلس_يوتيلس_نكبي_يوتيلس_يسوماري` | `pyeutils.eutils.NcbiEutils.esummary` | دالة |
| `بيوتيلس_يوتيلس_نكبي_يوتيلس_يسوماري_اسيمبلي` | `pyeutils.eutils.NcbiEutils.esummary_assembly` | دالة |
| `بيوتيلس_يوتيلس_نكبي_يوتيلس_يسيرتش` | `pyeutils.eutils.NcbiEutils.esearch` | دالة |
| `بيوتيلس_يوتيلس_نكبي_يوتيلس_يفيتش` | `pyeutils.eutils.NcbiEutils.efetch` | دالة |
| `بيوتيلس_يوتيلس_نكبي_يوتيلس_يلينك` | `pyeutils.eutils.NcbiEutils.elink` | دالة |
| `بيوتيلس_تاكسونومي_يكستراكت_NCBI_تاكسونومي_NCBI_FTP_URL` | `pyeutils.taxonomy.ExtractNCBITaxonomy.NCBI_FTP_URL` | ثابت |
| `بيوتيلس_كور_كور_FTP_URL_بريفيكس` | `pyeutils.core.core.FTP_URL_PREFIX` | ثابت |
