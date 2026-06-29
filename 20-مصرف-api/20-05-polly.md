---
tags:
  - circuit_breaker
  - nuget
  - polly
  - resilience
  - retry
  - transient
  - transient_errors
cssclasses:
  - rtl
dir: rtl
---

<div id="rtl">


> [!abstract]+ چرا این مهم است؟
> Polly مثل دکمه "ردیال خودکار" است — اگر طرف مقابل تلفن را برنداشت، سیستم خودکار چند بار دیگر شماره‌گیری می‌کند.


---

**Polly** یک کتابخانه .NET برای مدیریت **خطاهای گذرا (Transient Errors)** است. زمانی که API خارجی موقتاً در دسترس نیست، Polly می‌تواند درخواست را **تکرار (Retry)** کند یا **مدار را قطع (Circuit Breaker)** نماید.


```bash
dotnet add package Microsoft.Extensions.Http.Polly
```


خطاهای گذرا (مانند 500 یا Timeout) را چند بار تکرار کنید:


```csharp
using Polly;
using Polly.Extensions.Http;

builder.Services.AddHttpClient("DepartmentApi", client =>
{
    client.BaseAddress = new Uri("https://api.example.com/");
})
.AddPolicyHandler(GetRetryPolicy());

// سیاست تکرار: ۳ بار با تأخیر تصاعدی
static IAsyncPolicy<HttpResponseMessage> GetRetryPolicy()
{
    return HttpPolicyExtensions
        .HandleTransientHttpError()
        .WaitAndRetryAsync(
            retryCount: 3,
            sleepDurationProvider: retryAttempt 
                => TimeSpan.FromSeconds(Math.Pow(2, retryAttempt)),
            onRetry: (outcome, timespan, retryAttempt, context) =>
            {
                Console.WriteLine($"Retry {retryAttempt} after {timespan}");
            });
}
```


اگر خطاها مکرر باشند، مدتی درخواست ندهید تا سرور بازیابی شود:


```csharp
builder.Services.AddHttpClient("DepartmentApi", client =>
{
    client.BaseAddress = new Uri("https://api.example.com/");
})
.AddPolicyHandler(GetCircuitBreakerPolicy());

static IAsyncPolicy<HttpResponseMessage> GetCircuitBreakerPolicy()
{
    return HttpPolicyExtensions
        .HandleTransientHttpError()
        .CircuitBreakerAsync(
            handledEventsAllowedBeforeBreaking: 5, // ۵ خطا
            durationOfBreak: TimeSpan.FromSeconds(30)); // ۳۰ ثانیه قطع
}
```


می‌توانید هر دو Policy را ترکیب کنید:


```csharp
builder.Services.AddHttpClient("DepartmentApi", client =>
{
    client.BaseAddress = new Uri("https://api.example.com/");
})
.AddPolicyHandler(GetRetryPolicy())
.AddPolicyHandler(GetCircuitBreakerPolicy());
```


- `HttpRequestException` — خطای شبکه
- `TaskCanceledException` — Timeout
- Status Code 5xx — خطای سرور
- Status Code 408 — Request Timeout

[[20-تمرینات/20-تمرین-۱۲|رفتن به تمرین ۱۲]]


> [!tip]+ تشبیه
> Polly مثل دستیار هوشمندی است که اگر کسی تلفن را برنداشت، چند بار دیگر شماره‌گیری می‌کند (Retry)، اما اگر خیلی اصرار کرد و باز هم جواب نداد، مدتی صبر می‌کند (Circuit Breaker).

> [!warning]+ اشتباهات رایج
> - Retry بیش از حد می‌تواند سرور را شلوغ‌تر کند — از تأخیر تصاعدی (Exponential Backoff) استفاده کنید
> - Circuit Breaker را با تعداد خطای مناسب تنظیم کنید (نه خیلی کم، نه خیلی زیاد)
> - فراموش نکنید پکیج `Microsoft.Extensions.Http.Polly` را نصب کنید

[[تمرینات/تمرینات-بخش-۲۰|رفتن به تمرینات این بخش]]

