"""مولّد تلقائياً — مكتبة pyeutils لـ APL.

مكتبة pyeutils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyeutils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYEUTILS_FUNCS = {
    "بيوتيلس_تاكسونومي_مجرد_وريتير": "pyeutils.taxonomy.AbstractWriter",
    "بيوتيلس_تاكسونومي_مجرد_وريتير_اكتب": "pyeutils.taxonomy.AbstractWriter.write",
    "بيوتيلس_تاكسونومي_مجرد_وريتير_ضبط_لوكاتيون": "pyeutils.taxonomy.AbstractWriter.set_location",
    "بيوتيلس_تاكسونومي_وريتير_إلى_S_3": "pyeutils.taxonomy.WriterToS3",
    "بيوتيلس_تاكسونومي_وريتير_إلى_S_3_اكتب": "pyeutils.taxonomy.WriterToS3.write",
    "بيوتيلس_تاكسونومي_وريتير_إلى_ملف": "pyeutils.taxonomy.WriterToFile",
    "بيوتيلس_تاكسونومي_وريتير_إلى_ملف_اكتب": "pyeutils.taxonomy.WriterToFile.write",
    "بيوتيلس_تاكسونومي_وريتير_إلى_ميموري": "pyeutils.taxonomy.WriterToMemory",
    "بيوتيلس_تاكسونومي_وريتير_إلى_ميموري_اكتب": "pyeutils.taxonomy.WriterToMemory.write",
    "بيوتيلس_تاكسونومي_يكستراكت_NCBI_تاكسونومي": "pyeutils.taxonomy.ExtractNCBITaxonomy",
    "بيوتيلس_تاكسونومي_يكستراكت_NCBI_تاكسونومي_ملف_وريتير": "pyeutils.taxonomy.ExtractNCBITaxonomy.file_writer",
    "بيوتيلس_تاكسونومي_يكستراكت_NCBI_تاكسونومي_ميموري_لودير": "pyeutils.taxonomy.ExtractNCBITaxonomy.memory_loader",
    "بيوتيلس_تاكسونومي_يكستراكت_NCBI_تاكسونومي_يكستراكت": "pyeutils.taxonomy.ExtractNCBITaxonomy.extract",
    "بيوتيلس_كور_كور_NCBI_اسيمبلي": "pyeutils.core.core.NCBIAssembly",
    "بيوتيلس_كور_كور_NCBI_اسيمبلي_جلب_بروتين_فا": "pyeutils.core.core.NCBIAssembly.get_protein_faa",
    "بيوتيلس_كور_كور_NCBI_اسيمبلي_جلب_جف": "pyeutils.core.core.NCBIAssembly.get_gff",
    "بيوتيلس_كور_كور_NCBI_اسيمبلي_جلب_جينوميك_فنا": "pyeutils.core.core.NCBIAssembly.get_genomic_fna",
    "بيوتيلس_كور_كور_NCBI_اسيمبلي_فيتش_نكبي_فتب_بيانات": "pyeutils.core.core.NCBIAssembly.fetch_ncbi_ftp_data",
    "بيوتيلس_كور_يسيرتش_نتيجة_E_سيرتش_نتيجة": "pyeutils.core.esearch_result.ESearchResult",
    "بيوتيلس_كور_يسيرتش_نتيجة_E_سيرتش_نتيجة_فروم_كسمل": "pyeutils.core.esearch_result.ESearchResult.from_xml",
    "بيوتيلس_يوتيلس_بارس_بيوسامبل": "pyeutils.eutils.parse_biosample",
    "بيوتيلس_يوتيلس_بارس_دوك_مجموع": "pyeutils.eutils.parse_doc_sum",
    "بيوتيلس_يوتيلس_بارس_دوكومينت_سوماري": "pyeutils.eutils.parse_document_summary",
    "بيوتيلس_يوتيلس_بارس_دوكومينت_سوماري_ضبط": "pyeutils.eutils.parse_document_summary_set",
    "بيوتيلس_يوتيلس_بارس_لينك_ضبط": "pyeutils.eutils.parse_link_set",
    "بيوتيلس_يوتيلس_بارس_لينك_ضبط_دب": "pyeutils.eutils.parse_link_set_db",
    "بيوتيلس_يوتيلس_جلب_لينك_ضبط": "pyeutils.eutils.get_link_set",
    "بيوتيلس_يوتيلس_نكبي_يوتيلس": "pyeutils.eutils.NcbiEutils",
    "بيوتيلس_يوتيلس_نكبي_يوتيلس_بويلد_ورل_بارامس": "pyeutils.eutils.NcbiEutils.build_url_params",
    "بيوتيلس_يوتيلس_نكبي_يوتيلس_ذاكرة_مؤقتة_مونجو": "pyeutils.eutils.NcbiEutilsCacheMongo",
    "بيوتيلس_يوتيلس_نكبي_يوتيلس_ذاكرة_مؤقتة_مونجو_يسوماري": "pyeutils.eutils.NcbiEutilsCacheMongo.esummary",
    "بيوتيلس_يوتيلس_نكبي_يوتيلس_يسوماري": "pyeutils.eutils.NcbiEutils.esummary",
    "بيوتيلس_يوتيلس_نكبي_يوتيلس_يسوماري_اسيمبلي": "pyeutils.eutils.NcbiEutils.esummary_assembly",
    "بيوتيلس_يوتيلس_نكبي_يوتيلس_يسيرتش": "pyeutils.eutils.NcbiEutils.esearch",
    "بيوتيلس_يوتيلس_نكبي_يوتيلس_يفيتش": "pyeutils.eutils.NcbiEutils.efetch",
    "بيوتيلس_يوتيلس_نكبي_يوتيلس_يلينك": "pyeutils.eutils.NcbiEutils.elink",
}

PYEUTILS_CONSTS = {
    "بيوتيلس_تاكسونومي_يكستراكت_NCBI_تاكسونومي_NCBI_FTP_URL": "pyeutils.taxonomy.ExtractNCBITaxonomy.NCBI_FTP_URL",
    "بيوتيلس_كور_كور_FTP_URL_بريفيكس": "pyeutils.core.core.FTP_URL_PREFIX",
}

IMPORT_MODULES = ['pyeutils', 'pyeutils.core.core', 'pyeutils.core.esearch_result', 'pyeutils.eutils', 'pyeutils.taxonomy']
IMPORT_CHECK = r"(?<![\w.])(?:pyeutils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYEUTILS_HELP = [
    "# pyeutils - مكتبة pyeutils للغة APL",
]

_PYEUTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyeutils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYEUTILS_CONSTS:
        return PYEUTILS_CONSTS[word]
    if word in PYEUTILS_FUNCS:
        return PYEUTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYEUTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYEUTILS_TOKEN.sub(_pyeutils_replace, text)
