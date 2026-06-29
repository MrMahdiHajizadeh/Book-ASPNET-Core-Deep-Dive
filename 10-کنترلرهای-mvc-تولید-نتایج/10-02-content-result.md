---
tags:
  - mvc
  - content_result
  - iacction_result
  - content_type
cssclasses:
  - rtl
dir: rtl
---

# ContentResult

> [!abstract]+ چرا این مهم است؟
> ContentResult ساده‌ترین راه برای بازگرداندن متن (plain text, HTML, XML و غیره) از یک اکشن متد است. برای بازگرداندن پیام‌های ساده یا محتوای استاتیک مفید است.

## وهله‌سازی مستقیم ContentResult

کلاس `ContentResult` دارای سه پراپرتی اصلی است: `Content` (متن)، `ContentType` (نوع MIME) و `StatusCode`:

```csharp
public IActionResult Index()
{
    return new ContentResult
    {
        Content = "<h1>Welcome to the Website</h1>",
        ContentType = "text/html",
        StatusCode = 200
    };
}
```

## استفاده از متد کمکی `Content`

کلاس پایه `Controller` متد `Content` را با چند overload فراهم می‌کند:

```csharp
// متن ساده (پیش‌فرض text/plain)
return Content("Hello World");

// با تعیین ContentType
return Content("<h1>Welcome</h1>", "text/html");

// با ContentType و Encoding
return Content("<h1>Welcome</h1>", "text/html", Encoding.UTF8);
```

## کاربردها

- بازگرداندن پیام ساده `return Content("Item created successfully");`
- بازگرداندن HTML پویا (اگر ViewResult بیش از حد است)
- بازگرداندن XML یا سایر فرمت‌های متنی

> [!tip]+ تشبیه
> ContentResult مانند یک یادداشت چسبی است. شما متن را می‌نویسید و تعیین می‌کنید که با چه «زبانی» نوشته شده (plain text, HTML و غیره). ساده و سریع است اما برای محتوای پیچیده مناسب نیست.

> [!warning]+ اشتباهات رایج
> - اگر `ContentType` را مشخص نکنید، پیش‌فرض `text/plain` است — برای HTML حتماً `"text/html"` را تنظیم کنید
> - فراموش نکنید که نوع خروجی را `IActionResult` قرار دهید وگرنه نمی‌توانید `ContentResult` برگردانید
> - برای بازگرداندن JSON از `JsonResult` استفاده کنید نه `ContentResult`

[[10-00-فهرست-بخش|بازگشت به فهرست بخش]]
