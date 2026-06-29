---
tags:
  - http
  - query_string
  - url
  - پارامتر
cssclasses:
  - rtl
dir: rtl
---

# Query String — پارامترهای URL

> [!abstract]+ چرا این مهم است؟
> Query String روش اصلی ارسال پارامترهای فیلتر، صفحه‌بندی و جستجو در APIها است.

بعد از `?` در URL پارامترهایی به صورت `key=value` می‌آیند که با `&` جدا می‌شوند.

```
/employees?department=IT&page=1&size=10
```

## دسترسی به Query String


```csharp
app.MapGet("/employees", (HttpContext context) =>
{
    var dept = context.Request.Query["department"];
    var page = context.Request.Query["page"];
    return $"Department: {dept}, Page: {page}";
});
```


## خصوصیات

- فقط در [[02-02-متد-get|GET]] استفاده می‌شود (اما تکنیکال می‌توان در POST هم داشت)
- حساسیت به حروف ندارد (کیس-این‌سنسیتیو)
- همیشه رشته است — خودتان باید به نوع مناسب تبدیل کنید (Parse)
- حداکثر طول محدود است (حدود ۲۰۰۰ کاراکتر در مرورگرها)

## موارد استفاده

- فیلتر کردن (filtering)
- صفحه‌بندی (pagination) — `page` و `size`
- جستجو (search)
- مرتب‌سازی (sorting) — `sortBy` و `sortOrder`

## در مقابل Route Parameter

- [[04-04-پارامترهای-اجباری|Route Parameter]] برای شناسایی منبع (`/employees/5`)
- **Query String** برای فیلتر کردن (`/employees?department=IT`)

[[02-00-فهرست-بخش|بازگشت به فهرست بخش]]


---

## قیاس

Query String مانند برگه چسبان (Sticky Note) روی یک بسته است — اطلاعات اضافی را به صورت موقت به URL می‌چسبانید.

## اشتباهات رایج

- عدم اعتبارسنجی مقادیر Query String — کاربر می‌تواند هر مقداری در Query String ارسال کند
- قرار دادن داده‌های حساس در Query String — Query String در تاریخچه مرورگر و لاگ سرور ذخیره می‌شود
- استفاده از Query String برای شناسایی منبع — برای شناسایی باید از Route Parameter استفاده کنید

[[تمرینات/تمرینات-بخش-دوم|رفتن به تمرینات این بخش]]
