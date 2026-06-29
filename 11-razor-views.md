# ۱۱. MVC — Razor Views

## MVC Pattern
- **Model:** داده و منطق تجاری
- **View:** UI (HTML) — فایل‌های .cshtml
- **Controller:** هماهنگ‌کننده

## Razor Syntax
```cshtml
@model Employee                     // اعلام نوع مدل
@Model.Name                         // عبارت ضمنی (Implicit)
@(2 + 2)                            // عبارت صریح (Explicit)
@{ var x = 10; }                    // بلوک کد
@if (condition) { <p>true</p> }      // شرطی
@foreach (var e in list) { <tr>...</tr> } // تکرار
@for (int i = 0; i < 10; i++) { }
@Model.Name                         // خط لیترال
<text>plain text</text>             // تگ متنی
@* comment *@                       // کامنت
```

## ViewData / ViewBag
```csharp
ViewData["Key"] = "value";  // Dictionary
ViewBag.Key = "value";      // dynamic
```
در View: `@ViewData["Key"]` یا `@ViewBag.Key`

## Strongly-Typed View (توصیه شده)
```csharp
return View(employee); // مدل قوی
```
```cshtml
@model Employee
<h1>@Model.Name</h1>
```

## HTML Helpers
```cshtml
@Html.DisplayFor(m => m.Name)     // نمایش
@Html.EditorFor(m => m.Name)      // ویرایش
@Html.LabelFor(m => m.Name)       // برچسب
@Html.TextBoxFor(m => m.Name)     // تکست باکس
@Html.ValidationMessageFor(m => m.Name) // خطا
@Html.BeginForm()                 // فرم
@Html.ActionLink("Home", "Index") // لینک
@Html.Partial("_Card", item)      // Partial
```
مزیت: strongly-typed + intellisense + اعتبارسنجی خودکار.

## Key Points
- View discovery: `Views/{Controller}/{Action}.cshtml`
- `@` شروع کننده کد C# در Razor
- Strongly-Typed Views > ViewData/ViewBag
- HTML Helpers = strongly-typed helpers
