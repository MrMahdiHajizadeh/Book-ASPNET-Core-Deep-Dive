---
tags:
  - partial_view
  - کامپوننت‌سازی
  - mvc
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ Partial View چیست؟
> Partial View یک فایل Razor است که به عنوان بخشی از یک View دیگر رندر می‌شود. برای جداسازی بخش‌های تکراری یا بزرگ UI استفاده می‌شود.

# کامپوننت‌سازی با Partial View

Partial View یک فایل `.cshtml` است که بر خلاف View کامل، به یک HTTP Request پاسخ نمی‌دهد. بلکه داخل یک View دیگر رندر می‌شود.

## ساخت Partial View

معمولاً نام Partial View با `_` شروع می‌شود (مانند `_NavBar.cshtml`). این فایل معمولاً در کنار View مصرف‌کننده قرار می‌گیرد.

```cshtml
@* _NavBar.cshtml - یک Partial View ساده *@
<nav class="navbar navbar-expand-lg">
    <a class="navbar-brand" href="/">MyApp</a>
    <div class="collapse navbar-collapse">
        <ul class="navbar-nav">
            <li class="nav-item"><a href="/Home">Home</a></li>
            <li class="nav-item"><a href="/Departments">Departments</a></li>
        </ul>
    </div>
</nav>
```

## استفاده از Partial View

```cshtml
@* در Layout یا View اصلی *@
@await Html.PartialAsync("_NavBar")
```

## مکانیسم کشف Partial View

ASP.NET Core ابتدا در همان پوشه View مصرف‌کننده و سپس در پوشه `Shared` جستجو می‌کند. می‌توان با ذکر مسیر کامل، مکان دقیق را مشخص کرد.

```cshtml
@* استفاده از مسیر کامل *@
@await Html.PartialAsync("~/Views/Shared/_NavBar.cshtml")
```

> [!IMPORTANT]
> از متد `Html.PartialAsync` به جای `Html.Partial` استفاده کنید زیرا `Html.Partial` می‌تواند باعث Deadlock شود.

[[13-00-فهرست-بخش|بازگشت به فهرست بخش]]

> [!tip]+ تشبیه
> Partial View مانند یک قطعه لگوی آماده است که می‌توانید در هر جای صفحه خود قرار دهید.

> [!warning]+ اشتباهات رایج
> - فراموش کردن `await` هنگام استفاده از `Html.PartialAsync`
> - استفاده از `Html.Partial` به جای `Html.PartialAsync`
> - عدم رعایت قرارداد نام‌گذاری با `_`
