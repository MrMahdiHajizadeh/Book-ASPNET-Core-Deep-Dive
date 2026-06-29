---
tags:
  - api_controller
  - api_route
  - attribute_routing
  - route
  - route_attribute
  - routing
  - webapi
  - مسیریابی
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ چرا این مهم است؟
> `[Route]` مثل آدرس پستی هر ساختمان است — مشخص می‌کند کلاینت‌ها از چه راهی به API شما دسترسی دارند.


---

در Web API، مسیریابی با اتریبیوت `[Route]` روی Controller و Actionها انجام می‌شود.


```csharp
[Route("api/[controller]")]
[ApiController]
public class EmployeesController : ControllerBase
{
    [HttpGet]
    public IActionResult GetAll() { ... }
    
    [HttpGet("{id}")]
    public IActionResult GetById(int id) { ... }
}
```


در مثال بالا:
- `EmployeesController` → مسیر `api/employees`
- `GetAll()` → `GET api/employees`
- `GetById(int id)` → `GET api/employees/5`


Route نهایی ترکیبی از Route Controller + Route Action است:

| Route Controller | Route Action | مسیر نهایی |
|-----------------|-------------|-----------|
| `api/[controller]` | `[HttpGet]` | `api/employees` |
| `api/[controller]` | `[HttpGet("{id}")]` | `api/employees/5` |
| `api/[controller]` | `[HttpPost]` | `api/employees` |


- `api/[controller]` — `[controller]` به نام Controller (بدون پسوند "Controller") تبدیل می‌شود
- Routeها به حروف کوچک و بزرگ حساس نیستند
- می‌توانید Route ثابت هم استفاده کنید: `[Route("api/employees")]`

[[21-04-جایگزینی-توکن|درس بعد: جایگزینی توکن]]


> [!tip]+ تشبیه
> `[Route]` مثل آدرس پستی روی ساختمان است — `[controller]` مثل تابلوی «سازمان فناوری اطلاعات» روی درب ورودی یک بخش خاص.

> [!warning]+ اشتباهات رایج
> - `[controller]` را حتماً در Route Controller استفاده کنید تا با تغییر نام کلاس، Route به‌روز شود
> - Route نهایی ترکیب Route Controller + Route Action است — مراقب `/` اضافی باشید
> - Routeها به حروف کوچک و بزرگ حساس نیستند اما رعایت یک دستورالعمل واحد توصیه می‌شود

[[تمرینات/تمرینات-بخش-۲۱|رفتن به تمرینات این بخش]]

