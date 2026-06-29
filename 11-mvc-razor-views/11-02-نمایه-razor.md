---
tags:
  - mvc
  - razor_view
  - cshtml
  - view_discovery
  - convention
cssclasses:
  - rtl
dir: rtl
---

# نمای Razor

> [!abstract]+ چرا این مهم است؟
> نمای Razor فایل `.cshtml` است که HTML خالص را از کنترلر جدا می‌کند. درک مکانیسم کشف view توسط فریمورک (convention-based) برای کار با MVC ضروری است.

## فایل Razor View

نمای Razor یک فایل `.cshtml` است که می‌تواند HTML و C# را ترکیب کند. با ایجاد این فایل‌ها، HTML دیگر در کنترلر سخت‌کد نمی‌شود.

## کشف View بر اساس Convention

فریمورک ASP.NET Core برای یافتن view از مسیر زیر استفاده می‌کند:

```
Views/{ControllerName}/{ActionName}.cshtml
```

به‌عنوان مثال، برای اکشن `Index` در `HomeController`:
```
Views/Home/Index.cshtml
```

```csharp
// اگر نام view مشخص نشود، بر اساس convention کشف می‌شود
public IActionResult Index()
{
    return View(); // به دنبال Views/Home/Index.cshtml می‌گردد
}
```

## تنظیمات مورد نیاز

برای فعال‌سازی پشتیبانی از View در `Program.cs`:

```csharp
builder.Services.AddControllersWithViews(); // به جای AddControllers
```

## متد کمکی View

```csharp
// بر اساس convention (نام اکشن = نام view)
return View();

// با نام مشخص
return View("MyView");

// با مدل
return View(department);
```

## Shared Folder

فریمورک علاوه بر پوشه Controller، در `Views/Shared` هم جستجو می‌کند. این برای viewهای مشترک بین چند کنترلر مفید است.

> [!tip]+ تشبیه
> سیستم کشف view مانند یک کتابخانه است. شما می‌گویید «کتاب Index از بخش Home را می‌خواهم» و کتابدار (فریمورک) می‌داند دقیقاً کجا دنبال آن بگردد: `Views/Home/Index.cshtml`.

> [!warning]+ اشتباهات رایج
> - فراموش نکنید `AddControllersWithViews()` را به Program.cs اضافه کنید — `AddControllers()` به تنهایی کافی نیست
> - نام فایل view باید دقیقاً با نام اکشن متد هماهنگ باشد (حروف کوچک و بزرگ مهم است)
> - فایل‌های view را در پوشه `Views/{ControllerName}` قرار دهید، نه جای دیگر

[[11-00-فهرست-بخش|بازگشت به فهرست بخش]]
