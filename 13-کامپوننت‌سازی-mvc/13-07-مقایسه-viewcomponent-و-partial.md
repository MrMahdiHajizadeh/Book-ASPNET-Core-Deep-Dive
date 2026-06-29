---
tags:
  - comparison
  - viewcomponent
  - partial_view
  - mvc
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ تفاوت ViewComponent و Partial View
> Partial View فقط UI را کپسوله می‌کند در حالی که ViewComponent هم UI و هم منطق تجاری را همراه دارد. انتخاب بین این دو به نیاز شما بستگی دارد.

# مقایسه ViewComponent و Partial View

## محدودیت Partial View

Partial View تنها یک View است و داده‌ها باید از View والد تأمین شوند. این یعنی منطق بارگذاری داده در Controller یا Action Method والد قرار دارد که باعث می‌شود کپسوله‌سازی کامل نباشد.

```cshtml
@* Partial View - داده از والد می‌آید *@
@model List<Department>
@foreach (var dept in Model)
{
    <div>@dept.Name</div>
}
```

```csharp
// Controller - منطق اینجاست نه در Partial View
public IActionResult Index()
{
    var departments = _repo.GetDepartments();
    return View(departments);
}
```

## مزیت ViewComponent

ViewComponent شامل منطق است و داده را خودش دریافت می‌کند:

```csharp
public class DepartmentListViewComponent : ViewComponent
{
    private readonly IDepartmentRepository _repo;
    
    public IViewComponentResult Invoke()
    {
        var departments = _repo.GetDepartments();
        return View(departments);
    }
}
```

## جدول مقایسه

| ویژگی | Partial View | ViewComponent |
|-------|-------------|---------------|
| کپسوله‌سازی UI | بله | بله |
| کپسوله‌سازی منطق | خیر | بله |
| دریافت داده از DI | خیر | بله |
| قابلیت تست | محدود | کامل |
| سادگی | بالا | متوسط |
| پیچیدگی | کم | بیشتر |

## چه زمانی از کدام استفاده کنیم؟

- **Partial View**: برای بخش‌های ساده UI که منطق جداگانه ندارند یا داده از والد تأمین می‌شود
- **ViewComponent**: وقتی کامپوننت نیاز به منطق مستقل، دسترسی به سرویس‌ها یا قابلیت تست دارد

[[13-00-فهرست-بخش|بازگشت به فهرست بخش]]

> [!tip]+ تشبیه
> Partial View مانند یک قاب عکس خالی است (شما عکس را تهیه می‌کنید)، در حالی که ViewComponent مانند یک قاب عکس هوشمند است که خودش عکس مناسب را از گالری انتخاب می‌کند.
