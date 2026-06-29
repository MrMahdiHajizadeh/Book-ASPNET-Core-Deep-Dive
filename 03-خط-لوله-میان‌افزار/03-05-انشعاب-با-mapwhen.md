---
tags:
  - میان‌افزار
  - mapwhen
  - branch
  - شرطی
cssclasses:
  - rtl
dir: rtl
---

# انشعاب با `app.MapWhen()`

> [!abstract]+ چرا این مهم است؟
> `MapWhen()` به شما امکان انشعاب بر اساس هر شرط دلخواهی (نه فقط مسیر) را می‌دهد — مثل تشخیص مرورگر موبایل.

`MapWhen()` مثل `Map` است اما به جای تطبیق Path ساده، یک **شرط دلخواه** (Func) می‌گیرد.

## امضا


```csharp
app.MapWhen(Func<HttpContext, bool> predicate, Action<IApplicationBuilder> branch);
```


## مثال — بررسی User Agent


```csharp
app.MapWhen(context =>
    context.Request.Headers["User-Agent"]
        .ToString()
        .Contains("Mobile"),
    mobileApp =>
    {
        mobileApp.Run(async context =>
        {
            await context.Response.WriteAsync("Mobile version");
        });
    });
```


## Map در مقابل MapWhen

| ویژگی | `Map` | `MapWhen` |
|-------|-------|-----------|
| شرط | شروع Path با مقدار ثابت | هر شرطی (Func) |
| کاربرد | تفکیک بر اساس مسیر | تفکیک بر اساس هر چیزی |
| مثال | `/api` → API Pipeline | Mobile/Desktop | Desktop → Desktop Pipeline |

## MapWhen + Run

توجه کنید که شاخه `MapWhen` هم مثل `Map` یک خط لوله مستقل است و معمولاً با `Run` تمام می‌شود.

ببینید: [[03-06-انشعاب-با-usewhen|UseWhen]] برای نسخه غیرپایانی.

[[03-00-فهرست-بخش|بازگشت به فهرست بخش]]


---

## قیاس

`app.MapWhen()` مانند یک دو راهی شرطی است — اگر باران می‌بارد، مسیر سرپوشیده را انتخاب کنید، در غیر این صورت از مسیر اصلی بروید.

## اشتباهات رایج

- استفاده از `MapWhen` برای شرط‌هایی که همیشه true هستند — در این صورت از `Map` استفاده کنید
- فراموش کردن شرط خروج — اگر هیچ شرطی true نباشد، درخواست به middleware بعدی می‌رود
- تصور اینکه `MapWhen` بعد از اجرا به خط اصلی برمی‌گردد — خیر، شاخه مجزا است

[[تمرینات/تمرینات-بخش-سوم|رفتن به تمرینات این بخش]]
