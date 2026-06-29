---
tags:
  - cache
  - version
  - static_files
  - tag_helpers
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ افزودن نسخه به فایل‌های استاتیک
> Tag Helper `asp-append-version` یک Query String حاوی هش فایل را به انتهای URL فایل‌های استاتیک اضافه می‌کند تا با تغییر فایل، کش مرورگر باطل شود.

# افزودن نسخه به فایل‌های استاتیک

## مشکل: کش مرورگر

فایل‌های استاتیک (CSS، JS، تصاویر) توسط مرورگر کش می‌شوند. اگر فایل تغییر کند ولی نام آن ثابت بماند، مرورگر نسخه قدیمی را از کش نمایش می‌دهد.

## راهکار: asp-append-version

```cshtml
@* قبل: بدون نسخه *@
<img src="~/images/employees.png" />

@* بعد: با نسخه خودکار *@
<img src="~/images/employees.png" asp-append-version="true" />
```

خروجی HTML:

```html
<img src="/images/employees.png?v=KlZ3Q3q3Z3Q3q3Z3Q3q3Z3Q3q3" />
```

مقدار `v` یک هش از محتوای فایل است. هر بار که فایل تغییر کند، این هش نیز تغییر می‌کند.

## فعال‌سازی Static Files Middleware

برای سرویس فایل‌های استاتیک:

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Services.AddRazorPages();

var app = builder.Build();

app.UseStaticFiles(); // فعال‌سازی سرویس فایل‌های استاتیک
app.UseRouting();
app.MapRazorPages();

app.Run();
```

## فعال‌سازی کش برای فایل‌های استاتیک (اختیاری)

```csharp
app.UseStaticFiles(new StaticFileOptions
{
    OnPrepareResponse = ctx =>
    {
        ctx.Context.Response.Headers.Append(
            "Cache-Control", "public, max-age=600");
    }
});
```

> [!NOTE]
> `asp-append-version` فقط برای فایل‌های استاتیک موجود در پروژه کار می‌کند. برای URLهای خارجی کار نمی‌کند.

[[16-00-فهرست-بخش|بازگشت به فهرست بخش]]

> [!tip]+ تشبیه
> `asp-append-version` مانند برچسب تاریخ روی محصولات است. محصول (فایل) یکی است اما اگر محتوا تغییر کند، برچسب (hash) عوض می‌شود تا بدانید نسخه جدید است.

> [!warning]+ اشتباهات رایج
> - استفاده از `asp-append-version` برای URLهای خارجی (کار نمی‌کند)
> - فراموش کردن `UseStaticFiles()` در Program.cs
> - قرار دادن فایل‌های استاتیک در پوشه `wwwroot`
