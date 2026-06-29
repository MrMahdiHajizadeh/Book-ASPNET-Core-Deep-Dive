# ۴. Minimal API Routing

## Endpoint چیست؟
کنترل کننده درخواست که Response برمی‌گرداند. شناسه آن: Method + URL.

## Route Parameters
```csharp
app.MapGet("/employees/{id:int}", (int id) => ...);
app.MapGet("/employees/{name:alpha}", (string name) => ...);
app.MapGet("/search/{page?}", (int? page) => ...);
app.MapGet("/items/{page=1}", (int page) => ...);
```
- **Required:** `{id}` — اجباری
- **Optional:** `{id?}` — اختیاری (nullable)
- **Default:** `{page=1}` — مقدار پیش‌فرض
- **Constraint:** `{id:int}`, `{name:alpha}`, `{guid}`, `{length(10)}`

## Parameter Constraints
int, long, guid, decimal, bool, datetime, alpha, min(1), max(100), length(5), range(1,100), regex(^...$)

## Custom Constraint
```csharp
class EvenConstraint : IRouteConstraint { ... }
builder.RouteOptions.ConstraintMap.Add("even", typeof(EvenConstraint));
```

## Key Points
- Route template: `"/employees/{id:int}"` — Literal + Parameter segments
- 404 = route template مطابقت نداشت
- Routing middleware: `UseRouting()` + `UseEndpoints()`
