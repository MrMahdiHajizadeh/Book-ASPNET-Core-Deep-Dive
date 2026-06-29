---
tags:
  - mvc
  - json_result
  - content_negotiation
  - output_formatter
cssclasses:
  - rtl
dir: rtl
---

# JsonResult

> [!abstract]+ چرا این مهم است؟
> اگر می‌خواهید بدون توجه به هدر `Accept` کلاینت، همیشه JSON برگردانید، از `JsonResult` استفاده کنید. این نتیجه، فرآیند content negotiation را نادیده می‌گیرد.

## مشکل Content Negotiation

به‌طور پیش‌فرض، اگر اکشن متد یک شیء برگرداند، فریمورک بر اساس هدر `Accept` تصمیم می‌گیرد که خروجی JSON باشد یا XML:

```csharp
// اگر Accept: application/xml باشد → خروجی XML می‌شود
public IActionResult Get() => new Department { Id = 1, Name = "Sales" };
```

## استفاده از JsonResult

`JsonResult` همیشه خروجی را به JSON تبدیل می‌کند:

```csharp
public IActionResult Get()
{
    return new JsonResult(new Department
    {
        Id = 1,
        Name = "Sales"
    });
}
```

## متد کمکی `Json`

```csharp
return Json(new Department { Id = 1, Name = "Sales" });
// همیشه JSON برمی‌گرداند حتی اگر کلاینت XML بخواهد
```

## کاوش در کلاس JsonResult

کلاس `JsonResult` از `ActionResult` ارث‌بری کرده و یک شیء (`Value`) و یک `JsonSerializerSettings` اختیاری می‌پذیرد:

```csharp
public class JsonResult : ActionResult
{
    public object Value { get; set; }
    public JsonSerializerSettings SerializerSettings { get; set; }
}
```

> [!tip]+ تشبیه
> JsonResult مانند دستور پخت یک غذاست که می‌گوید «حتماً به صورت کبابی سرو شود». حتی اگر مشتری بگوید «آب‌پز می‌خواهم»، شما باز هم کبابی سرو می‌کنید. Content negotiation را نادیده می‌گیرید.

> [!warning]+ اشتباهات رایج
> - اگر از `return Ok(department)` استفاده کنید، content negotiation فعال است — برای خروجی همیشه JSON از `JsonResult` استفاده کنید
> - `JsonResult` برای APIها عالی است اما برای بازگرداندن View مناسب نیست
> - می‌توانید serializer settings را سفارشی‌سازی کنید (مثلاً CamelCase property names)

[[10-00-فهرست-بخش|بازگشت به فهرست بخش]]
