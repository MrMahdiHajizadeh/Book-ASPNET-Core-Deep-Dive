---
tags:
  - mvc
  - model_binding
  - input_formatter
  - xml
  - json
cssclasses:
  - rtl
dir: rtl
---

# Input Formatter

> [!abstract]+ چرا این مهم است؟
> Input formatterها مسئول تبدیل داده‌های بدنه HTTP به اشیاء قابل استفاده در اکشن متدها هستند. بدون درک آنها، نمی‌توانید فرمت‌های مختلف مانند XML را پشتیبانی کنید.

## Input Formatter چیست؟

Input formatter داده‌های بدنه درخواست HTTP را می‌خواند و به فرمت قابل بایند تبدیل می‌کند. به‌طور پیش‌فرض، فقط **JSON** پشتیبانی می‌شود.

```csharp
// پیش‌فرض: JSON
public IActionResult Create([FromBody] Department department)
```

## افزودن XML Formatter

برای پشتیبانی از XML، باید XML serializer را در `Program.cs` ثبت کنید:

```csharp
builder.Services.AddControllers()
    .AddXmlSerializerFormatters(); // افزودن پشتیبانی XML
```

پس از این تغییر، هم JSON و هم XML کار می‌کنند. برای XML، از inner text به جای attribute استفاده کنید:

```xml
<Department>
  <Id>12</Id>
  <Name>Software Dev</Name>
  <Description>A good department</Description>
</Department>
```

## ایجاد Custom Input Formatter

می‌توانید با ارث‌بری از کلاس `InputFormatter` و override متد `ReadRequestBodyAsync`، فرمتر سفارشی خود را بسازید:

```csharp
public class CsvInputFormatter : InputFormatter
{
    public override async Task<InputFormatterResult> ReadRequestBodyAsync(
        InputFormatterContext context)
    {
        // منطق خواندن CSV از بدنه درخواست
    }
}
```

سپس در `Program.cs` ثبت کنید:
```csharp
builder.Services.AddControllers(options =>
    options.InputFormatters.Add(new CsvInputFormatter()));
```

> [!tip]+ تشبیه
> Input formatter مانند یک مترجم است. JSON و XML دو زبان متفاوت هستند. فریمورک به صورت پیش‌فرض فقط JSON بلد است. برای فهم XML باید یک مترجم (XML formatter) استخدام کنید.

> [!warning]+ اشتباهات رایج
> - برای استفاده از XML، حتماً باید `AddXmlSerializerFormatters()` را اضافه کنید وگرنه خطای 415 Unsupported Media Type می‌گیرید
> - در XML از inner text استفاده کنید نه attribute — موتور بایندینگ ASP.NET از attributes پشتیبانی نمی‌کند
> - اگر هر دو JSON و XML فعال باشند، فریمورک بر اساس `Content-Type` header تصمیم می‌گیرد

[[09-00-فهرست-بخش|بازگشت به فهرست بخش]]
