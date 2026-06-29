---
tags:
  - مسیریابی
  - 404
  - not_found
  - error
cssclasses:
  - rtl
dir: rtl
---

# 404 Not Found

> [!abstract]+ چرا این مهم است؟
> مدیریت صحیح 404 تجربه کاربری API را بهبود می‌دهد و از سردرگمی کلاینت جلوگیری می‌کند.

وقتی درخواست با هیچ Endpointی تطبیق نکند، ASP.NET Core به طور پیش‌فرض `404 Not Found` برمی‌گرداند.

## چه زمانی 404 رخ می‌دهد؟

- مسیر درخواستی (URL) با هیچ `MapGet/MapPost/...` تطبیق نداشته باشد
- متد HTTP با متد Endpoint هماهنگ نباشد (مثلاً POST روی GET)
- پارامترهای مسیر با محدودیت‌ها تطبیق نکنند (مثلاً string به جای int)

## سفارشی‌سازی پیام 404


```csharp
app.Use(async (context, next) =>
{
    await next(context);
    if (context.Response.StatusCode == 404)
    {
        context.Response.ContentType = "application/json";
        await context.Response.WriteAsync(
            "{\"error\": \"Not Found\"}");
    }
});
```


## استفاده از StatusCodePage


```csharp
app.UseStatusCodePages(async context =>
{
    context.HttpContext.Response.ContentType = "application/json";
    await context.HttpContext.Response.WriteAsync(
        $"{{\"statusCode\": {context.HttpContext.Response.StatusCode}}}");
});
```


## تفاوت با 400

- **404 Not Found:** مسیر یا منبع وجود ندارد
- **400 Bad Request:** درخواست نامعتبر است (مثلاً پارامتر اشتباه)

ببینید: [[02-08-کدهای-وضعیت|کدهای وضعیت]]

[[04-00-فهرست-بخش|بازگشت به فهرست بخش]]


---

## قیاس

404 مانند تابلو «بسته است» روی یک فروشگاه است — خود فروشگاه (سرور) وجود دارد ولی در این آدرس چیزی برای فروش نیست.

## اشتباهات رایج

- برگرداندن 404 برای همه خطاها — بین 404 (پیدا نشد) و 400 (درخواست نامعتبر) تفاوت قائل شوید
- عدم سفارشی‌سازی پیام 404 — پیام پیش‌فرض اطلاعات کافی به کلاینت نمی‌دهد
- فراموش کردن بررسی `StatusCode` در middleware سفارشی 404 — حتماً بررسی کنید که middleware پایین‌دستی 404 تنظیم کرده باشد

[[تمرینات/تمرینات-بخش-چهارم|رفتن به تمرینات این بخش]]
