---
tags:
  - connection_pool
  - dispose
  - httpclient
  - httpclientfactory
  - performance
  - pooling
  - socket_exhaustion
cssclasses:
  - rtl
dir: rtl
---

<div id="rtl">


> [!abstract]+ چرا این مهم است؟
> عدم مدیریت صحیح HttpClient مثل قطع نکردن تماس تلفنی است — خطوط تلفن (Socket‌ها) اشغال می‌شوند تا جایی که دیگر کسی نمی‌تواند تماس بگیرد.


---


اگر مستقیماً با `using var client = new HttpClient()` کار کنید، به ازای هر درخواست یک **Socket جدید** باز می‌شود. `Dispose` هم Socket را فوراً نمی‌بندد — در وضعیت `TIME_WAIT` می‌ماند:


```csharp
// ❌ روش نادرست — باعث Socket Exhaustion می‌شود
public class BadRepository
{
    public async Task GetDataAsync()
    {
        using var client = new HttpClient(); // سوکت جدید
        return await client.GetStringAsync("...");
    } // سوکت در TIME_WAIT می‌ماند
}
```


نتیجه: بعد از تعداد زیادی درخواست، **تمام سوکت‌های سیستم تمام می‌شود** و برنامه از کار می‌افتد.


**`IHttpClientFactory`** از **Pooling** استفاده می‌کند. به جای ساختن `HttpClient` جدید، `HttpMessageHandler`ها را بازاستفاده می‌کند:


```csharp
// ✅ روش درست — استفاده از Factory
public class GoodRepository
{
    private readonly IHttpClientFactory _factory;

    public GoodRepository(IHttpClientFactory factory)
    {
        _factory = factory;
    }

    public async Task GetDataAsync()
    {
        var client = _factory.CreateClient(); // handler از Pool
        return await client.GetStringAsync("...");
    }
}
```


```
بدون Factory:        new HttpClient() → New Socket → Dispose → TIME_WAIT
با Factory:    Pool → Reuse Handler → Socket موجود → بازگشت به Pool
```


| روش | مزایا | معایب |
|-----|-------|-------|
| `new HttpClient()` | ساده | Socket Exhaustion |
| `IHttpClientFactory` | Pooling، مدیریت خودکار | نیاز به DI |
| `new HttpClient(handler, disposeHandler: false)` | کنترل کامل | پیچیدگی |

[[20-05-polly|درس بعد: Polly]]


> [!tip]+ تشبیه
> عدم استفاده از `IHttpClientFactory` مثل قطع نکردن تماس تلفنی است — هر تماس یک خط جدید اشغال می‌کند تا جایی که همه خطوط اشغال می‌شوند (Socket Exhaustion).

> [!warning]+ اشتباهات رایج
> - **عدم استفاده از HttpClientFactory باعث Socket exhaustion می‌شود** — این مهم‌ترین نکته بخش است
> - `using var client = new HttpClient()` روش نادرست است — سوکت‌ها در TIME_WAIT می‌مانند
> - `IHttpClientFactory` از Pooling استفاده می‌کند و Handlerها را بازاستفاده می‌کند

[[تمرینات/تمرینات-بخش-۲۰|رفتن به تمرینات این بخش]]

