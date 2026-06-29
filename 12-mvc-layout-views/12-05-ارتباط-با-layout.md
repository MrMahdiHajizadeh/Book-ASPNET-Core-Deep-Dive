---
tags:
  - mvc
  - viewdata
  - viewbag
  - layout
  - communication
cssclasses:
  - rtl
dir: rtl
---

# ارتباط View با Layout — ViewData و ViewBag

> [!abstract]+ چرا این مهم است؟
> برای شخصی‌سازی Layout از هر View (مثلاً تغییر title صفحه) باید داده‌ای از View به Layout ارسال کنید. ViewData/ViewBag این ارتباط را فراهم می‌کنند.

## مشکل: Title ثابت در Layout

اگر title را در Layout سخت‌کد کنید، همه صفحات یک title دارند:

```cshtml
<title>My App</title>  @* همه صفحات یکسان *@
```

## راه‌حل: ViewBag/ViewData

در View، مقدار title را تنظیم کنید:

```cshtml
@* In the View (e.g., Views/Home/Index.cshtml) *@
@{
    ViewBag.Title = "Home Page";
}
```

در Layout، title را به‌صورت پویا بخوانید:

```cshtml
<title>@ViewBag.Title - My App</title>
```

## ViewData در مقابل ViewBag

| ویژگی | ViewData | ViewBag |
|-------|----------|---------|
| نوع | `Dictionary<string, object>` | `dynamic` |
 | نحو | `ViewData["Key"]` | `ViewBag.Key` |
| بررسی نوع | نیاز به cast | نیاز به cast |

```csharp
// در Controller
ViewData["Title"] = "Departments";
ViewBag.Subtitle = "List of all departments";

// در View
ViewBag.Title = "Edit Department";

// در Layout
<title>@ViewBag.Title</title>
<h2>@ViewData["Subtitle"]</h2>
```

## تمرین عملی

برای هر View یک title اختصاصی تنظیم کنید:

```cshtml
@* Views/Department/Index.cshtml *@
@{
    ViewBag.Title = "Departments";
}

@* Views/Department/Create.cshtml *@
@{
    ViewBag.Title = "Create New Department";
}

@* Views/Department/Details.cshtml *@
@{
    ViewBag.Title = "Department Details";
}
```

> [!tip]+ تشبیه
> ViewBag و ViewData مانند یک تخته اعلانات هستند. View (بخش مربوطه) روی تخته می‌نویسد «title = Home Page». سپس Layout (مدیر ساختمان) می‌آید و می‌خواند: «آهان، title این صفحه Home است». هر صفحه یک یادداشت متفاوت روی تخته می‌گذارد.

> [!warning]+ اشتباهات رایج
> - ViewBag و ViewData weakly typed هستند — اگر نام کلید اشتباه باشد، خطای runtime می‌گیرید نه compile-time
> - برای داده‌های پیچیده، از مدل قوی (Strongly Typed Model) استفاده کنید
> - حواستان باشد — ViewBag/ViewData مختص یک درخواست هستند و بعد از آن پاک می‌شوند

[[12-00-فهرست-بخش|بازگشت به فهرست بخش]]
