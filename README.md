Last updated: 2026-12-23

# مكتبة minevent للغة APL

مكتبة minevent للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `minevent`.

## التثبيت

```
عمار مكتبة تحميل minevent
```

أو من داخل مشروعك:

```apl
استورد minevent
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `minevent`، فلازم تكون متسطبة:

```
pip install minevent
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 22، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_كونديتيونس_أساس_شرط` | `minevent.conditions.BaseCondition` | دالة |
| `مكتبة_كونديتيونس_أساس_شرط_يفالوات` | `minevent.conditions.BaseCondition.evaluate` | دالة |
| `مكتبة_كونديتيونس_أساس_شرط_يكوال` | `minevent.conditions.BaseCondition.equal` | دالة |
| `مكتبة_كونديتيونس_بيريوديك_شرط` | `minevent.conditions.PeriodicCondition` | دالة |
| `مكتبة_كونديتيونس_بيريوديك_شرط_يفالوات` | `minevent.conditions.PeriodicCondition.evaluate` | دالة |
| `مكتبة_كونديتيونس_بيريوديك_شرط_يكوال` | `minevent.conditions.PeriodicCondition.equal` | دالة |
| `مكتبة_ماناجير_يفينت_ماناجير` | `minevent.manager.EventManager` | دالة |
| `مكتبة_ماناجير_يفينت_ماناجير_أضف_يفينت_هاندلير` | `minevent.manager.EventManager.add_event_handler` | دالة |
| `مكتبة_ماناجير_يفينت_ماناجير_احذف_يفينت_هاندلير` | `minevent.manager.EventManager.remove_event_handler` | دالة |
| `مكتبة_ماناجير_يفينت_ماناجير_تريجير_يفينت` | `minevent.manager.EventManager.trigger_event` | دالة |
| `مكتبة_ماناجير_يفينت_ماناجير_ريسيت` | `minevent.manager.EventManager.reset` | دالة |
| `مكتبة_ماناجير_يفينت_ماناجير_يملك_يفينت_هاندلير` | `minevent.manager.EventManager.has_event_handler` | دالة |
| `مكتبة_هاندليرس_أساس_يفينت_هاندلير` | `minevent.handlers.BaseEventHandler` | دالة |
| `مكتبة_هاندليرس_أساس_يفينت_هاندلير_هاندل` | `minevent.handlers.BaseEventHandler.handle` | دالة |
| `مكتبة_هاندليرس_أساس_يفينت_هاندلير_ويث_ارجومينتس` | `minevent.handlers.BaseEventHandlerWithArguments` | دالة |
| `مكتبة_هاندليرس_أساس_يفينت_هاندلير_ويث_ارجومينتس_هاندل` | `minevent.handlers.BaseEventHandlerWithArguments.handle` | دالة |
| `مكتبة_هاندليرس_أساس_يفينت_هاندلير_يكوال` | `minevent.handlers.BaseEventHandler.equal` | دالة |
| `مكتبة_هاندليرس_كونديتيونال_يفينت_هاندلير` | `minevent.handlers.ConditionalEventHandler` | دالة |
| `مكتبة_هاندليرس_كونديتيونال_يفينت_هاندلير_هاندل` | `minevent.handlers.ConditionalEventHandler.handle` | دالة |
| `مكتبة_هاندليرس_كونديتيونال_يفينت_هاندلير_يكوال` | `minevent.handlers.ConditionalEventHandler.equal` | دالة |
| `مكتبة_هاندليرس_يفينت_هاندلير` | `minevent.handlers.EventHandler` | دالة |
| `مكتبة_هاندليرس_يفينت_هاندلير_يكوال` | `minevent.handlers.EventHandler.equal` | دالة |
| `مكتبة_ماناجير_TYPE_تشيكينج` | `minevent.manager.TYPE_CHECKING` | ثابت |
| `مكتبة_هاندليرس_TYPE_تشيكينج` | `minevent.handlers.TYPE_CHECKING` | ثابت |
