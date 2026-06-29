# ۲۸. Securing Web App

## جریان Authentication
1. کاربر credentials را ارسال می‌کند
2. سرور اعتبارسنجی می‌کند
3. **Authentication Ticket** (ClaimsPrincipal) ساخته می‌شود
4. Ticket در **Cookie** رمزنگاری‌شده ذخیره می‌شود
5. هر درخواست بعدی، Cookie خوانده می‌شود
6. Middleware `HttpContext.User` را تنظیم می‌کند

```csharp
// تنظیم
builder.Services.AddAuthentication(CookieAuthenticationDefaults.AuthenticationScheme)
    .AddCookie(options => options.LoginPath = "/Account/Login");
// تولید Ticket
var claims = new[] { new Claim(ClaimTypes.Name, username), new Claim(ClaimTypes.Role, "Admin") };
var identity = new ClaimsIdentity(claims, CookieAuthenticationDefaults.AuthenticationScheme);
await HttpContext.SignInAsync(new ClaimsPrincipal(identity));
// مجوزدهی
[Authorize(Roles = "Admin")]
public IActionResult Dashboard() => View();
// خروج
await HttpContext.SignOutAsync();
```

## HTTPS
```csharp
app.UseHttpsRedirection();
app.UseHsts(); // Strict-Transport-Security
```

## Key Points
- 401 =未 احراز هویت | 403 = احراز شده ولی مجوز ندارد
- Cookie به صورت خودکار رمزنگاری می‌شود
