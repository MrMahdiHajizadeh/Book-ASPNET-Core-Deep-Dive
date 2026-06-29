# ۸. MVC Controllers — Routing

## Controller چیست؟
کلاسی که endpointهای مرتبط را گروه‌بندی می‌کند. هر متد عمومی = Action Method = Endpoint Handler.
```csharp
public class HomeController : Controller {
    public IActionResult Index() => View();
    [NonAction] public void Helper() { }
}
```

## Attribute Routing
```csharp
[Route("api/[controller]")]
public class ProductsController : Controller {
    [HttpGet("{id}")] public IActionResult Get(int id) => Ok();
    [HttpPost] public IActionResult Create([FromBody] Product p) => Created();
}
```

## Conventional Routing
```csharp
app.MapControllerRoute(name: "default", pattern: "{controller=Home}/{action=Index}/{id?}");
```
ترتیب مهم است: مسیرهای خاص اول تعریف شوند.

## Key Points
- `[NonAction]` متدهای عمومی غیر Endpoint
- Attribute routing برای Web API توصیه می‌شود
- Conventional routing برای برنامه‌های UI سنتی

## Area Routing
منطقه‌بندی برای ماژول‌های مجزا (مثل Admin, Blog):
```csharp
app.MapAreaControllerRoute("Admin", "Admin", "Admin/{controller=Home}/{action=Index}/{id?}");
```
```csharp
[Area("Admin")] public class DashboardController : Controller { }
```

## Route Constraints
محدود کردن پارامترها با نوع:
```csharp
[HttpGet("{id:int:min(1)}")]
[HttpGet("{slug:regex(^[a-z0-9-]+$)}")]
```
انواع: `int`, `bool`, `datetime`, `guid`, `long`, `min`, `max`, `range`, `alpha`, `regex`.

## Key Points
- `{id?}` = اختیاری — `{*slug}` = catch-all
- Route constraints = اعتبارسنجی در سطح مسیر
- محیط Middleware: UseRouting() سپس UseEndpoints()
- Multi-segment: `[Route("api/[controller]/[action]")]`
