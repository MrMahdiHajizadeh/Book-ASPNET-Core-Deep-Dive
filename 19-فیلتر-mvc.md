# ۱۹. MVC & Razor Pages — Filter Pipeline

۵ نوع فیلتر با ۳ مرحله: Model Binding → Action → Result

| فیلتر | زمان اجرا | کاربرد |
|-------|----------|--------|
| Authorization | اولین | بررسی دسترسی |
| Resource | قبل/بعد Model Binding | Caching |
| Exception | هنگام خطا | مدیریت خطا |
| Action | قبل/بعد Action | Validation |
| Result | قبل/بعد Result | تغییر خروجی |

```csharp
public class MyActionFilter : IActionFilter {
    public void OnActionExecuting(ActionExecutingContext ctx) { }
    public void OnActionExecuted(ActionExecutedContext ctx) { }
}
// اعمال
[TypeFilter(typeof(MyActionFilter))]
public class HomeController : Controller { ... }
```

## Filter Scopes
- **Global:** `builder.Services.AddControllers(x => x.Filters.Add<MyFilter>())`
- **Controller:** `[TypeFilter]` روی کلاس
- **Action:** `[TypeFilter]` روی متد

ترتیب اجرا: Global → Controller → Action (بر اساس `Order` property)

## Key Points
- Authorization Filter می‌تواند Short circuit کند
- Exception Filter فقط exceptions پردازش‌نشده را می‌گیرد
- PageFilter = معادل ActionFilter برای Razor Pages
