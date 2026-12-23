"""مولّد تلقائياً — مكتبة minevent لـ APL.

مكتبة minevent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية minevent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MINEVENT_FUNCS = {
    "مكتبة_كونديتيونس_أساس_شرط": "minevent.conditions.BaseCondition",
    "مكتبة_كونديتيونس_أساس_شرط_يفالوات": "minevent.conditions.BaseCondition.evaluate",
    "مكتبة_كونديتيونس_أساس_شرط_يكوال": "minevent.conditions.BaseCondition.equal",
    "مكتبة_كونديتيونس_بيريوديك_شرط": "minevent.conditions.PeriodicCondition",
    "مكتبة_كونديتيونس_بيريوديك_شرط_يفالوات": "minevent.conditions.PeriodicCondition.evaluate",
    "مكتبة_كونديتيونس_بيريوديك_شرط_يكوال": "minevent.conditions.PeriodicCondition.equal",
    "مكتبة_ماناجير_يفينت_ماناجير": "minevent.manager.EventManager",
    "مكتبة_ماناجير_يفينت_ماناجير_أضف_يفينت_هاندلير": "minevent.manager.EventManager.add_event_handler",
    "مكتبة_ماناجير_يفينت_ماناجير_احذف_يفينت_هاندلير": "minevent.manager.EventManager.remove_event_handler",
    "مكتبة_ماناجير_يفينت_ماناجير_تريجير_يفينت": "minevent.manager.EventManager.trigger_event",
    "مكتبة_ماناجير_يفينت_ماناجير_ريسيت": "minevent.manager.EventManager.reset",
    "مكتبة_ماناجير_يفينت_ماناجير_يملك_يفينت_هاندلير": "minevent.manager.EventManager.has_event_handler",
    "مكتبة_هاندليرس_أساس_يفينت_هاندلير": "minevent.handlers.BaseEventHandler",
    "مكتبة_هاندليرس_أساس_يفينت_هاندلير_هاندل": "minevent.handlers.BaseEventHandler.handle",
    "مكتبة_هاندليرس_أساس_يفينت_هاندلير_ويث_ارجومينتس": "minevent.handlers.BaseEventHandlerWithArguments",
    "مكتبة_هاندليرس_أساس_يفينت_هاندلير_ويث_ارجومينتس_هاندل": "minevent.handlers.BaseEventHandlerWithArguments.handle",
    "مكتبة_هاندليرس_أساس_يفينت_هاندلير_يكوال": "minevent.handlers.BaseEventHandler.equal",
    "مكتبة_هاندليرس_كونديتيونال_يفينت_هاندلير": "minevent.handlers.ConditionalEventHandler",
    "مكتبة_هاندليرس_كونديتيونال_يفينت_هاندلير_هاندل": "minevent.handlers.ConditionalEventHandler.handle",
    "مكتبة_هاندليرس_كونديتيونال_يفينت_هاندلير_يكوال": "minevent.handlers.ConditionalEventHandler.equal",
    "مكتبة_هاندليرس_يفينت_هاندلير": "minevent.handlers.EventHandler",
    "مكتبة_هاندليرس_يفينت_هاندلير_يكوال": "minevent.handlers.EventHandler.equal",
}

MINEVENT_CONSTS = {
    "مكتبة_ماناجير_TYPE_تشيكينج": "minevent.manager.TYPE_CHECKING",
    "مكتبة_هاندليرس_TYPE_تشيكينج": "minevent.handlers.TYPE_CHECKING",
}

IMPORT_MODULES = ['minevent', 'minevent.conditions', 'minevent.handlers', 'minevent.manager']
IMPORT_CHECK = r"(?<![\w.])(?:minevent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MINEVENT_HELP = [
    "# minevent - مكتبة minevent للغة APL",
]

_MINEVENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _minevent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MINEVENT_CONSTS:
        return MINEVENT_CONSTS[word]
    if word in MINEVENT_FUNCS:
        return MINEVENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MINEVENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MINEVENT_TOKEN.sub(_minevent_replace, text)
