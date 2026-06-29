---
tags:
  - mvc
  - layout
  - nested_layout
  - multiple_layouts
  - shared
cssclasses:
  - rtl
dir: rtl
---

# چندین Layout و Layout تو در تو

> [!abstract]+ چرا این مهم است؟
> گاهی بخش‌های مختلف یک برنامه نیاز به ظاهر متفاوت دارند. با چندین Layout یا Layout تو در تو می‌توانید این نیاز را بدون تکرار کد برآورده کنید.

## چندین Layout مجزا

می‌توانید Layoutهای مختلفی برای بخش‌های مختلف برنامه داشته باشید. مثلاً یک Layout برای صفحات عمومی و یکی برای پنل مدیریت:

```cshtml
@* Views/Shared/_Layout.cshtml — عمومی *@
@* Views/Department/_Layout.cshtml — مخصوص بخش Department *@
```

هر View با توجه به محل قرارگیری، Layout متناسب را پیدا می‌کند. ابتدا در پوشه خودش و سپس در `Shared` جستجو می‌شود.

## Layout تو در تو (Nested Layout)

یک Layout می‌تواند Layout دیگری را به عنوان الگوی خود استفاده کند. Layout داخلی، محتوای Layout بیرونی را با `@RenderBody()` پر می‌کند:

```cshtml
@* Views/Department/_Layout.cshtml — Layout داخلی *@
@{
    Layout = "~/Views/Shared/_Layout.cshtml"; // ارجاع به Layout بیرونی
}
<h1>Department Management</h1>
<hr />
@RenderBody()
```

```cshtml
@* Views/Shared/_Layout.cshtml — Layout بیرونی *@
<!DOCTYPE html>
<html>
<head><title>@ViewBag.Title</title></head>
<body>
    <div class="container">
        @RenderBody()  @* محتوای Layout داخلی اینجا قرار می‌گیرد *@
    </div>
</body>
</html>
```

## نحوه کار Nested Layout

- Layout بیرونی (`Shared/_Layout`) ساختار کامل HTML را دارد
- Layout داخلی (`Department/_Layout`) فقط بخش خاص (مثل عنوان) را اضافه می‌کند و `@RenderBody()` خود را به محتوای View متصل می‌کند
- در نهایت، View (مثل `Index.cshtml`) محتوای نهایی را تأمین می‌کند

> [!tip]+ تشبیه
> Nested Layout مانند جعبه‌های تو در تو است. جعبه بیرونی (Shared Layout) بزرگ‌ترین است. جعبه میانی (Department Layout) محتوایی اضافه می‌کند. جعبه درونی (View) محتوای نهایی را دارد. هر کدام یک `@RenderBody()` مثل فضای خالی برای جعبه بعدی است.

> [!warning]+ اشتباهات رایج
> - در Nested Layout، Layout داخلی باید با مسیر کامل به Layout بیرونی ارجاع دهد، در غیر این صورت دچار circular reference می‌شود
> - هر Layout باید دقیقاً یک `@RenderBody()` داشته باشد
> - Layoutهای خیلی عمیق (بیش از ۲-۳ سطح) خوانایی کد را کاهش می‌دهند

[[12-00-فهرست-بخش|بازگشت به فهرست بخش]]
