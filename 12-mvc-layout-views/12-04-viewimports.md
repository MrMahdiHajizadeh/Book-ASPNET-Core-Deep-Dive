---
tags:
  - mvc
  - viewimports
  - using
  - directive
  - namespace
cssclasses:
  - rtl
dir: rtl
---

# `_ViewImports` — مرکزی‌سازی Directiveها

> [!abstract]+ چرا این مهم است؟
> هر View ممکن است نیاز به `@using Namespace` داشته باشد. `_ViewImports.cshtml` این directiveها را یکبار در سطح سراسری تعریف می‌کند.

## مشکل: تکرار using در Viewها

برای استفاده از کلاس‌های مدل در Viewها، باید namespace مربوطه را import کنید:

```cshtml
@* در هر View *@
@using MyApp.Models
@model Department
```

## راه‌حل: `_ViewImports.cshtml`

فایل `_ViewImports.cshtml` را در پوشه `Views` قرار دهید. تمام directiveهای مشترک را اینجا قرار دهید:

```cshtml
@* Views/_ViewImports.cshtml *@
@using MyApp.Models
@using MyApp.ViewModels
@addTagHelper *, Microsoft.AspNetCore.Mvc.TagHelpers
```

حالا دیگر نیازی به `@using` در Viewها نیست.

## تفاوت با _ViewStart

| فایل | کاربرد |
|------|--------|
| `_ViewStart.cshtml` | اجرای کد قبل از هر View (معمولاً تنظیم Layout) |
| `_ViewImports.cshtml` | تعریف directiveهای سراسری (using, addTagHelper) |

## Directiveهای رایج در _ViewImports

```cshtml
@using MyApp.Models
@using MyApp.ViewModels
@addTagHelper *, Microsoft.AspNetCore.Mvc.TagHelpers
@namespace MyApp.Views
@inject IMyService MyService
```

## سلسله‌مراتب

مانند `_ViewStart`، می‌توانید `_ViewImports` را در سطوح مختلف داشته باشید. directiveها تجمعی هستند — یعنی `_ViewImports` در پوشه ریشه و زیرپوشه هر دو اعمال می‌شوند.

> [!tip]+ تشبیه
> `_ViewImports` مانند کتابخانه مرجع در یک شرکت است. به جای اینکه هر بخش (View) کتاب‌های مورد نیاز خود را بخرد (using)، کتابخانه مرکزی همه کتاب‌های پرکاربرد را یکجا تهیه می‌کند.

> [!warning]+ اشتباهات رایج
> - اگر namespace جدیدی به پروژه اضافه کردید و در Viewها قابل دسترس نیست، فراموش نکنید آن را به `_ViewImports` اضافه کنید
> - `_ViewImports` به‌طور خودکار توسط فریمورک شناسایی می‌شود — نیازی به ثبت دستی ندارد
> - نام فایل باید دقیقاً `_ViewImports.cshtml` باشد (با حروف بزرگ و کوچک دقیق)

[[12-00-فهرست-بخش|بازگشت به فهرست بخش]]
