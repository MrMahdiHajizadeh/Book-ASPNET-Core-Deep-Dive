---
tags:
  - mvc
  - controller
  - action_method
  - nona
  - ction
cssclasses:
  - rtl
dir: rtl
---

# Controller چیست و چرا؟

> [!abstract]+ چرا این مهم است؟
> Controller هسته اصلی معماری MVC است — درک ساختار آن پایه همه توسعه‌های بعدی در ASP.NET Core است.


---

## Controller = کلاسی برای گروه‌بندی Endpointها

Controller یک کلاس عمومی است که از `Controller` (در `Microsoft.AspNetCore.Mvc`) ارث‌بری می‌کند و گروهی از **Action Method**ها را در خود جای می‌دهد. هر Action یک متد عمومی در Controller است که به یک endpoint نگاشت می‌شود.


```csharp
public class EmployeeController : Controller
{
    public IActionResult Index()
    {
        return View(); // نمایش لیست کارمندان
    }

    public IActionResult Details(int id)
    {
        var emp = repository.Get(id);
        if (emp is null) return NotFound();
        return View(emp); // نمایش جزییات کارمند
    }
}
```


## Action Method = هندلر Endpoint

هر متد عمومی در Controller یک **Action** نامیده می‌شود. ASP.NET Core به صورت خودکار متدهای عمومی را به عنوان Action تشخیص می‌دهد و درخواست‌های HTTP را به آن‌ها مسیریابی می‌کند.

## NonAction Attribute

اگر متدی در Controller دارید که نمی‌خواهید به عنوان Action شناسایی شود، از `[NonAction]` استفاده کنید:


```csharp
public class EmployeeController : Controller
{
    public IActionResult Index() => View();

    [NonAction]
    public Employee GetEmployee(int id) // این متد Action نیست
    {
        return repository.Get(id);
    }
}
```


بدون `[NonAction]`، ASP.NET Core سعی می‌کند `GetEmployee` را هم به یک endpoint مسیریابی کند.

## تفاوت Controller با Minimal API

| ویژگی | Controller | Minimal API |
|--------|------------|-------------|
| ساختار | کلاس با متدهای متعدد | Lambda یا متد ایستا |
| میراث | ارث‌بری از `Controller` | بدون ارث‌بری |
| View | پشتیبانی کامل از `View()` | بدون پشتیبانی از View |
| پیچیدگی | مناسب پروژه‌های بزرگ | مناسب پروژه‌های کوچک/میکرو |

---

## خلاصه

- Controller = کلاس گروه‌بندی Actionهای مرتبط
- Action Method = متد عمومی در Controller که endpoint است
- `[NonAction]` = جلوگیری از شناسایی متد به عنوان Action

> [!note]
> [[08-02-مسیریابی-ویژگی|درس بعد: مسیریابی ویژگی]]

---

> [!tip]+ تشبیه
> Controller = یک مدیر دپارتمان در شرکت که کارها را بین اعضای تیم تقسیم می‌کند. هر Action یک وظیفه مشخص است.

> [!warning]+ اشتباهات رایج
> - فراموش کردن `[NonAction]` برای متدهای کمکی باعث خطای مسیریابی می‌شود
> - Controllerها نباید خیلی بزرگ شوند — هر Controller باید یک دامنه مشخص داشته باشد
> - متدهای private به صورت خودکار Action محسوب نمی‌شوند، نیازی به `[NonAction]` ندارند

[[تمرینات/تمرینات-بخش-۸|رفتن به تمرینات این بخش]]
