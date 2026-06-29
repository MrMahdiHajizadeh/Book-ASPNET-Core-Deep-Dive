---
tags:
  - layout
  - section
  - viewstart
  - viewimport
  - razor_pages
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ Layout، Section، ViewStart و ViewImport
> این مفاهیم در Razor Pages دقیقاً مانند MVC کار می‌کنند. Layoutها در پوشه `Pages/Shared` و ViewStart/ViewImport در پوشه `Pages` قرار می‌گیرند.

# Layout، Sections، ViewStart، ViewImport

## Layout در Razor Pages

فایل Layout را در `Pages/Shared/_Layout.cshtml` قرار دهید:

```cshtml
@* Pages/Shared/_Layout.cshtml *@
<!DOCTYPE html>
<html>
<head><title>@RenderSection("Title")</title></head>
<body>
    <header>Header Bar</header>
    <div>@RenderBody()</div>
    @RenderSection("Scripts", required: false)
</body>
</html>
```

## Sections

می‌توانید Sections در Layout تعریف کنید و در هر Page محتوای خاص آن Section را تعیین کنید:

```cshtml
@* در هر Page *@
@{
    ViewData["Title"] = "Employees";
}
@section Title {
    <title>@ViewData["Title"]</title>
}
```

## ViewStart

برای تنظیم Layout پیش‌فرض تمام Pages از `_ViewStart.cshtml` در پوشه `Pages` استفاده کنید:

```cshtml
@* Pages/_ViewStart.cshtml *@
@{
    Layout = "_Layout";
}
```

## ViewImport

برای وارد کردن Namespaceها و Tag Helpers به صورت سراسری:

```cshtml
@* Pages/_ViewImport.cshtml *@
@using WebApp.Models
@using WebApp.ViewModels
@addTagHelper *, Microsoft.AspNetCore.Mvc.TagHelpers
```

## اشتراک Layout بین MVC و Razor Pages

می‌توانید یک Layout مشترک بین MVC Views و Razor Pages داشته باشید. فقط کافی است مسیر کامل Layout را مشخص کنید.

[[14-00-فهرست-بخش|بازگشت به فهرست بخش]]

> [!tip]+ تشبیه
> Layout مانند قالب یک مجله است: هر صفحه محتوای متفاوتی دارد اما ظاهر کلی (سربرگ، فوتر، ستون‌ها) یکسان است.

> [!warning]+ اشتباهات رایج
> - قرار دادن Layout در پوشه اشتباه
> - فراموش کردن ایجاد `_ViewStart.cshtml`
> - ایجاد Section Required بدون تعریف آن در همه Pages
