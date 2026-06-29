---
tags:
  - razor_pages
  - page_based
  - mvc
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ چرا Razor Pages؟
> Razor Pages یک رویکرد صفحه‌محور است که توسعه وب را ساده‌تر و شهودی‌تر می‌کند. هر صفحه شامل یک فایل CSHTML و یک PageModel مرتبط است.

# چرا Razor Pages؟

MVC از الگوی Model-View-Controller پیروی می‌کند که یک رویکرد فناوری‌محور است. اما کاربر نهایی با صفحات سروکار دارد، نه Controllerها و Action Methodها.

## تفاوت دیدگاه

**MVC**: درخواست → Controller → Action Method → Model → View → Response

**Razor Pages**: درخواست → Page → PageModel (منطق + داده) → Page (نمایش)

## مزایای Razor Pages

- **ساختار صفحه‌محور**: منطق و نمایش هر صفحه در کنار هم قرار دارند
- **کد کمتر (Boilerplate)**: نیاز به Controller و Action Method جداگانه نیست
- **شهودی‌تر**: رابطه مستقیم بین URL و فایل‌های پروژه
- **هماهنگی با نیازمندی‌ها**: نیازمندی‌های پروژه معمولاً صفحه‌محور هستند

## معایب نسبی

- جداسازی نگرانی‌ها به تمیزی MVC نیست
- PageModel هم نقش Controller و هم Model را ایفا می‌کند
- برای پروژه‌های بزرگ با معماری پیچیده ممکن است محدودیت ایجاد کند

```csharp
// PageModel ساده
public class IndexModel : PageModel
{
    public string Message { get; set; }
    
    public void OnGet()
    {
        Message = "Hello from Razor Page!";
    }
}
```

[[14-00-فهرست-بخش|بازگشت به فهرست بخش]]

> [!tip]+ تشبیه
> MVC مانند آشپزخانه صنعتی است (تفکیک وظایف دقیق). Razor Pages مانند آشپزخانه خانگی است (هر آشپز هم برنامه‌ریزی می‌کند هم می‌پزد) - ساده‌تر و مستقیم‌تر.

> [!warning]+ اشتباهات رایج
> - انتخاب Razor Pages برای APIهای پیچیده (MVC مناسب‌تر است)
> - انتظار جداسازی نگرانی‌ها در حد MVC
> - استفاده نادرست از `BindProperty` برای همه properties
