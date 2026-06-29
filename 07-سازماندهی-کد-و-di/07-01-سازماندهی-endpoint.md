---
tags:
  - minimal_api
  - سازماندهی
  - endpoint
  - extension_method
cssclasses:
  - rtl
dir: rtl
---

# سازماندهی Endpointها در Minimal API

> [!abstract]+ چرا این مهم است؟
> بدون سازماندهی، `Program.cs` به یک فایل غیرقابل نگهداری تبدیل می‌شود — تفکیک endpointها به کلاس‌های جداگانه ضروری است.


---

## مشکل: Program.cs شلوغ

در پروژه‌های کوچک، نوشتن همه endpointها در `Program.cs` قابل قبول است. اما به محض اینکه endpointها زیاد شوند، این فایل غیرقابل نگهداری می‌شود.

## راه حل: کلاس‌های استاتیک Extension Method

Endpointها را بر اساس موجودیت یا domain دسته‌بندی کرده و در کلاس‌های استاتیک جداگانه قرار می‌دهیم:


```csharp
public static class EmployeeEndpoints
{
    public static void MapEmployeeEndpoints(this WebApplication app)
    {
        var group = app.MapGroup("/api/employees");
        
        group.MapGet("/", GetAll);
        group.MapGet("/{id}", GetById);
        group.MapPost("/", Create);
        group.MapPut("/{id}", Update);
        group.MapDelete("/{id}", Delete);
    }

    private static IResult GetAll(IRepository<Employee> repo) 
        => Results.Ok(repo.GetAll());

    private static IResult GetById(int id, IRepository<Employee> repo)
    {
        var emp = repo.Get(id);
        return emp is null 
            ? Results.NotFound() 
            : Results.Ok(emp);
    }

    private static IResult Create(Employee emp, IRepository<Employee> repo)
    {
        var created = repo.Add(emp);
        return Results.Created($"/api/employees/{created.Id}", created);
    }

    private static IResult Update(int id, Employee emp, IRepository<Employee> repo)
    {
        var updated = repo.Update(id, emp);
        return updated ? Results.NoContent() : Results.NotFound();
    }

    private static IResult Delete(int id, IRepository<Employee> repo)
    {
        var deleted = repo.Delete(id);
        return deleted ? Results.NoContent() : Results.NotFound();
    }
}
```


سپس در `Program.cs`:


```csharp
var builder = WebApplication.CreateBuilder(args);
// ...
var app = builder.Build();
app.MapEmployeeEndpoints();
app.Run();
```


## مزایا

- **تفکیک مسئولیت (Separation of Concerns)**
- **قابلیت نگهداری بالا**
- **تست‌پذیری بهتر**
- **هم‌خوانی با اصول معماری تمیز (Clean Architecture)**

---

## خلاصه

- Endpointها را در کلاس‌های استاتیک با `this WebApplication app` سازماندهی کنید
- از `MapGroup` برای دسته‌بندی مسیرها استفاده کنید
- این روش پایه‌ای برای معماری تمیز در Minimal API است

---

## قیاس

سازماندهی endpointها مانند مرتب کردن کتاب‌ها در قفسه‌های جداگانه بر اساس موضوع است — به جای یک کوه کتاب در گوشه اتاق (Program.cs), هر موضوع در قفسه خودش.

## اشتباهات رایج

- نوشتن همه endpointها در `Program.cs` — با بزرگ شدن پروژه غیرقابل نگهداری می‌شود
- عدم استفاده از `MapGroup` برای مسیرهای مشابه — `MapGroup` پیشوند مسیر را یک بار تعریف می‌کند
- فراموش کردن Extension Method برای ثبت Endpoint — `this WebApplication app` الگوی استاندارد است

[[تمرینات/تمرینات-بخش-هفتم|رفتن به تمرینات این بخش]]

> [!note]
> [[07-02-مشکل-وابستگی|درس بعد: مشکل وابستگی]]
