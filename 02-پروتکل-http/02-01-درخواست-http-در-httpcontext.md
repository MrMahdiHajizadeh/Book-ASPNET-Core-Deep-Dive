---
tags:
  - httpcontext
  - request
  - مسیریابی_دستی
cssclasses:
  - rtl
dir: rtl
---

# درخواست HTTP در HttpContext

> [!abstract]+ چرا این مهم است؟
> HttpContext قلب هر درخواست در ASP.NET Core است و بدون شناخت آن نمی‌توانید درخواست‌ها را پردازش کنید.

وقتی یک درخواست به سرور می‌رسد، ASP.NET Core یک شیء `HttpContext` می‌سازد. تمام اطلاعات درخواست در `HttpContext.Request` قرار دارد.

## اجزای Request

- `Request.Method` — متد HTTP (GET, POST, ...)
- `Request.Path` — مسیر URL
- `Request.QueryString` — Query String
- `Request.Headers` — هدرها
- `Request.Body` — بدنه درخواست

## مسیریابی دستی (بدون Middleware Routing)

می‌توانیم بدون استفاده از موتور مسیریابی، خودمان دستی مسیریابی کنیم:


```csharp
app.Run(async context =>
{
    if (context.Request.Method == "GET" && context.Request.Path == "/hello")
    {
        await context.Response.WriteAsync("Hello World!");
    }
    else
    {
        context.Response.StatusCode = 404;
    }
});
```


این روش ساده به ما نشان می‌دهد که Routing در نهایت همین کار را انجام می‌دهد: تطبیق Method و Path.

## ارتباط با [[02-09-پاسخ-http|Response]]

هربار که `Request` را می‌خوانید، باید در نهایت یک `Response` بفرستید. این دو inseparable هستند.

[[02-00-فهرست-بخش|بازگشت به فهرست بخش]]


---

## قیاس

درخواست HTTP و پاسخ آن مانند فرستادن یک نامه سفارشی است — آدرس (URL)، تمبر (Headers)، پاکت (پروتکل) و جواب نامه (Response).

## اشتباهات رایج

- فراموش کردن تنظیم Status Code در مسیریابی دستی — پیش‌فرض 200 است حتی اگر خطا برگردانید
- خواندن `Request.Body` بدون بررسی `Content-Type` — بدنه ممکن است JSON نباشد
- بستن Stream بدنه به صورت دستی — ASP.NET Core این کار را خودکار انجام می‌دهد

[[تمرینات/تمرینات-بخش-دوم|رفتن به تمرینات این بخش]]
