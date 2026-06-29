# ۲۳. Web API — Documentation & Versioning

## Swagger
```csharp
builder.Services.AddSwaggerGen(c => {
    c.SwaggerDoc("v1", new OpenApiInfo { Title = "API", Version = "v1" });
});
app.UseSwagger();
app.UseSwaggerUI(c => c.SwaggerEndpoint("/swagger/v1/swagger.json", "API v1"));
```

## XML Comments
```xml
<GenerateDocumentationFile>true</GenerateDocumentationFile>
```
```csharp
builder.Services.AddSwaggerGen(c => {
    c.IncludeXmlComments(Path.Combine(AppContext.BaseDirectory, "MyApi.xml"));
});
// در Controller
/// <summary>Returns all employees</summary>
/// <response code="200">List of employees</response>
[HttpGet] [ProducesResponseType(typeof(List<Employee>), 200)]
public IActionResult GetAll() => Ok();
```

## Versioning
```csharp
[ApiVersion(1)] [Route("api/v{version:apiVersion}/[controller]")]
public class EmployeesController : ControllerBase { ... }
```
Swagger: سند جدا برای هر نسخه

## Key Points
- NuGet: `Swashbuckle.AspNetCore`
- XML Comments = مستندات خودکار
