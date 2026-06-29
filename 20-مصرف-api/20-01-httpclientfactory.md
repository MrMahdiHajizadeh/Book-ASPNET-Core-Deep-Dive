---
tags:
  - createclient
  - decoupling
  - di
  - http
  - httpclient
  - httpclientfactory
  - repository
  - service_registration
cssclasses:
  - rtl
dir: rtl
---

<div id="rtl">


> [!abstract]+ چرا این مهم است؟
> `IHttpClientFactory` مثل اپراتور مرکز تلفن است — به جای اینکه خودتان برای هر تماس یک خط جدید باز کنید (و هرگز نبندید)، اپراتور همه تماس‌ها را مدیریت می‌کند.


---

`IHttpClientFactory` راه رسمی و بهینه برای ایجاد `HttpClient` در ASP.NET Core است. آن را از طریق DI تزریق کرده و با `CreateClient()` یک `HttpClient` می‌سازید.


در `Program.cs` سرویس را ثبت کنید:


```csharp
var builder = WebApplication.CreateBuilder(args);

builder.Services.AddHttpClient();

builder.Services.AddScoped<IDepartmentRepository, DepartmentRepository>();
```


```csharp
public class DepartmentRepository : IDepartmentRepository
{
    private readonly IHttpClientFactory _httpClientFactory;

    public DepartmentRepository(IHttpClientFactory httpClientFactory)
    {
        _httpClientFactory = httpClientFactory;
    }

    public async Task<List<Department>> GetAllAsync()
    {
        var client = _httpClientFactory.CreateClient();
        var response = await client.GetAsync("https://api.example.com/departments");
        response.EnsureSuccessStatusCode();
        
        return await response.Content.ReadFromJsonAsync<List<Department>>();
    }
}
```


**قبل:** Repository مستقیماً به دیتابیس یا منبع داده وصل می‌شد.
**بعد:** Repository از طریق HTTP به یک API خارجی متصل می‌شود.

این کار باعث جداسازی (Decoupling) کامل لایه‌ها می‌شود.


- **مدیریت خودکار** چرخه حیات اتصالات
- **کاهش مصرف منابع** با استفاده مجدد از `HttpMessageHandler`
- **قابلیت پیکربندی** با Named و Typed Clients

[[20-02-named-client|درس بعد: Named Client]]


> [!tip]+ تشبیه
> `IHttpClientFactory` مثل اپراتور ماهر مرکز تلفن است — تماس‌ها را جابجا می‌کند، خطوط را مدیریت می‌کند و از اشغال شدن خطوط جلوگیری می‌نماید.

> [!warning]+ اشتباهات رایج
> - **عدم استفاده از HttpClientFactory باعث Socket exhaustion می‌شود** — هر `new HttpClient()` یک سوکت جدید باز می‌کند
> - `AddHttpClient()` را حتماً قبل از استفاده در Program.cs ثبت کنید
> - برای زمان‌های طولانی، `HttpClient` را یکبار بسازید و مجدداً استفاده کنید (Factory این کار را می‌کند)

[[تمرینات/تمرینات-بخش-۲۰|رفتن به تمرینات این بخش]]

