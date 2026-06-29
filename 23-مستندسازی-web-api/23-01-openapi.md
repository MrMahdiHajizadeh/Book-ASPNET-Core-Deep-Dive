---
tags:
  - addswaggergen
  - endpointsapiexplorer
  - openapi
  - swagger
  - swaggergen
  - useswagger
  - useswaggerui
  - webapi
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ چرا این مهم است؟
> OpenAPI استاندارد جهانی توصیف APIهاست — ابزارهای مختلف می‌توانند مستندات شما را بخوانند و نمایش دهند.


---

برای مستندسازی Web API با Controller از پکیج **Swashbuckle.AspNetCore** استفاده می‌کنیم که ابزار کامل Swagger را فراهم می‌کند.


```bash
dotnet add package Swashbuckle.AspNetCore
```


```csharp
var builder = WebApplication.CreateBuilder(args);

builder.Services.AddControllers();
builder.Services.AddEndpointsApiExplorer(); // استخراج metadata از Controllerها
builder.Services.AddSwaggerGen();           // ثبت Swagger Generator

var app = builder.Build();

if (app.Environment.IsDevelopment())
{
    app.UseSwagger();     // فعال‌سازی middleware تولید JSON
    app.UseSwaggerUI();   // فعال‌سازی UI
}

app.MapControllers();
app.Run();
```


| متد | کاربرد |
|-----|--------|
| `AddSwaggerGen()` | ثبت سرویس‌های Swagger در DI |
| `UseSwagger()` | تولید و سرو فایل `swagger.json` در `/swagger/{docName}/swagger.json` |
| `UseSwaggerUI()` | نمایش رابط کاربری Swagger در `/swagger` |


در Controllerها، `AddEndpointsApiExplorer()` برای استخراج Metadata از Controllerها ضروری است. در Minimal API از `AddOpenApi()` استفاده می‌کردیم.

[[23-02-swaggerui|درس بعد: Swagger UI]]

---

> [!tip]+ تشبیه
> OpenAPI برای Web API مثل یک منوی رستوران است — فرقی نمی‌کند آشپزخانه (پلتفرم) چیه، منو (مستندات) یکسان است.

> [!warning]+ نکات مهم
> - فراموش کردن `AddEndpointsApiExplorer()` در Controllerها از خطاهای رایج است
> - فعال کردن Swagger در Production امنیت API را به خطر می‌اندازد
> - عدم تنظیم `SwaggerDoc` باعث می‌شود مستندات بدون توضیح باشند


