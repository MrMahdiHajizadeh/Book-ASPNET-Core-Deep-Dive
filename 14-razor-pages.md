# ۱۴. Razor Pages

Page‌محور به جای Controller‌محور. هر صفحه = .cshtml + .cshtml.cs

```csharp
public class IndexModel : PageModel {
    public void OnGet() { }
    public IActionResult OnPost() { return Page(); }
}
```

## Route Template
```cshtml
@page "{id:int}"
@page "{category?}/{id:int?}"
```

## Handlerها
`OnGet` / `OnPost` / `OnGetDelete` / `OnPostEdit` — با `handler=Delete` در URL
```cshtml
<a asp-page="Index" asp-route-handler="Delete" asp-route-id="@e.Id">Delete</a>
```

## Model Binding
```csharp
[BindProperty] public string Name { get; set; }
[BindProperty(SupportsGet = true)] public string Search { get; set; }
```
`SupportsGet = true` برای جستجو در GET.

## Antiforgery Token
Razor Pages به صورت خودکار CSRF protection دارد. برای AJAX:
```cshtml
@inject Microsoft.AspNetCore.Antiforgery.IAntiforgery Xsrf
@functions { public string Token => Xsrf.GetAndStoreTokens(HttpContext).RequestToken; }
```

## Results
```csharp
return Page();              // همان صفحه
return RedirectToPage("Index");  // صفحه دیگر
return RedirectToPage("/Admin/List");  // مسیر مطلق
return NotFound();          // 404
return Forbid();            // 403
```

## PageModel Lifecycle
`OnGetAsync` → `Page()` → `OnPostAsync` → `RedirectToPage()`
همچنین:
- `OnPageHandlerExecuting` — قبل از اجرای Handler
- `OnPageHandlerExecuted` — بعد از اجرای Handler

## Key Points
- Handlerها با OnGet/OnPost شروع می‌شوند
- Route از @page تعیین می‌شود
- `SupportsGet` برای بایندینگ در GET
- Antiforgery به صورت پیش‌فرض فعال است
