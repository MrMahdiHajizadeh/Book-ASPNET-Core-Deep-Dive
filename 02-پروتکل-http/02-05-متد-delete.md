---
tags:
  - http
  - delete
  - حذف
  - idempotent
cssclasses:
  - rtl
dir: rtl
---

# متد DELETE — حذف منبع

> [!abstract]+ چرا این مهم است؟
> DELETE خطرناک‌ترین متد HTTP است و استفاده نادرست از آن می‌تواند به حذف دائمی داده‌ها منجر شود.

متد `DELETE` برای **حذف یک منبع** از سرور استفاده می‌شود.

## خصوصیات DELETE

- **ناامن:** وضعیت سرور را تغییر می‌دهد
- **ایدم‌پوتنت:** حذف چندباره یک منبع نتیجه یکسان دارد (منبع وجود ندارد)
- **بدنه ندارد** (توصیه می‌شود)

## مثال با Minimal API


```csharp
app.MapDelete("/employees/{id}", (int id) =>
{
    // حذف از دیتابیس
    return Results.NoContent(); // 204 No Content
});
```


## نکات مهم

- DELETE معمولاً `204 No Content` برمی‌گرداند (بدون بدنه)
- اگر منبع پیدا نشد، `404 Not Found` برگردانید
- بعضی APIها DELETE را با `200 OK` و یک پیام تأیید پاسخ می‌دهند
- با DELETE می‌توان یک منبع تکی یا یک مجموعه را حذف کرد

## ارتباط با متدهای دیگر

- [[02-02-متد-get|GET]] برای خواندن، [[02-03-متد-post|POST]] برای ایجاد، [[02-04-متد-put|PUT]] برای به‌روزرسانی، DELETE برای حذف

[[02-00-فهرست-بخش|بازگشت به فهرست بخش]]


---

## قیاس

DELETE مانند انداختن چیزی در سطل زباله است — اگر منبع وجود داشته باشد حذف می‌شود، اگر نباشد هم اتفاقی نمی‌افتد (ایدم‌پوتنت).

## اشتباهات رایج

- برگرداندن 404 در DELETE برای منبعی که قبلاً حذف شده — DELETE ایدم‌پوتنت است و باید 204 برگرداند حتی اگر منبع نباشد
- داشتن Body در درخواست DELETE — استاندارد HTTP می‌گوید DELETE نباید Body داشته باشد
- عدم لاگ کردن عملیات DELETE — حذف داده غیرقابل بازگشت است، حتماً لاگ کنید

[[تمرینات/تمرینات-بخش-دوم|رفتن به تمرینات این بخش]]

---

## مثال عملی — حذف با دو رویکرد (سخت و نرم)


```csharp
// 1. Hard Delete — حذف فیزیکی از دیتابیس
app.MapDelete("/employees/{id:int}/hard", async (int id, AppDbContext db) =>
{
    var employee = await db.Employees.FindAsync(id);
    if (employee is null)
        return Results.NotFound();
    
    db.Employees.Remove(employee);
    await db.SaveChangesAsync();
    
    return Results.NoContent(); // 204
});

// 2. Soft Delete — فقط علامت‌گذاری به عنوان حذف‌شده
app.MapDelete("/employees/{id:int}", async (int id, AppDbContext db) =>
{
    var employee = await db.Employees.FindAsync(id);
    if (employee is null)
        return Results.NotFound();
    
    employee.IsDeleted = true;
    employee.DeletedAt = DateTime.UtcNow;
    await db.SaveChangesAsync();
    
    return Results.Ok(new { message = "Employee deactivated", id });
});

// فیلتر خودکار — در queryها فقط رکوردهای فعال برگردانده شوند
public static class EmployeeQueries
{
    public static IQueryable<Employee> Active(this IQueryable<Employee> q) 
        => q.Where(e => !e.IsDeleted);
}
```


---

## Idempotency DELETE — توضیح دقیق

DELETE **ایدم‌پوتنت است**. یعنی:

- اگر منبع وجود داشته باشد: بار اول حذف می‌کند، بار دوم منبع وجود ندارد
- اگر منبع وجود نداشته باشد: هیچ اتفاقی نمی‌افتد
- وضعیت نهایی در هر دو حالت: منبع وجود ندارد

پس پاسخ `404 Not Found` برای DELETE تکراری **اشتباه است**. پاسخ صحیح:
- بار اول: `204 No Content` یا `200 OK`
- بار دوم: باز هم `204 No Content` (چون وضعیت نهایی یکسان است)

توجه: برخی APIها (مثل Google Drive API) برای DELETE تکراری 404 برمی‌گردانند. این یک بحث داغ در جامعه REST است، اما استاندارد HTTP ایدم‌پوتنسی را تأیید می‌کند.

---

## Soft Delete در مقابل Hard Delete

| ویژگی | Hard Delete | Soft Delete |
|-------|-------------|-------------|
| عملیات | حذف از دیتابیس | `IsDeleted = true` |
| بازیابی | غیرممکن (مگر از Backup) | ممکن است |
| عملکرد | بهتر (ایندکس کوچک‌تر) | کندتر (همیشه `WHERE IsDeleted=false`) |
| یکتایی (Unique Constraint) | بدون مشکل | ممکن است مشکل ایجاد کند |
| قانونی (GDPR) | گاهی اجباری — داده باید کاملاً حذف شود | کافی نیست — داده هنوز وجود دارد |
| مناسب برای | داده موقت، کش، log | داده اصلی کاربران، سفارشات |

---

## کدهای وضعیت در DELETE

| وضعیت | Status Code | توضیح |
|-------|-------------|-------|
| حذف موفق، بدون بدنه | `204 No Content` | استاندارد و رایج‌ترین |
| حذف موفق، با پیام | `200 OK` | اگر بخواهید body بازگشت دهید |
| منبع یافت نشد | `404 Not Found` | — |
| دسترسی غیرمجاز | `401 Unauthorized` | کاربر وارد نشده |
| مجوز کافی نیست | `403 Forbidden` | کاربر اجازه حذف ندارد |
| عملیات ممنوع | `405 Method Not Allowed` | مثلاً حذف آخرین ادمین سیستم |

---

## Cascading Delete — حذف آبشاری

وقتی یک منبع والد حذف می‌شود، منابع فرزند چه می‌شوند؟ سه رویکرد:

```mermaid
graph LR
    A[حذف دپارتمان] --> B{رفتار با کارمندان}
    B --> C[Cascade: همه کارمندان حذف شوند]
    B --> D[Restrict: اگر کارمند دارد، حذف نشود]
    B --> E[Set Null: DepartmentId = NULL شود]
```

- **Cascade:** مناسب وقتی فرزند بدون والد معنی ندارد (مثل آیتم‌های یک فاکتور)
- **Restrict:** مناسب وقتی فرزند باید قبل از حذف والد منتقل شود
- **Set Null:** مناسب وقتی رابطه اختیاری است

---

## سناریوی واقعی — سرویس ابری حذف فایل (مثل Google Drive)

یک سرویس ابری مانند Google Drive یا OneDrive را در نظر بگیرید:

۱. کاربر فایل را به `DELETE /files/{id}` می‌فرستد
۲. سرور فایل را به یک دایرکتوری "زباله‌دان" منتقل می‌کند (`IsDeleted = true`)
۳. پاسخ `200 OK` با یک `undoToken` برمی‌گرداند
۴. کاربر می‌تواند ظرف ۳۰ روز فایل را بازیابی کند (PUT با undoToken)
۵. بعد از ۳۰ روز، یک Background Job فایل را Hard Delete می‌کند
۶. برای دیتاهای مهم، یک رکورد در جدول Audit لاگ می‌شود (چه کسی، چه زمانی، چه چیزی را حذف کرد)

---

## تغییرات نسخه

- **قبل از .NET 6:** Delete فقط با `[HttpDelete]` روی Controllerها
- **.NET 6:** `app.MapDelete()` در Minimal API
- **.NET 7:** امکان Add Filter روی Delete endpoints برای logging خودکار
- **.NET 8:** `Results.Extensions` برای بازگشت 204 بدون boilerplate در Minimal API
- **.NET 9:** PATCH به صورت توکار برای soft delete با ایجاد History record
