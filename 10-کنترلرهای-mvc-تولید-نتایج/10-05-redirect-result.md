---
tags:
  - mvc
  - redirect_result
  - redirect_to_action
  - local_redirect
  - status_code_302
cssclasses:
  - rtl
dir: rtl
---

# Redirect Results

> [!abstract]+ چرا این مهم است؟
> هدایت کاربر از یک صفحه به صفحه دیگر یکی از نیازهای رایج برنامه‌های وب است. RedirectResult این کار را با status code 302 (موقت) یا 301 (دائمی) انجام می‌دهد.

## سه نوع Redirect

### ۱. RedirectToActionResult — هدایت به اکشن دیگر

با مشخص کردن نام اکشن و کنترلر (می‌تواند در کنترلر دیگر باشد):

```csharp
return RedirectToAction("GetEmployeesByDepartment", "Employees",
    new { id = department.Id });
```

### ۲. LocalRedirectResult — هدایت به URL داخلی

مشابه قبلی اما با ذکر مستقیم URL:

```csharp
return LocalRedirect($"/employees/GetEmployeesByDepartment/{department.Id}");
```

### ۳. RedirectResult — هدایت به URL خارجی

برای هدایت به سایت دیگر (مثل Google):

```csharp
return Redirect("https://google.com");
```

## نسخه Permanent (301)

هر سه نوع یک نسخه دائمی (301 Moved Permanently) دارند:

```csharp
return RedirectToActionPermanent("Index", "Home");
return LocalRedirectPermanent("/home/index");
return RedirectPermanent("https://new-site.com");
```

## استفاده از nameof برای جلوگیری از Hardcoding

```csharp
return RedirectToAction(nameof(EmployeesController.GetEmployeesByDepartment),
    nameof(EmployeesController).Replace("Controller", ""),
    new { id });
```

> [!tip]+ تشبیه
> Redirect مانند یک تابلو راهنما در تقاطع است. RedirectToAction = تابلویی که می‌گوید «به خیابان فلان برو». LocalRedirect = تابلویی با آدرس دقیق. Redirect = تابلویی که شما را به شهر دیگر هدایت می‌کند. نسخه Permanent = تابلو «یک‌طرفه دائمی».

> [!warning]+ اشتباهات رایج
> - از `Redirect` برای URLهای داخلی استفاده نکنید — از `LocalRedirect` استفاده کنید تا از حملات open redirect جلوگیری شود
> - برای تغییر مسیر APIهای بازنشسته از status code 301 (Permanent) استفاده کنید نه 302
> - همیشه مسیرها را دقیق بررسی کنید — یک اشتباه در نام کنترلر یا اکشن باعث 404 می‌شود

[[10-00-فهرست-بخش|بازگشت به فهرست بخش]]
