---
tags:
  - efcore
  - nuget
  - نصب
  - پکیج
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ چرا این مهم است؟
> نصب پکیج‌های اشتباه یا ناقص باعث سردرگمی و هدررفت زمان می‌شود — باید بدانید کدام پکیج برای کدام دیتابیس است.

EF Core به صورت پکیج‌های NuGet توزیع می‌شود. بسته به دیتابیس مورد نظر، پکیج‌های مختلفی باید نصب شوند.


| پکیج | توضیح |
|------|-------|
| `Microsoft.EntityFrameworkCore` | هسته اصلی EF Core (الزامی) |
| `Microsoft.EntityFrameworkCore.SqlServer` | Provider برای SQL Server |
| `Microsoft.EntityFrameworkCore.Tools` | ابزارهای Migration در Package Manager Console |


```powershell
Install-Package Microsoft.EntityFrameworkCore
Install-Package Microsoft.EntityFrameworkCore.SqlServer
Install-Package Microsoft.EntityFrameworkCore.Tools
```


```bash
dotnet add package Microsoft.EntityFrameworkCore
dotnet add package Microsoft.EntityFrameworkCore.SqlServer
dotnet add package Microsoft.EntityFrameworkCore.Tools
```


- `Npgsql.EntityFrameworkCore.PostgreSQL` — PostgreSQL
- `Pomelo.EntityFrameworkCore.MySql` — MySQL
- `Microsoft.EntityFrameworkCore.Sqlite` — SQLite
- `Microsoft.EntityFrameworkCore.InMemory` — دیتابیس درون حافظه (تست)

پس از نصب، آماده تنظیم `DbContext` و اتصال به دیتابیس هستید.

[[24-00-فهرست-بخش|بازگشت به فهرست بخش]]

---

> [!tip]+ تشبیه
> نصب پکیج‌های NuGet مثل اضافه کردن ابزارهای جدید به کارگاه خود است — هر ابزار برای کار خاصی طراحی شده.

> [!warning]+ نکات مهم
> - نصب `Microsoft.EntityFrameworkCore` به تنهایی کافی نیست — باید Provider دیتابیس را هم نصب کنید
> - نصب `Microsoft.EntityFrameworkCore.Tools` برای استفاده از دستورات Migration ضروری است
> - عدم تطابق نسخه پکیج‌ها با Target Framework پروژه

[[تمرینات/تمرینات-بخش-بیست-و-چهارم|رفتن به تمرینات این بخش]]


