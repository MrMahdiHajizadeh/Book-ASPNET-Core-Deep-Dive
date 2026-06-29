# ۲۱. Web API with Controllers

همان MVC pattern اما Output Formatter (JSON) به جای View Engine.

```csharp
[ApiController]
[Route("api/[controller]")]
public class EmployeesController : ControllerBase {
    [HttpGet] public IActionResult GetAll() => Ok(repo.GetAll());
    [HttpGet("{id}")] public IActionResult Get(int id) => Ok(repo.Get(id));
    [HttpPost] public IActionResult Create(Employee e) => CreatedAtAction(nameof(Get), new { id = e.Id }, e);
    [HttpPut("{id}")] public IActionResult Update(int id, Employee e) => Ok(repo.Update(id, e));
    [HttpDelete("{id}")] public IActionResult Delete(int id) => NoContent();
}
```

## [ApiController] مزایا
- Automatic 400 on invalid ModelState
- [FromBody] پیش‌فرض برای پارامترهای پیچیده
- مسئله یابی خودکار

## Content Negotiation
- کلاینت با `Accept: application/json` یا `Accept: application/xml` تعیین می‌کند
- پیش‌فرض JSON, XML اختیاری

## Minimal API vs Controllers
| Minimal API | Controllers |
|------------|-------------|
| ساده، کم boilerplate | ساختاریافته، Convention زیاد |
| مناسب Microservices | مناسب پروژه‌های بزرگ |
| بدون View | پشتیبانی از View + API |

## Key Points
- `ControllerBase` برای API (بدون پشتیبانی View)
- Token replacement: `[controller]` در Route
