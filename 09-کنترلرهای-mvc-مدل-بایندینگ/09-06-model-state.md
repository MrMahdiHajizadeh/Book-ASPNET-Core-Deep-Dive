---
tags:
  - mvc
  - model_validation
  - model_state
  - data_annotation
  - apicontroller
cssclasses:
  - rtl
dir: rtl
---

# Model State

> [!abstract]+ چرا این مهم است؟
> برخلاف Minimal API، خطاهای اعتبارسنجی در کنترلرهای MVC به‌طور خودکار خطای 400 برنمی‌گردانند. Model State مکانیزم ذخیره و کنترل این خطاهاست.

## مشکل: خطاها نادیده گرفته می‌شوند

اگر از data annotation مانند `[Required]` استفاده کنید و داده معتبر نباشد، کنترلر خطا نمی‌دهد:

```csharp
public class Department
{
    public int Id { get; set; }
    [Required]
    public string Name { get; set; }
}

// اگر Name ارسال نشود، department.Name = null اما خطایی نیست
public IActionResult Create([FromBody] Department department)
```

## دسترسی به Model State

خطاها در پراپرتی `ModelState` ذخیره می‌شوند — یک دیکشنری که کلید آن نام فیلد و مقدار آن `ModelStateEntry` است:

```csharp
if (!ModelState.IsValid)
{
    foreach (var entry in ModelState.Values)
    {
        foreach (var error in entry.Errors)
        {
            Console.WriteLine(error.ErrorMessage);
        }
    }
}
```

## افزودن خطای دستی

می‌توانید با `AddModelError` خطاهای خود را به Model State اضافه کنید:

```csharp
ModelState.AddModelError("Description", "توضیحات الزامی است");
```

## `[ApiController]` — رفتار مشابه Minimal API

اگر از `[ApiController]` استفاده کنید، MVC مانند Minimal API رفتار کرده و بلافاصله خطای 400 Bad Request برمی‌گرداند:

```csharp
[ApiController]
[Route("api/[controller]")]
public class DepartmentsController : Controller
{
    [HttpPost]
    public IActionResult Create(Department department)
    {
        // اگر ModelState معتبر نباشد، خودکار 400 Bad Request برمی‌گردد
    }
}
```

> [!tip]+ تشبیه
> Model State مانند یک دفتر یادداشت خطاهاست. در Minimal API، به‌محض مشاهده خطا، فریاد زده و همه را مطلع می‌کند (400 Bad Request). در MVC، خطاها را یادداشت می‌کند و به شما اختیار می‌دهد که چه واکنشی نشان دهید.

> [!warning]+ اشتباهات رایج
> - فراموش نکنید که با وجود data annotation، خطاها به‌طور خودکار بازگردانده نمی‌شوند — باید `ModelState.IsValid` را بررسی کنید
> - `[ApiController]` رفتار پیش‌فرض را تغییر می‌دهد — اگر قصد API دارید از آن استفاده کنید
> - ‍Model State یک دیکشنری تو در تو است — برای دسترسی به خطاها باید حلقه بزنید

[[09-00-فهرست-بخش|بازگشت به فهرست بخش]]
