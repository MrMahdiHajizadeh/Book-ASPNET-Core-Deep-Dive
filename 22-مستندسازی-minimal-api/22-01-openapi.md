---
tags:
  - addopenapi
  - json_spec
  - mapopenapi
  - microsoft_aspnetcore_openapi
  - minimal_api
  - nuget
  - openapi
  - setup
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ چرا این مهم است؟
> OpenAPI مثل منوی دقیق رستوران است — نه فقط اسم غذاها، بلکه مواد اولیه، طرز تهیه و ارزش غذایی را هم نشان می‌دهد.


---

برای تولید مستندات OpenAPI در Minimal API، از پکیج `Microsoft.AspNetCore.OpenApi` استفاده می‌کنیم.


```bash
dotnet add package Microsoft.AspNetCore.OpenApi
```


```csharp
var builder = WebApplication.CreateBuilder(args);

builder.Services.AddOpenApi(); // ثبت سرویس OpenAPI

var app = builder.Build();

app.MapOpenApi(); // ایجاد endpoint برای فایل JSON OpenAPI

app.MapGet("/employees", () => new[] { "Ali", "Reza" });

app.Run();
```


بعد از اجرا، به آدرس زیر بروید:

```
GET /openapi/v1.json
```

یک فایل JSON مطابق با **OpenAPI Specification** دریافت می‌کنید که شامل:
- مسیرهای (Paths) API
- پارامترها
- نوع Response
- Status Codeها


برای Minimal API، OpenAPI spec به صورت خودکار از **امضای (Signature)** endpointها استخراج می‌شود. مثلاً:


```csharp
app.MapPost("/employees", (Employee emp) => { ... });
// → OpenAPI می‌داند که Employee در Body است و فرمت JSON دارد
```


[[22-02-نحوه-کار|درس بعد: نحوه کار OpenAPI]]


> [!tip]+ تشبیه
> OpenAPI مثل منوی دقیق رستوران است — هر غذا با مواد اولیه، وزن و روش پخت توضیح داده شده است. مشتری دقیقاً می‌داند چه چیزی دریافت می‌کند.

> [!warning]+ اشتباهات رایج
> - پکیج `Microsoft.AspNetCore.OpenApi` را فراموش نکنید — بدون آن OpenAPI کار نمی‌کند
> - `app.MapOpenApi()` را حتماً بعد از تعریف endpointها اضافه کنید
> - **بدون افزودن XML comments، مستندات ناقص خواهند بود** — اطلاعات اضافی را با `WithDescription` اضافه کنید

[[تمرینات/تمرینات-بخش-۲۲|رفتن به تمرینات این بخش]]

