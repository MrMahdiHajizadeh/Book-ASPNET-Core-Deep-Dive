---
tags:
  - minimal_api
  - iresult
  - typedresults
  - result_helper
cssclasses:
  - rtl
dir: rtl
---

# IResult و TypedResults

> [!abstract]+ چرا این مهم است؟
> `IResult` قدرت کنترل کامل response را به شما می‌دهد — status code، headers و body را به صورت حرفه‌ای مدیریت کنید.


---

## اینترفیس IResult

`IResult` یک اینترفیس در فضای نام `Microsoft.AspNetCore.Http` است. هر کلاسی که این اینترفیس را پیاده‌سازی کند می‌تواند به عنوان خروجی یک endpoint Minimal API استفاده شود. این اینترفیس یک متد اصلی دارد:


```csharp
public interface IResult
{
    Task ExecuteAsync(HttpContext httpContext);
}
```


`ExecuteAsync` وظیفه نوشتن response (status code, headers, body) را بر عهده دارد.

## کلاس Results

کلاس استاتیک `Results` شامل متدهای کمکی برای تولید رایج‌ترین نتایج است:


```csharp
app.MapGet("/ok", () => Results.Ok(new Employee { Id = 1, Name = "Ali" }));
app.MapGet("/notfound", () => Results.NotFound());
app.MapGet("/badrequest", () => Results.BadRequest("Invalid data"));
app.MapGet("/created", () => Results.Created("/employee/1", new Employee()));
```


## TypedResults با Generic Type

`TypedResults` مانند `Results` است اما یک generic type همراه دارد. این type-safe بودن به مستندسازی OpenAPI/Swagger کمک می‌کند:


```csharp
app.MapGet("/employee/{id}", (int id) =>
{
    if (id <= 0)
        return TypedResults.Problem("Invalid Id", statusCode: 400);
    var emp = repository.Get(id);
    if (emp is null)
        return TypedResults.NotFound();
    return TypedResults.Ok(emp);
});
```


مهم‌ترین متدهای `TypedResults`:

| متد | status code | کاربرد |
|-----|-------------|--------|
| `Ok<T>(T)` | 200 | موفقیت با داده |
| `Created<T>(string, T)` | 201 | ایجاد منبع جدید |
| `NoContent()` | 204 | موفقیت بدون داده |
| `BadRequest<T>(T)` | 400 | خطای کلاینت |
| `NotFound()` | 404 | منبع پیدا نشد |
| `Problem(ProblemDetails)` | 500 | خطای سرور |

---

## خلاصه

- `IResult` امکان کنترل کامل response را می‌دهد
- `Results` متدهای کمکی برای نتایج رایج ارائه می‌دهد
- `TypedResults` نسخه نوع‌دار (type-safe) `Results` است
- همیشه برای خطاها از status code مناسب استفاده کنید

---

## قیاس

`IResult` مانند یک جعبه خالی و `TypedResults` مانند یک جعبه با برچسب است — اولی هر چیزی می‌تواند باشد، دومی مشخص است چه چیزی داخلش است.

## اشتباهات رایج

- استفاده از `Results.Ok` برای همه موارد — برای ایجاد منبع جدید از `Results.Created` استفاده کنید
- عدم تفکیک بین `Results` و `TypedResults` — `TypedResults` برای OpenAPI/Swagger type-safeتر است
- فراموش کردن return `Results.Problem` به جای `Results.BadRequest` با string — Problem Details استاندارد است

[[تمرینات/تمرینات-بخش-ششم|رفتن به تمرینات این بخش]]

> [!note]
> [[06-03-استاندارد-problem-details|درس بعد: Problem Details]]

## مقایسه

| ویژگی | Results | TypedResults |
|-------|---------|-------------|
| نوع بازگشتی | `IResult` | `<TResult>` (نوع مشخص) |
| مستندات | جزئیات کامل ندارد | نوع دقیق را مشخص می‌کند |
| انعطاف | بالا | متوسط |
| OpenAPI | توضیحات ناقص | توضیحات کامل |
