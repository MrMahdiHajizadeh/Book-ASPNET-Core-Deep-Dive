# ۹. MVC — Model Binding

تفاوت با Minimal API: پشتیبانی از Form Fields و [BindProperty].

## Form Fields
```csharp
[HttpPost] public IActionResult Create(string name, decimal salary) { ... }
// داده از form-urlencoded یا form-data
```

## Complex Types
```csharp
[HttpPost] public IActionResult Create(Employee emp) { ... }
// Properties model به صورت خودکار بایند می‌شوند
```

## Binding Source Attributes
```csharp
public IActionResult Get([FromRoute] int id, [FromQuery] string sort,
                         [FromHeader] string token, [FromForm] Employee emp)
```

## Input Formatter
قالب بدنه را مشخص می‌کند (JSON/XML). با `[Consumes]` attribute قابل تنظیم:
```csharp
[HttpPost] [Consumes("application/json")]
public IActionResult Create([FromBody] Employee emp)
```

## ModelState
```csharp
if (!ModelState.IsValid) return View(model);
```
خطاهای اعتبارسنجی را ذخیره می‌کند. `ModelState.AddModelError("key", "msg")` برای خطاهای سفارشی.

## [Bind] Attribute — Safety
برای جلوگیری از Over-Posting فقط فیلدهای مجاز بایند شوند:
```csharp
public IActionResult Create([Bind("Id,Name,Salary")] Employee emp)
```

## Prefix Binding
برای داده‌های تو در تو:
```csharp
public IActionResult Create([Bind(Prefix = "Emp")] Employee emp)
<!-- <input name="Emp.Name" /> -->
```

## Key Points
- Form fields: ویژگی منحصربه‌فرد MVC (Minimal API ندارد)
- `[FromBody]` برای JSON، `[FromForm]` برای فیلدهای فرم
- همیشه `ModelState.IsValid` را چک کنید
- `[Bind]` از Over-Posting جلوگیری می‌کند
