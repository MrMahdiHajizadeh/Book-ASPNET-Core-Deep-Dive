# ۱۷. DI در MVC و Razor Pages

## Constructor Injection
تبدیل Repository Static به Instance + Interface:

```csharp
// ۱. حذف static
public class EmployeeRepo : IEmployeeRepo { ... }
// ۲. استخراج Interface
// ۳. ثبت در DI
builder.Services.AddSingleton<IEmployeeRepo, EmployeeRepo>();
// ۴. تزریق در Controller
public class HomeController(IEmployeeRepo repo) : Controller { ... }
// یا در PageModel
public class IndexModel(IEmployeeRepo repo) : PageModel { ... }
```

## Key Points
- Register → Inject → Use
- Same pattern: Minimal API, MVC, Razor Pages
