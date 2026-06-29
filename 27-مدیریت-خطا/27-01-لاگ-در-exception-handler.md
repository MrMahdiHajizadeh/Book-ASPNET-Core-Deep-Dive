---
tags:
  - exception
  - logcritical
  - middleware
  - مدیریت_خطا
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ چرا این مهم است؟
> خطاهای Handling نشده بحرانی‌ترین نوع خطا هستند — باید هم ثبت شوند (LogCritical) و هم پاسخ امن به کاربر برگردانند.

ترکیب Exception Handling با Logging — وقتی خطا رخ می‌دهد، باید آن را ثبت کنیم و به کاربر پاسخ مناسب بدهیم.


```csharp
public class ExceptionLoggingMiddleware
{
    private readonly RequestDelegate _next;
    private readonly ILogger<ExceptionLoggingMiddleware> _logger;

    public ExceptionLoggingMiddleware(
        RequestDelegate next,
        ILogger<ExceptionLoggingMiddleware> logger)
    {
        _next = next;
        _logger = logger;
    }

    public async Task InvokeAsync(HttpContext context)
    {
        try
        {
            await _next(context);
        }
        catch (Exception ex)
        {
            _logger.LogCritical(ex,
                "Unhandled exception occurred: {Message}", ex.Message);

            context.Response.StatusCode = 500;
            context.Response.ContentType = "application/json";

            var response = new
            {
                error = "Internal server error",
                requestId = context.TraceIdentifier
            };

            await context.Response.WriteAsJsonAsync(response);
        }
    }
}
```


```csharp
app.UseMiddleware<ExceptionLoggingMiddleware>();
```


خطاهای Handling نشده در Middleware بحرانی‌ترین نوع خطا هستند. باید از `LogCritical` استفاده کرد تا تیم عملیات بلافاصله مطلع شود. همچنین:

- `TraceIdentifier` را در پاسخ برگردانید تا کاربر بتواند خطا را گزارش کند
- هیچ‌وقت `ex.ToString()` یا Stack Trace را به کاربر نمایش ندهید
- خطا را در **Exception Handler** متمرکز کنید (تک‌مسئولیتی)

[[27-00-فهرست-بخش|بازگشت به فهرست بخش]]

---

> [!tip]+ تشبیه
> لاگ کردن Exception مثل زدن اعلام حریق است — در عین حال که آتش را خاموش می‌کنید (Response برگردانید)، به آتش‌نشانی هم خبر می‌دهید (LogCritical).

> [!warning]+ نکات مهم
> - قرار ندادن Exception Handler به عنوان اولین Middleware در Pipeline خطاهای middlewareهای قبلی را نمی‌گیرد
> - ننوشتن Exception detail در لاگ — همیشه `ex.ToString()` را به صورت کامل لاگ کنید
> - نمایش Stack Trace به کاربر — اطلاعات حساس مانند مسیر فایل‌ها و نام متدها فاش می‌شود


