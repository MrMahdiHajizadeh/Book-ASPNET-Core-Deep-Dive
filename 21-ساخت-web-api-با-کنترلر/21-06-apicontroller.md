---
tags:
  - apicontroller
  - automatic_400
  - frombody
  - model_validation
  - problem_details
  - webapi
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ چرا این مهم است؟
> `[ApiController]` مثل کیوسک سلف‌سرویس با اعتبارسنجی خودکار است — مشتری اشتباه کند، دستگاه خودش خطا را نشان می‌دهد.


---

اتریبیوت `[ApiController]` روی Controller اعمال می‌شود و چندین قابلیت خودکار اضافه می‌کند.


بدون `[ApiController]` باید خودتان `ModelState.IsValid` را چک کنید. با این اتریبیوت، اگر Model Validation نامعتبر باشد، به طور خودکار **400 Bad Request** با Problem Details برمی‌گردد:


```csharp
[ApiController]
[Route("api/[controller]")]
public class EmployeesController : ControllerBase
{
    [HttpPost]
    public IActionResult Create(Employee employee) // اگر نامعتبر باشد → 400 خودکار
    {
        // بدون ApiController باید if(!ModelState.IsValid) می‌نوشتیم
        _repo.Add(employee);
        return CreatedAtAction(...);
    }
}
```


اگر پارامتر یک **کلاس مختلط** باشد، `[ApiController]` به طور خودکار آن را از **بدنه (Body)** می‌خواند. دیگر نیازی به `[FromBody]` نیست:

| موقعیت | بدون ApiController | با ApiController |
|--------|-------------------|----------------|
| پارامتر کلاس | `[FromBody] Employee emp` | `Employee emp` (خودکار Body) |
| پارامتر ساده | `int id` (از Route) | `int id` (از Route) |


- پارامترهای ساده (`int id`) → از Route گرفته می‌شوند
- پارامترهای `[FromQuery]` → از Query String گرفته می‌شوند


خطاهای 400 با فرمت استاندارد **Problem Details (RFC 7807)** برمی‌گردند.


اگر نیاز به سفارشی‌سازی دارید:


```csharp
builder.Services.AddControllers()
    .ConfigureApiBehaviorOptions(options =>
    {
        options.SuppressModelStateInvalidFilter = true; // غیرفعال کردن 400 خودکار
    });
```


[[21-07-توافق-محتوا|درس بعد: توافق محتوا]]


> [!tip]+ تشبیه
> `[ApiController]` مثل کیوسک سلف‌سرویس با سیستم اعتبارسنجی خودکار است — مشتری (کلاینت) اگر اشتباه کند، دستگاه خودش خطا را نشان می‌دهد.

> [!warning]+ اشتباهات رایج
> - **فراموش کردن [ApiController] باعث می‌شود validation خودکار کار نکند** — حتماً این اتریبیوت را اضافه کنید
> - با `[ApiController]` دیگر نیازی به `[FromBody]` نیست — پارامترهای کلاس مختلط خودکار از Body خوانده می‌شوند
> - اگر نیاز به سفارشی‌سازی دارید، از `ConfigureApiBehaviorOptions` استفاده کنید

[[تمرینات/تمرینات-بخش-۲۱|رفتن به تمرینات این بخش]]

