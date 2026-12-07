"""مولّد تلقائياً — مكتبة pytest_lazy_fixtures لـ APL.

مكتبة pytest_lazy_fixtures للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_lazy_fixtures، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_LAZY_FIXTURES_FUNCS = {
    "بيتيست_كسول_فيكستوريس_بلوجين_بيتيست_جينيرات_تيستس": "pytest_lazy_fixtures.plugin.pytest_generate_tests",
    "بيتيست_كسول_فيكستوريس_بلوجين_بيتيست_فيكستور_سيتوب": "pytest_lazy_fixtures.plugin.pytest_fixture_setup",
    "بيتيست_كسول_فيكستوريس_بلوجين_بيتيست_كوليكتيون_موديفيتيمس": "pytest_lazy_fixtures.plugin.pytest_collection_modifyitems",
    "بيتيست_كسول_فيكستوريس_بلوجين_بيتيست_ماك_باراميتريز_يد": "pytest_lazy_fixtures.plugin.pytest_make_parametrize_id",
    "بيتيست_كسول_فيكستوريس_فيكستور_كوليكتور_كوليكت_فيكستوريس": "pytest_lazy_fixtures.fixture_collector.collect_fixtures",
    "بيتيست_كسول_فيكستوريس_كسول_فيكستور_كالابل_كسول_فيكستور_كالابل_غلاف": "pytest_lazy_fixtures.lazy_fixture_callable.LazyFixtureCallableWrapper",
    "بيتيست_كسول_فيكستوريس_كسول_فيكستور_كالابل_كسول_فيكستور_كالابل_غلاف_جلب_فونك": "pytest_lazy_fixtures.lazy_fixture_callable.LazyFixtureCallableWrapper.get_func",
    "بيتيست_كسول_فيكستوريس_كسول_فيكستور_كالابل_لفك": "pytest_lazy_fixtures.lazy_fixture_callable.lfc",
    "بيتيست_كسول_فيكستوريس_كسول_فيكستور_كسول_فيكستور_غلاف": "pytest_lazy_fixtures.lazy_fixture.LazyFixtureWrapper",
    "بيتيست_كسول_فيكستوريس_كسول_فيكستور_كسول_فيكستور_غلاف_حمّل_فيكستور": "pytest_lazy_fixtures.lazy_fixture.LazyFixtureWrapper.load_fixture",
    "بيتيست_كسول_فيكستوريس_كسول_فيكستور_لف": "pytest_lazy_fixtures.lazy_fixture.lf",
    "بيتيست_كسول_فيكستوريس_لودير_كسول_فيكستور_لودير": "pytest_lazy_fixtures.loader.LazyFixtureLoader",
    "بيتيست_كسول_فيكستوريس_لودير_كسول_فيكستور_لودير_حمّل_كسول_فيكستوريس": "pytest_lazy_fixtures.loader.LazyFixtureLoader.load_lazy_fixtures",
    "بيتيست_كسول_فيكستوريس_نورماليزير_نورماليز_ميتافونك_كالس": "pytest_lazy_fixtures.normalizer.normalize_metafunc_calls",
    "بيتيست_كسول_فيكستوريس_وتيلس_جلب_فيكستوريناميس_كلوسور_اند_ارج_2_فيكستوريديفس": "pytest_lazy_fixtures.utils.get_fixturenames_closure_and_arg2fixturedefs",
    "بيتيست_كسول_فيكستوريس_وتيلس_ونيق": "pytest_lazy_fixtures.utils.uniq",
}

PYTEST_LAZY_FIXTURES_CONSTS = {
    "بيتيست_كسول_فيكستوريس_كسول_فيكستور_TYPE_تشيكينج": "pytest_lazy_fixtures.lazy_fixture.TYPE_CHECKING",
    "بيتيست_كسول_فيكستوريس_كسول_فيكستور_كالابل_TYPE_تشيكينج": "pytest_lazy_fixtures.lazy_fixture_callable.TYPE_CHECKING",
}

IMPORT_MODULES = ['pytest_lazy_fixtures', 'pytest_lazy_fixtures.fixture_collector', 'pytest_lazy_fixtures.lazy_fixture', 'pytest_lazy_fixtures.lazy_fixture_callable', 'pytest_lazy_fixtures.loader', 'pytest_lazy_fixtures.normalizer', 'pytest_lazy_fixtures.plugin', 'pytest_lazy_fixtures.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_lazy_fixtures)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_LAZY_FIXTURES_HELP = [
    "# pytest_lazy_fixtures - مكتبة pytest_lazy_fixtures للغة APL",
]

_PYTEST_LAZY_FIXTURES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_lazy_fixtures_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_LAZY_FIXTURES_CONSTS:
        return PYTEST_LAZY_FIXTURES_CONSTS[word]
    if word in PYTEST_LAZY_FIXTURES_FUNCS:
        return PYTEST_LAZY_FIXTURES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_LAZY_FIXTURES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_LAZY_FIXTURES_TOKEN.sub(_pytest_lazy_fixtures_replace, text)
