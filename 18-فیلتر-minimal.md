# ۱۸. Minimal API — Filter Pipeline

## فیلتر چیست؟
اکستنشن Middleware داخل Endpoint. با داده‌های سطح بالا (پارامترها و Result) کار می‌کند، نه HttpContext خام.

```csharp
class ValidationFilter : IEndpointFilter {
    public async ValueTask<object?> InvokeAsync(
        EndpointFilterInvocationContext ctx,
        EndpointFilterDelegate next)
    {
        var emp = ctx.GetArgument<Employee>(0);
        if (emp.Salary < 0) return Results.BadRequest();
        return await next(ctx);
    }
}
// اتصال
app.MapPost("/employees", handler).AddEndpointFilter<ValidationFilter>();
```

## Multiple Filters → Pipeline
ترتیب ثبت = ترتیب اجرا. می‌توانید چند فیلتر پشت سر هم اضافه کنید.

## Middleware vs Filter
| Middleware | Filter |
|-----------|--------|
| HttpContext خام | پارامترها و Result |
| همه درخواست‌ها | Endpoint خاص |
| سطح پایین | سطح بالا |

## Key Points
- برای استخراج Validation/Logging از Endpoint Handler
- Short circuit با return result (بدون صدا زدن next)
