---
tags:
  - addhttpclient
  - baseaddress
  - configuration
  - httpclientfactory
  - named_client
  - متمرکز
cssclasses:
  - rtl
dir: rtl
---

<div id="rtl">


> [!abstract]+ چرا این مهم است؟
> Named Client مثل شماره‌های ذخیره شده در گوشی است — به جای وارد کردن کامل شماره، فقط نام مخاطب را صدا می‌زنید.


---

Named Client به شما امکان می‌دهد یک `HttpClient` را با **پیکربندی متمرکز** تعریف کرده و در جای جای برنامه با همان نام استفاده کنید.


```csharp
builder.Services.AddHttpClient("DepartmentApi", client =>
{
    client.BaseAddress = new Uri("https://api.example.com/");
    client.DefaultRequestHeaders.Add("Accept", "application/json");
    client.Timeout = TimeSpan.FromSeconds(30);
});
```


```csharp
public class DepartmentRepository : IDepartmentRepository
{
    private readonly HttpClient _client;

    public DepartmentRepository(IHttpClientFactory httpClientFactory)
    {
        _client = httpClientFactory.CreateClient("DepartmentApi");
    }

    public async Task<List<Department>> GetAllAsync()
    {
        var response = await _client.GetAsync("departments");
        response.EnsureSuccessStatusCode();
        return await response.Content.ReadFromJsonAsync<List<Department>>();
    }
}
```


| ویژگی | Basic Client | Named Client |
|-------|-------------|-------------|
| BaseAddress | باید هر بار تنظیم شود | یک بار در ثبت |
| هدرها | باید هر بار تنظیم شود | یک بار در ثبت |
| Timeout | پیش‌فرض | قابل تنظیم متمرکز |
| مدیریت تغییرات | پراکنده در کل کد | متمرکز در Program.cs |

[[20-03-صدا-زدن-api|درس بعد: صدا زدن API]]


> [!tip]+ تشبیه
> Named Client مثل شماره‌های ذخیره شده در دفترچه تلفن است — یک بار ذخیره می‌کنید، هر جا نیاز داشتید با اسم صدا می‌زنید.

> [!warning]+ اشتباهات رایج
> - نام Client باید در `CreateClient` دقیقاً با نام ثبت شده مطابقت داشته باشد (case-sensitive)
> - `BaseAddress` را حتماً با `/` در انتها تنظیم کنید تا مسیرهای نسبی درست کار کنند
> - برای APIهای مختلف، Named Clientهای جداگانه تعریف کنید

[[تمرینات/تمرینات-بخش-۲۰|رفتن به تمرینات این بخش]]

