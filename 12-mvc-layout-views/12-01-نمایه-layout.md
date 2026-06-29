---
tags:
  - mvc
  - layout
  - razor_view
  - render_body
  - shared
cssclasses:
  - rtl
dir: rtl
---

# نمای Layout

> [!abstract]+ چرا این مهم است؟
> بدون Layout، باید HTML تگ‌های مشترک (head, body, CSS) را در هر View تکرار کنید. Layout این عناصر تکراری را یکجا تعریف کرده و اصل DRY را رعایت می‌کند.

## مشکل: تکراری بودن HTML در همه Viewها

همه Viewها دارای `<html>`، `<head>`، `<body>` و لینک‌های CSS یکسان هستند. این تکرار خلاف اصل DRY است.

## راه‌حل: فایل Layout

Layout یک فایل `.cshtml` است که ساختار اصلی صفحه را تعریف می‌کند و از `@RenderBody()` به عنوان placeholder برای محتوای منحصربه‌فرد هر View استفاده می‌کند:

```cshtml
<!DOCTYPE html>
<html>
<head>
    <link rel="stylesheet" href="~/lib/bootstrap/css/bootstrap.min.css" />
</head>
<body>
    <nav><!-- Navigation bar --></nav>
    <div class="container">
        @RenderBody()  @* محتوای هر View در اینجا قرار می‌گیرد *@
    </div>
</body>
</html>
```

## اتصال View به Layout

هر View با تنظیم `Layout` به فایل layout متصل می‌شود:

```cshtml
@{
    Layout = "_Layout";
}
<!-- فقط محتوای منحصربه‌فرد این صفحه -->
```

## Convention: Shared Folder

طبق convention، Layoutها در پوشه `Views/Shared/_Layout.cshtml` قرار می‌گیرند. اگر Layout در آنجا باشد،只需 نام فایل را بدهید:

```cshtml
@{
    Layout = "_Layout"; // جستجو در Views/Shared
}
```

## مثال: منوی ناوبری

می‌توانید یک منوی ناوبری در Layout تعریف کنید که در همه صفحات نمایش داده شود:

```cshtml
<nav class="navbar navbar-expand-lg navbar-dark bg-dark">
    <a class="navbar-brand" href="/">Departments</a>
    <div class="collapse navbar-collapse">
        <ul class="navbar-nav">
            <li class="nav-item">
                <a class="nav-link" href="/">Home</a>
            </li>
            <li class="nav-item">
                <a class="nav-link" href="/department">Departments</a>
            </li>
        </ul>
    </div>
</nav>
```

> [!tip]+ تشبیه
> Layout مانند قالب یک مجله است. هر صفحه (View) محتوای متفاوتی دارد اما همه از قالب یکسان (سربرگ، فوتر، ستون‌بندی) پیروی می‌کنند. `@RenderBody()` جای خالی است که محتوای هر شماره در آن قرار می‌گیرد.

> [!warning]+ اشتباهات رایج
> - فراموش نکنید `@RenderBody()` را در Layout قرار دهید — بدون آن، محتوای Viewها نمایش داده نمی‌شود
> - فایل‌های Layout را در `Views/Shared` قرار دهید مگر اینکه نیاز به Layout مختص یک کنترلر داشته باشید
> - اگر Layout تغییر کند، همه Viewها به‌طور خودکار به‌روز می‌شوند — نیازی به تغییر تک‌تک Viewها نیست

[[12-00-فهرست-بخش|بازگشت به فهرست بخش]]
