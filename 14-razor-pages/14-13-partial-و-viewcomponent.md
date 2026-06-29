---
tags:
  - partial_view
  - viewcomponent
  - razor_pages
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ Partial View و ViewComponent در Razor Pages
> Partial View و ViewComponent در Razor Pages دقیقاً مانند MVC کار می‌کنند. تنها تفاوت در مسیر قرارگیری پوشه‌هاست.

# Partial View و ViewComponent در Razor Pages

## Partial View در Razor Pages

Partial Viewها مانند MVC هستند اما می‌توانند در پوشه `Pages` نیز قرار گیرند:

```cshtml
@* استفاده از Partial View *@
@await Html.PartialAsync("_MyPartialView")
```

مکانیسم کشف مشابه MVC است: ابتدا در پوشه جاری، سپس در `Pages/Shared` و سپس در `Views/Shared` جستجو می‌کند.

## Partial View با Model

```cshtml
@* استفاده از Partial View با Model *@
@await Html.PartialAsync("_EmployeeDetail", Model.EmployeeViewModel)
```

## ViewComponent در Razor Pages

ساختار ViewComponent در Razor Pages مانند MVC است، با این تفاوت که پوشه Viewها به جای `Views/Shared/Components` در `Pages/Shared/Components` قرار می‌گیرد:

```
Pages/
  Shared/
    Components/
      EmployeeList/
        Default.cshtml
```

## کلاس ViewComponent

```csharp
public class EmployeeListViewComponent : ViewComponent
{
    private readonly IEmployeeRepository _repo;
    
    public EmployeeListViewComponent(IEmployeeRepository repo)
    {
        _repo = repo;
    }
    
    public IViewComponentResult Invoke(string filter)
    {
        var employees = _repo.GetEmployees(filter);
        return View(employees);
    }
}
```

## استفاده از ViewComponent در Razor Page

```cshtml
@await Component.InvokeAsync("EmployeeList", new { filter = "" })
```

[[14-00-فهرست-بخش|بازگشت به فهرست بخش]]

> [!tip]+ تشبیه
> استفاده از Partial View و ViewComponent در Razor Pages مانند استفاده از همان ابزارها در آشپزخانه‌ای دیگر است. ابزارها یکی هستند فقط جایشان فرق می‌کند.

> [!warning]+ اشتباهات رایج
> - قرار دادن ViewComponentها در مسیر MVC (`Views/Shared`) به جای مسیر Razor Pages
> - فراموش نکردن این نکته که `viewComponent` که در MVC نوشته شده در Razor Pages هم کار می‌کند
