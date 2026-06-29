---
tags:
  - cookie_security
  - hsts
  - https
  - ssl
  - امنیت
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ چرا این مهم است؟
> بدون HTTPS، کوکی احراز هویت و تمام داده‌ها به صورت متن ساده در شبکه منتقل می‌شوند — هر کسی می‌تواند آنها را بخواند.

HTTPS ترافیک بین مرورگر و سرور را رمزنگاری می‌کند. بدون HTTPS، کوکی احراز هویت و اطلاعات حساس به صورت متن ساده در شبکه منتقل می‌شوند.


```csharp
var app = builder.Build();

// هدایت HTTP به HTTPS
app.UseHttpsRedirection();

// HSTS — به مرورگر بگوید همیشه از HTTPS استفاده کند
app.UseHsts();
```


هر درخواست HTTP را به HTTPS هدایت می‌کند:

```
http://example.com/dashboard  →  https://example.com/dashboard
```


به مرورگر می‌گوید برای مدت مشخصی (مثلاً ۳۰ روز) فقط از HTTPS استفاده کند:


```csharp
if (app.Environment.IsProduction())
{
    app.UseHsts();  // پیش‌فرض: 30 روز
}
```


```csharp
builder.Services.AddHsts(options =>
{
    options.MaxAge = TimeSpan.FromDays(365);
    options.IncludeSubDomains = true;
    options.Preload = true;
});
```


- کوکی `SecurePolicy` را روی `Always` تنظیم کنید تا فقط از طریق HTTPS ارسال شود
- در محیط Development از `dotnet dev-certs https --trust` استفاده کنید
- در Production حتماً SSL certificate معتبر داشته باشید


```csharp
builder.Services.AddAuthentication(CookieAuthenticationDefaults.AuthenticationScheme)
    .AddCookie(options =>
    {
        options.Cookie.SecurePolicy = CookieSecurePolicy.Always;  // فقط HTTPS
        options.Cookie.SameSite = SameSiteMode.Strict;
        options.Cookie.HttpOnly = true;
    });
```


[[28-00-فهرست-بخش|بازگشت به فهرست بخش]]

---

> [!tip]+ تشبیه
> HTTPS مثل صحبت کردن در یک اتاق ضدصدا است — هیچ کس بیرون از اتاق نمی‌تواند بشنود چه می‌گویید.

> [!warning]+ نکات مهم
> - فراموش کردن `UseHttpsRedirection()` — ترافیک HTTP به HTTPS هدایت نمی‌شود
> - فعال نکردن HSTS — مرورگر دفعه بعد دوباره از HTTP استفاده می‌کند
> - عدم تنظیم `Cookie.SecurePolicy = Always` — کوکی از طریق HTTP ارسال می‌شود


