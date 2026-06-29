---
tags:
  - adonet
  - efcore
  - orm
  - مقایسه
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ چرا این مهم است؟
> انتخاب ابزار مناسب برای دسترسی به دیتابیس تأثیر مستقیمی بر سرعت توسعه و نگهداری پروژه دارد.

قبل از EF Core، توسعه‌دهندگان مستقیماً با ADO.NET کار می‌کردند. این رویکرد نیازمند نوشتن کد تکراری زیاد بود.


```csharp
// ADO.NET — کد تکراری زیاد
using var connection = new SqlConnection(connectionString);
connection.Open();

using var command = new SqlCommand(
    "SELECT Id, Name, Salary FROM Employees WHERE DepartmentId = @deptId",
    connection);

command.Parameters.AddWithValue("@deptId", departmentId);

using var reader = command.ExecuteReader();
var employees = new List<Employee>();

while (reader.Read())
{
    employees.Add(new Employee
    {
        Id = (int)reader["Id"],
        Name = reader["Name"].ToString(),
        Salary = (decimal)reader["Salary"]
    });
}
```


```csharp
// EF Core — کد تمیز و خواناتر
var employees = await _context.Employees
    .Where(e => e.DepartmentId == departmentId)
    .ToListAsync();
```


- **حذف کد Plumbing:** نیازی به باز و بسته کردن دستی Connection، Command، Parameter، Reader نیست
- **Mapping خودکار:** ردیف‌های دیتابیس مستقیماً به اشیاء C# نگاشت می‌شوند
- **تایپ‌سیِف بودن:** کوئری‌ها با LINQ نوشته می‌شوند و کامپایلر خطاها را می‌گیرد
- **تغییرات خودکار:** تغییرات اشیاء به SQL Update/Insert/Delete تبدیل می‌شود
- **کشیدن کوئری:** EF Core برای جلوگیری از N+1 بهینه‌سازی دارد

البته EF Core یک Abstract Layer است. برای سناریوهای پیچیده، ADO.NET مستقیم یا Dapper گزینه‌های بهتری هستند.

[[24-00-فهرست-بخش|بازگشت به فهرست بخش]]

---

> [!tip]+ تشبیه
> EF Core مثل یک مترجم خودکار است در مقابل جستجوی دستی در دیکشنری (ADO.NET) — سریع‌تر، تمیزتر و با خطای کمتر.

> [!warning]+ نکات مهم
> - EF Core یک Abstract Layer است — برای کوئری‌های بسیار پیچیده، Dapper یا ADO.NET مستقیم مناسب‌ترند
> - Over-fetching داده‌ها با `SELECT *` بدون استفاده از `Select()` برای انتخاب ستون‌های خاص
> - عدم آگاهی از نحوه ترجمه LINQ به SQL — بعضی کوئری‌ها ممکن است بسیار ناکارآمد ترجمه شوند

[[تمرینات/تمرینات-بخش-بیست-و-چهارم|رفتن به تمرینات این بخش]]


