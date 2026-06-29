---
tags:
  - endpoint
  - minimal_api
  - handler
cssclasses:
  - rtl
dir: rtl
---

# شناخت Endpoint

> [!abstract]+ چرا این مهم است؟
> Endpoint واحد اصلی پردازش درخواست است — هر API از مجموعه‌ای از endpointها تشکیل شده است.

**Endpoint** واحد اصلی پردازش درخواست در ASP.NET Core است. هر Endpoint سه بخش دارد:

## سه جزء Endpoint

1. **HTTP Method** — GET, POST, PUT, DELETE, PATCH
2. **URL Pattern** — `/employees/{id}`, `/products`
3. **Handler** — تابعی که اجرا می‌شود (Delegate)

این سه با هم هویت یکتای Endpoint را می‌سازند:

```
GET /employees → Handler1
POST /employees → Handler2
GET /employees/5 → Handler3
```

## مثال


```csharp
// Endpoint: GET /hello → تابع () => "Hello"
app.MapGet("/hello", () => "Hello World!");

// Endpoint: GET /employees/5 → تابع (int id) => ...
app.MapGet("/employees/{id}", (int id) => $"Employee {id}");
```


## Endpoint در مقابل Middleware

| ویژگی | Middleware | Endpoint |
|-------|-----------|----------|
| اجرا | برای همه درخواست‌ها | فقط برای Method+URL خاص |
| منطق | عمومی (لاگ، Auth) | اختصاصی (Business Logic) |
| تعداد | محدود | می‌تواند زیاد باشد |

Endpoint جایی است که **میان‌افزار مسیریابی** درخواست را به آن هدایت می‌کند. ببینید: [[04-02-میان‌افزار-مسیریابی|میان‌افزار مسیریابی]]

[[04-00-فهرست-بخش|بازگشت به فهرست بخش]]


---

## قیاس

Endpoint مانند یک میز مشخص در اداره دولتی است — ترکیبی از شماره باجه (Method) + نوع فرم (URL) + کارمند (Handler).

## اشتباهات رایج

- تعریف دو endpoint با Method و URL یکسان — خطای زمان اجرا می‌دهد
- عدم تفکیک منطق مختلف در endpointهای مجزا — یک endpoint نباید چند کار متفاوت انجام دهد
- فراموش کردن اینکه نام متد C# در endpoint اهمیتی ندارد — فقط Method و URL مهم هستند

[[تمرینات/تمرینات-بخش-چهارم|رفتن به تمرینات این بخش]]
