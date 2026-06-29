---
tags:
  - minimal_api
  - problem_details
  - rfc7807
  - خطا_استاندارد
cssclasses:
  - rtl
dir: rtl
---

# Problem Details — RFC 7807

> [!abstract]+ چرا این مهم است؟
> Problem Details یک استاندارد جهانی IETF برای بازگشت خطا از API است که مصرف‌کنندگان API آن را می‌شناسند.


---

## RFC 7807 چیست؟

RFC 7807 یک استاندارد IETF است که ساختار JSON مشخصی برای بازگشت خطا از APIها تعریف می‌کند. ASP.NET Core از این استاندارد پشتیبانی داخلی دارد.

## ساختار Problem Details

یک Problem Details به صورت پیش‌فرض شامل این فیلدهاست:

| فیلد | نوع | توضیح |
|------|-----|-------|
| `type` | URI | لینک به مستندات خطا |
| `title` | string | عنوان کوتاه خطا |
| `status` | int | HTTP status code |
| `detail` | string | توضیح کامل خطا |
| `instance` | URI | مسیری که خطا در آن رخ داده |
| `errors` | Dictionary | خطاهای اعتبارسنجی (برای `ValidationProblemDetails`) |

## مثال خروجی Problem Details


```json
{
  "type": "https://tools.ietf.org/html/rfc7231#section-6.5.1",
  "title": "Bad Request",
  "status": 400,
  "detail": "Employee Id must be a positive number",
  "instance": "/api/employee/-1"
}
```


## ایجاد Problem Details در کد

می‌توانید یک `ProblemDetails` را دستی بسازید یا از متدهای کمکی استفاده کنید:


```csharp
// دستی
var problem = new ProblemDetails
{
    Type = "https://httpstatuses.com/400",
    Title = "Bad Request",
    Status = StatusCodes.Status400BadRequest,
    Detail = "Id must be positive",
    Instance = $"/api/employee/{id}"
};
return Results.Problem(problem);

// با متد کمکی
return Results.Problem(
    detail: "Id must be positive",
    instance: $"/api/employee/{id}",
    statusCode: 400,
    title: "Bad Request"
);
```


---

## خلاصه

- Problem Details یک استاندارد جهانی برای بازگشت خطاست
- ASP.NET Core به صورت داخلی از `ProblemDetails` پشتیبانی می‌کند
- از `Results.Problem()` برای ایجاد آسان استفاده کنید

---

## قیاس

Problem Details مانند نسخه پزشکی است — یک فرمت استاندارد که همه پزشکان (APIها) از آن استفاده می‌کنند و بیمار (کلاینت) آن را می‌شناسد.

## اشتباهات رایج

- پر نکردن فیلد `type` در Problem Details — این فیلد به مستندات خطا لینک می‌دهد
- عدم استفاده از `ValidationProblemDetails` برای خطاهای اعتبارسنجی — فیلد `errors` مخصوص این کار است
- بازگشت Problem Details برای پاسخ‌های موفق — این ساختار فقط برای خطاهاست

[[تمرینات/تمرینات-بخش-ششم|رفتن به تمرینات این بخش]]

> [!note]
> [[06-04-استانداردسازی-نتایج-api|درس بعد: استانداردسازی نتایج API]]
