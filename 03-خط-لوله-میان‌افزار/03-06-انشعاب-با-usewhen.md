---
tags:
  - میان‌افزار
  - usewhen
  - branch
  - conditional
cssclasses:
  - rtl
dir: rtl
---

# انشعاب با `app.UseWhen()`

> [!abstract]+ چرا این مهم است؟
> `UseWhen()` تنها روشی است که middleware را فقط در مسیر رفت (ورودی) به صورت شرطی اجرا می‌کند و به خط اصلی برمی‌گردد.

`UseWhen()` مثل `MapWhen` است اما **به خط لوله اصلی برمی‌گردد**. یعنی middleware فقط در مسیر رفت (ورودی) به صورت شرطی اجرا می‌شود و بعد از آن به خط لوله اصلی برمی‌گردد.

## امضا


```csharp
app.UseWhen(Func<HttpContext, bool> predicate, Action<IApplicationBuilder> branch);
```


## مثال — لاگ اختصاصی برای API


```csharp
app.UseWhen(context => context.Request.Path.StartsWithSegments("/api"),
    apiApp =>
    {
        apiApp.Use(async (context, next) =>
        {
            Console.WriteLine("API Request: " + context.Request.Path);
            await next();
            Console.WriteLine("API Response: " + context.Response.StatusCode);
        });
    });

app.Run(async context =>
{
    // اینجا برای همه مسیرها (از جمله /api) اجرا می‌شود
    await context.Response.WriteAsync("Hello");
});
```


## تفاوت کلیدی

| ویژگی | `MapWhen` | `UseWhen` |
|-------|-----------|-----------|
| بازگشت به اصلی | **نمی‌رود** (شاخه مجزا) | **می‌رود** (فقط ورودی شرطی) |
| پایان | خط لوله خودش را دارد | بعد از شرط به خط اصلی می‌پیوندد |
| خروجی middleware | فقط شاخه | شاخه + خط اصلی |

## کاربرد

`UseWhen` برای middlewareهایی مثل **لاگینگ، کشینگ، یا تبدیل** که باید روی یک زیرمجموعه از درخواست‌ها اجرا شوند اما بعد از آن هم middlewareهای دیگر اجرا شوند.

[[03-00-فهرست-بخش|بازگشت به فهرست بخش]]


---

## قیاس

`app.UseWhen()` مانند یک انحراف (دتور) در جاده است — مسیر فرعی را می‌روید و دوباره به جاده اصلی برمی‌گردید.

## اشتباهات رایج

- اشتباه گرفتن `UseWhen` با `MapWhen` — `UseWhen` به خط اصلی برمی‌گردد، `MapWhen` نه
- عدم درک اینکه `UseWhen` فقط روی ورودی تأثیر می‌گذارد — middlewareهای بعد از شاخه روی خروجی هم اثر دارند
- استفاده از `UseWhen` برای عملیات پایانی — اگر middleware پایانی نیاز دارید از `MapWhen` استفاده کنید

[[تمرینات/تمرینات-بخش-سوم|رفتن به تمرینات این بخش]]
