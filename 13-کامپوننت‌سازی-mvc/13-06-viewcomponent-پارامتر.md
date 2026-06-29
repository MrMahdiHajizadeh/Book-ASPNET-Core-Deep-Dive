---
tags:
  - viewcomponent
  - پارامتر
  - mvc
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ پارامترهای ViewComponent
> با ارسال پارامتر به ViewComponent می‌توان آن را پویاتر و قابل استفاده در سناریوهای مختلف کرد. پارامترها از طریق متد Invoke دریافت می‌شوند.

# عبور پارامتر به ViewComponent

## تعریف پارامتر در کلاس

پارامترها به عنوان آرگومان‌های متد `Invoke` یا `InvokeAsync` تعریف می‌شوند:

```csharp
public class DepartmentListViewComponent : ViewComponent
{
    private readonly IDepartmentRepository _repo;

    public DepartmentListViewComponent(IDepartmentRepository repo)
    {
        _repo = repo;
    }

    public IViewComponentResult Invoke(string filter, int? departmentId = null)
    {
        var departments = _repo.GetDepartments(filter, departmentId);
        return View(departments);
    }
}
```

## ارسال پارامتر از View

با استفاده از یک anonymous object:

```cshtml
@await Component.InvokeAsync("DepartmentList", new { 
    filter = "Sales", 
    departmentId = 1 
})
```

## استفاده در ترکیب با JavaScript

می‌توان از طریق Controller به ViewComponent پارامتر ارسال کرد و نتیجه را با AJAX دریافت نمود:

```csharp
public IActionResult SearchDepartments(string filter)
{
    return ViewComponent("DepartmentList", new { filter });
}
```

## نام‌گذاری پارامترها

نام پارامترها در anonymous object باید دقیقاً با نام پارامترهای متد Invoke مطابقت داشته باشد (بدون در نظر گرفتن حروف بزرگ و کوچک).

[[13-00-فهرست-بخش|بازگشت به فهرست بخش]]

> [!tip]+ تشبیه
> پارامترهای ViewComponent مانند دستورالعمل‌هایی هستند که به یک سرآشپز می‌دهید: مواد اولیه (فیلتر) و مقدار (departmentId) را مشخص می‌کنید و سرآشپز غذای متناسب را تحویل می‌دهد.

> [!warning]+ اشتباهات رایج
> - عدم تطابق نام پارامتر در anonymous object با متد Invoke
> - فراموش کردن مقدار پیش‌فرض برای پارامترهای اختیاری
> - استفاده از نوع‌های پیچیده به عنوان پارامتر
