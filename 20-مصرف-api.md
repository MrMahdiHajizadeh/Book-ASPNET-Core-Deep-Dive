# ۲۰. Consume API

## HttpClientFactory
```csharp
// ثبت
builder.Services.AddHttpClient();
// تزریق و استفاده
public class DeptController(IHttpClientFactory factory) : Controller {
    public async Task<IActionResult> Details(int id) {
        var client = factory.CreateClient();
        client.BaseAddress = new Uri("https://localhost:7001/");
        var response = await client.GetAsync($"departments/{id}");
        var json = await response.Content.ReadAsStringAsync();
        var dept = JsonSerializer.Deserialize<Department>(json,
            new JsonSerializerOptions { PropertyNameCaseInsensitive = true });
        return View(dept);
    }
}
```

## Named Clients
```csharp
builder.Services.AddHttpClient("API", c => c.BaseAddress = new Uri("https://localhost:7001/"));
// استفاده
var client = factory.CreateClient("API");
```

## Polly (Transient Errors)
```csharp
builder.Services.AddHttpClient("API").AddTransientHttpErrorPolicy(p =>
    p.WaitAndRetryAsync(3, retryAttempt => TimeSpan.FromSeconds(Math.Pow(2, retryAttempt))));
```

## Key Points
- همیشه از HttpClientFactory استفاده کنید (نه HttpClient مستقیم — Socket exhaustion)
- Polly = Retry + Circuit Breaker
