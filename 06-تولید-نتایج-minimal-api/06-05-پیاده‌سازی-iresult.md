---
tags:
  - minimal_api
  - iresult
  - custom_result
  - پیاده‌سازی
cssclasses:
  - rtl
dir: rtl
---

# پیاده‌سازی IResult سفارشی

> [!abstract]+ چرا این مهم است؟
> با پیاده‌سازی `IResult` می‌توانید هر نوع خروجی دلخواهی (CSV، HTML، PDF) را از endpoint خود برگردانید.


---

## چرا IResult سفارشی؟

گاهی نیاز به یک نتیجه خاص دارید که متدهای آماده `Results` یا `TypedResults` آن را پوشش نمی‌دهند. مثلاً بازگشت یک فایل CSV، یک HTML سفارشی، یا ترکیبی از چند نوع خروجی. در این موارد اینترفیس `IResult` را پیاده‌سازی می‌کنید.

## ساختار IResult


```csharp
public interface IResult
{
    Task ExecuteAsync(HttpContext httpContext);
}
```


## مثال: Custom CSV Result


```csharp
public class CsvResult<T> : IResult
{
    private readonly IEnumerable<T> _data;
    private readonly string _fileName;

    public CsvResult(IEnumerable<T> data, string fileName)
    {
        _data = data;
        _fileName = fileName;
    }

    public async Task ExecuteAsync(HttpContext httpContext)
    {
        httpContext.Response.StatusCode = 200;
        httpContext.Response.ContentType = "text/csv";
        httpContext.Response.Headers.ContentDisposition 
            = $"attachment; filename={_fileName}";

        await using var writer = new StreamWriter(httpContext.Response.Body);
        // نوشتن هدر CSV
        var properties = typeof(T).GetProperties();
        await writer.WriteLineAsync(
            string.Join(",", properties.Select(p => p.Name)));
        // نوشتن ردیف‌ها
        foreach (var item in _data)
        {
            var values = properties
                .Select(p => p.GetValue(item)?.ToString() ?? "");
            await writer.WriteLineAsync(string.Join(",", values));
        }
    }
}
```


## استفاده از Custom Result

می‌توانید یک متد کمکی در کلاسی شبیه `Results` ایجاد کنید، یا مستقیماً return کنید:


```csharp
// استفاده مستقیم
app.MapGet("/employees/export", () =>
    new CsvResult<Employee>(repository.GetAll(), "employees.csv"));

// یا با متد Extension
public static class ResultExtensions
{
    public static IResult Csv<T>(this IEnumerable<T> data, string fileName)
        => new CsvResult<T>(data, fileName);
}

app.MapGet("/employees/export", 
    () => repository.GetAll().Csv("employees.csv"));
```


---

## خلاصه

- با پیاده‌سازی `IResult` هر نوع خروجی دلخواهی می‌توانید ایجاد کنید
- متد `ExecuteAsync` وظیفه نوشتن Response (status, headers, body) را دارد
- می‌توانید Extension Method بنویسید تا استفاده از Result سفارشی آسان شود

---

## قیاس

پیاده‌سازی `IResult` سفارشی مانند طراحی بسته‌بندی اختصاصی خودتان است — لازم نیست از جعبه‌های آماده استفاده کنید، می‌توانید بسته خود را طراحی کنید.

## اشتباهات رایج

- عدم تنظیم `Content-Type` در `ExecuteAsync` — مرورگر و کلاینت نمی‌دانند پاسخ چه نوعی است
- نوشتن مستقیم در `HttpContext.Response.Body` بدون استفاده از StreamWriter — ممکن است Encoding درست نباشد
- فراموش کردن status code مناسب — همیشه قبل از نوشتن body، status code را تنظیم کنید

[[تمرینات/تمرینات-بخش-ششم|رفتن به تمرینات این بخش]]

> [!note]
> [[تمرینات/06_تمرین-۵-crud-کارمندان-با-نتایج-استاندارد|تمرین ۵ — CRUD Employees با نتایج استاندارد]]
