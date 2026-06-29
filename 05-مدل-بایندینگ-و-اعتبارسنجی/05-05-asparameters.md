---
tags:
  - مدل_بایندینگ
  - asparameters
  - group
  - سازماندهی
cssclasses:
  - rtl
dir: rtl
---

# AsParameters — گروه‌بندی پارامترها

> [!abstract]+ چرا این مهم است؟
> وقتی تعداد پارامترهای endpoint از ۳-۴ تا بیشتر شود، `[AsParameters]` خوانایی کد را به شدت بهبود می‌بخشد.

وقتی پارامترهای یک Endpoint زیاد می‌شوند، می‌توانید آن‌ها را در یک کلاس گروه‌بندی کنید. `AsParameters` این کار را بدون نیاز به تزریق سرویس انجام می‌دهد.

## مشکل


```csharp
app.MapGet("/search", (string term, int page, int size,
    string sortBy, string? category, bool? inStock) =>
{
    // 6 پارامتر! خوانایی پایین
});
```


## راه حل با AsParameters


```csharp
app.MapGet("/search", ([AsParameters] SearchRequest request) =>
{
    return $"Search: {request.Term}, Page: {request.Page}";
});

public class SearchRequest
{
    public string? Term { get; set; }
    public int Page { get; set; } = 1;
    public int Size { get; set; } = 10;
    public string? SortBy { get; set; }
    public string? Category { get; set; }
    public bool? InStock { get; set; }
}
```


## نحوه کار

`[AsParameters]` به Model Binder می‌گوید خواص این کلاس را از منابع مختلف (Route, Query, Header) پر کند. نیازی به `new` کردن دستی نیست.

## مزایا

- **خوانایی** — پارامترها گروه‌بندی شده‌اند
- **قابلیت استفاده مجدد** — کلاس SearchRequest در جاهای دیگر هم قابل استفاده است
- **سازگاری با Validation** — می‌توانید روی خواص آن Data Annotation بگذارید
- **مقادیر پیش‌فرض** — در کلاس تعریف می‌شود

[[05-00-فهرست-بخش|بازگشت به فهرست بخش]]


---

## قیاس

`[AsParameters]` مانند یک پوشه اداری است که تمام مدارک مرتبط (پارامترها) را در یک جا جمع می‌کند — به جای چند برگ کاغذ جدا، یک پوشه تحویل می‌دهید.

## اشتباهات رایج

- استفاده از `[AsParameters]` برای کلاس‌هایی با properties کم — اگر ۱-۲ پارامتر دارید نیازی نیست
- فراموش کردن اینکه properties کلاس باید public setter داشته باشند — Binding نیاز setter دارد
- عدم استفاده مجدد از کلاس‌های AsParameters — می‌توانید در چند endpoint از یک کلاس استفاده کنید

[[تمرینات/تمرینات-بخش-پنجم|رفتن به تمرینات این بخش]]
