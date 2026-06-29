---
tags:
  - مدل_بایندینگ
  - query
  - query_string
cssclasses:
  - rtl
dir: rtl
---

# بایند به Query String

> [!abstract]+ چرا این مهم است؟
> Query Binding برای فیلتر، جستجو و صفحه‌بندی در APIها ضروری است و تجربه کاربری را بهبود می‌بخشد.

Query Binding داده را از Query String URL می‌خواند. معمولاً برای فیلتر، صفحه‌بندی و جستجو استفاده می‌شود.

## تعریف


```csharp
app.MapGet("/employees", (string? department, int page) =>
{
    return $"Dept: {department}, Page: {page}";
});
```


| URL | department | page |
|-----|------------|------|
| `/employees?department=IT&page=1` | "IT" | 1 |
| `/employees?page=2` | null | 2 |

## تطبیق نام

نام پارامتر C# با key در Query String تطبیق داده می‌شود (بدون حساسیت به حروف):


```csharp
// /employees?search=laptop&sort=asc
app.MapGet("/employees", (string search, string sort) => ...);
```


## نوع‌های پیچیده

برای یک شیء کامل:


```csharp
app.MapGet("/search", (SearchParams search) => ...);

public class SearchParams
{
    public string? Term { get; set; }
    public int Page { get; set; } = 1;
    public int Size { get; set; } = 10;
}
```


Query: `/search?term=laptop&page=2&size=20`

[[05-00-فهرست-بخش|بازگشت به فهرست بخش]]


---

## قیاس

بایند به Query String مانند خواندن یادداشت‌های روی یک تابلوی اعلانات است — پارامترهای اضافی که به URL چسبانده شده‌اند.

## اشتباهات رایج

- عدم اعتبارسنجی مقادیر Query String — کاربر می‌تواند هر مقداری ارسال کند
- استفاده از Query String برای شناسه منبع — شناسه باید در Route باشد
- فراموش کردن optional کردن پارامترهای Query — همه پارامترهای Query باید nullable یا پیش‌فرض داشته باشند

[[تمرینات/تمرینات-بخش-پنجم|رفتن به تمرینات این بخش]]
