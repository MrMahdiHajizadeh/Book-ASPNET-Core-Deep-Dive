---
tags:
  - minimal_api
  - swagger
  - swagger_ui
  - swashbuckle
  - testing
  - try_it_out
  - visualization
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ چرا این مهم است؟
> Swagger UI مثل منوی تعاملی با عکس است — هر API را می‌توانید مستقیماً در مرورگر تست کنید، بدون ابزار اضافی.


---

**Swagger UI** یک رابط کاربری تحت وب است که مستندات OpenAPI را به صورت بصری نمایش می‌دهد و به شما امکان تست مستقیم endpointها را می‌دهد.


برای Minimal API، از `Swashbuckle.AspNetCore` استفاده می‌کنیم (پکیج جداگانه):


```bash
dotnet add package Swashbuckle.AspNetCore
```


```csharp
var builder = WebApplication.CreateBuilder(args);

builder.Services.AddOpenApi();
builder.Services.AddSwaggerGen(); // ثبت Swagger

var app = builder.Build();

app.MapOpenApi();
app.UseSwagger();     // تولید فایل JSON
app.UseSwaggerUI();   // نمایش UI

app.MapGet("/employees", () => new[] { "Ali", "Reza" });

app.Run();
```


| آدرس | توضیح |
|------|-------|
| `/swagger/v1/swagger.json` | فایل OpenAPI JSON |
| `/swagger` | رابط کاربری Swagger UI |


- **لیست تمام endpointها** با Method و Path
- **دکمه Try it out** — تست مستقیم از مرورگر
- **نمایش Schemas** — ساختار اشیاء ورودی/خروجی
- **نمایش Status Codeها** — پاسخ‌های ممکن
- **نمایش پارامترها** — Query, Path, Header, Body

[[22-05-جزئیات|درس بعد: جزئیات]]


> [!tip]+ تشبیه
> Swagger UI مثل منوی تعاملی با عکس است — می‌توانید هر غذا را ببینید، مواد اولیه آن را مطالعه کنید و حتی یک نمونه سفارش دهید (Try it out!).

> [!warning]+ اشتباهات رایج
> - برای Swagger UI در Minimal API، پکیج `Swashbuckle.AspNetCore` را نصب کنید
> - آدرس Swagger UI معمولاً `/swagger` است (نه `/swagger/index.html`)
> - فراموش نکنید `UseSwagger()` و `UseSwaggerUI()` را به ترتیب درست اضافه کنید

[[تمرینات/تمرینات-بخش-۲۲|رفتن به تمرینات این بخش]]

