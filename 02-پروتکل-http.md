# ۲. HTTP Protocol & HttpContext

## HttpContext
شیء مرکزی هر درخواست. شامل `Request` و `Response`.

## HTTP Methods
- **GET:** دریافت اطلاعات (ایمن، idempotent)
- **POST:** ایجاد منبع جدید (نه ایمن، نه idempotent)
- **PUT:** جایگزینی کامل منبع (idempotent)
- **DELETE:** حذف منبع (idempotent)
- **PATCH:** به‌روزرسانی جزئی

```csharp
app.MapGet("/api/employees", () => repo.GetAll());
app.MapPost("/api/employees", (Employee e) => repo.Add(e));
app.MapPut("/api/employees/{id}", (int id, Employee e) => repo.Update(id, e));
app.MapDelete("/api/employees/{id}", (int id) => repo.Delete(id));
```

## Query String
داده در URL بعد از `?`: `?id=1&name=john`

## Headers
فراداده درخواست: Content-Type, Authorization, Accept

## Status Codes
- 200 OK | 201 Created | 204 No Content
- 400 Bad Request | 401 Unauthorized | 403 Forbidden | 404 Not Found
- 500 Internal Server Error

## Request in HttpContext
```csharp
app.Run(async context => {
    context.Response.StatusCode = 200;
    await context.Response.WriteAsync("Hello");
});
```

## Key Points
- ترکیب Method + URL = شناسه Endpoint
- Headerها برای auth و metadata استفاده می‌شوند
