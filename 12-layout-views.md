# ۱۲. MVC — Layout Views

## _Layout.cshtml
قالب مشترک همه صفحات. `@RenderBody()` جایگزین محتوای خاص هر صفحه می‌شود.
```cshtml
<html><head>...</head><body>
  @RenderBody()
  @await RenderSectionAsync("Scripts", required: false)
</body></html>
```

## Convention
- قرارگیری: `Views/Shared/_Layout.cshtml`
- تنظیم Layout در هر View: `@{ Layout = "_Layout"; }`
- Layout می‌تواند از Layout دیگر ارث‌بری کند (Nested Layout)

## _ViewStart.cshtml
قبل از هر View اجرا می‌شود. تنظیم Layout به صورت مرکزی:
```cshtml
@{ Layout = "_Layout"; }
```
چندین `_ViewStart.cshtml` می‌توان داشت (یکی در `Views/` و یکی در `Views/Admin/`). ترتیب اجرا: از ریشه به پوشه جاری.

## _ViewImports.cshtml
directiveهای مشترک: `@using`, `@addTagHelper`, `@inject`
```cshtml
@using MyApp.Models
@addTagHelper *, Microsoft.AspNetCore.Mvc.TagHelpers
@using Microsoft.AspNetCore.Mvc.Razor
```

## Sections
قسمت‌های خاص در Layout که هر View می‌تواند پر کند:
```cshtml
@section Scripts { <script>...</script> }
```

## Layout با داده (DI)
تزریق سرویس مستقیم در Layout با `@inject`:
```cshtml
@inject IOptions<AppSettings> Options
<title>@Options.Value.Title</title>
```

## Key Points
- Layout = DRY برای HTML تکراری
- _ViewStart = Layout مرکزی (چندتایی = سلسله‌مراتبی)
- _ViewImports = usingهای سراسری و Tag Helpers
- Sections = تزریق محتوای خاص View در Layout
- `@inject` = DI مستقیم در View
