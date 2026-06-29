---
tags:
  - adddbcontext
  - connectionstring
  - di
  - efcore
  - sqlserver
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ چرا این مهم است؟
> Connection String نادرست یا ثبت نادرست DbContext اولین دلیل خطاهای اتصال در برنامه‌های ASP.NET Core است.

برای اتصال EF Core به SQL Server، Connection String در `appsettings.json` ذخیره و DbContext در `Program.cs` ثبت می‌شود.


```json
{
  "ConnectionStrings": {
    "DefaultConnection": "Server=.;Database=EmployeeDb;Trusted_Connection=True;TrustServerCertificate=True;"
  }
}
```


```csharp
builder.Services.AddDbContext<AppDbContext>(options =>
    options.UseSqlServer(
        builder.Configuration.GetConnectionString("DefaultConnection")));
```


- `AddDbContext` سرویس DbContext را در DI Container ثبت می‌کند
- `UseSqlServer` مشخص می‌کند از Provider SQL Server استفاده شود
- `GetConnectionString` مقدار کلید `ConnectionStrings:DefaultConnection` را از `appsettings.json` می‌خواند
- `DbContextOptions` شامل Connection string و تنظیمات Provider به DbContext تزریق می‌شود


- **Scoped Lifetime:** DbContext به صورت Scoped ثبت می‌شود (یک نمونه در هر درخواست)
- **Connection Pooling:** اتصال به دیتابیس توسط ADO.NET pool می‌شود
- **TrustServerCertificate:** در محیط توسعه برای دور زدن SSL certificate استفاده می‌شود
- **Security:** هرگز Connection String را در کد ننویسید. از `appsettings.json` و User Secrets استفاده کنید

[[24-00-فهرست-بخش|بازگشت به فهرست بخش]]

---

> [!tip]+ تشبیه
> Connection String مثل آدرس انبار داده شماست — اگر آدرس اشتباه باشد، هیچ کالایی به دستتان نمی‌رسد.

> [!warning]+ نکات مهم
> - هرگز Connection String را در کد ننویسید — از `appsettings.json` و User Secrets استفاده کنید
> - `TrustServerCertificate=True` فقط برای محیط توسعه مناسب است
> - در Production از Managed Identity یا Azure Key Vault برای امنیت بیشتر استفاده کنید

[[تمرینات/تمرینات-بخش-بیست-و-چهارم|رفتن به تمرینات این بخش]]


