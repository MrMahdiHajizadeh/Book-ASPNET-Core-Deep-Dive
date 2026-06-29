# ۲۲. Minimal API — Documentation & Versioning

## OpenAPI
```csharp
builder.Services.AddOpenApi();
if (app.Environment.IsDevelopment()) app.MapOpenApi();
```
URL: `/openapi/v1.json`

## Swagger UI
```csharp
builder.Services.AddEndpointsApiExplorer();
app.UseSwaggerUI();
```

## Details
```csharp
app.MapGet("/employees", () => ...)
   .WithTags("Employees")
   .WithDescription("Returns all employees")
   .Produces<List<Employee>>(200)
   .Produces(500);
```

## Versioning
```csharp
builder.Services.AddApiVersioning(options => {
    options.ReportApiVersions = true;
    options.AssumeDefaultVersionWhenUnspecified = true;
    options.DefaultApiVersion = new ApiVersion(1, 0);
});
app.MapGet("/v{version:apiVersion}/employees", () => ...)
   .WithApiVersionSet(set).MapToApiVersion(1, 0);
```

## Key Points
- NuGet: `Microsoft.AspNetCore.OpenApi`
- TypedResults → OpenAPI خودکار تشخیص می‌دهد
