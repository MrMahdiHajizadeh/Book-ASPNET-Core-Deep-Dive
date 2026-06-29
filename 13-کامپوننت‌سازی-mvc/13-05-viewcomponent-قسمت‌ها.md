---
tags:
  - viewcomponent
  - کامپوننت
  - mvc
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ بخش‌های اصلی ViewComponent
> ViewComponent از دو بخش تشکیل شده: یک کلاس C# برای منطق و یک View برای نمایش UI. این دو با هم یک کامپوننت کامل و خودکفا می‌سازند.

# بخش‌های اصلی ViewComponent

ViewComponent برخلاف Partial View، منطق تجاری را نیز کپسوله می‌کند. این یعنی داده‌ها را خودش از Repository یا Service دریافت می‌کند.

## ساختار کلاس ViewComponent

کلاس ViewComponent باید یکی از شرایط زیر را داشته باشد:
1. نام آن به `ViewComponent` ختم شود
2. از کلاس پایه `ViewComponent` ارث‌بری کند
3. دارای ویژگی `[ViewComponent]` باشد

```csharp
public class DepartmentListViewComponent : ViewComponent
{
    private readonly IDepartmentRepository _repo;

    public DepartmentListViewComponent(IDepartmentRepository repo)
    {
        _repo = repo;
    }

    public IViewComponentResult Invoke()
    {
        var departments = _repo.GetDepartments();
        return View(departments); // Model = لیست دپارتمان‌ها
    }
}
```

## ساختار View (Default.cshtml)

مسیر پیش‌فرض: `Views/Shared/Components/{ComponentName}/Default.cshtml`

```cshtml
@* Views/Shared/Components/DepartmentList/Default.cshtml *@
@model IEnumerable<Department>

<div class="department-list">
    @foreach (var dept in Model)
    {
        <div class="department-item">@dept.Name</div>
    }
</div>
```

## نحوه استفاده در View

```cshtml
@await Component.InvokeAsync("DepartmentList")
```

> [!NOTE]
> متد Invoke همیشه باید `IViewComponentResult` برگرداند. می‌توان از `Invoke` (همزمان) یا `InvokeAsync` (ناهمزمان) استفاده کرد.

[[13-00-فهرست-بخش|بازگشت به فهرست بخش]]

> [!tip]+ تشبیه
> ViewComponent مانند یک رستوران کوچک است: هم آشپزخانه (کلاس C#) و هم سالن سرو (View) را دارد و می‌تواند به صورت مستقل به مشتری (View والد) خدمات دهد.

> [!warning]+ اشتباهات رایج
> - قرار دادن ViewComponent در مسیر اشتباه
> - عدم تطابق نام پوشه با نام کامپوننت
> - استفاده از ViewComponent برای منطق بسیار ساده (Partial View کافی است)
