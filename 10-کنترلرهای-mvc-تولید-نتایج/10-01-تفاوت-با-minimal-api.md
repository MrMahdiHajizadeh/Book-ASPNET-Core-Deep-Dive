---
tags:
  - mvc
  - producing_results
  - controller
  - view_result
  - minimal_api
cssclasses:
  - rtl
dir: rtl
---

# تفاوت‌های اصلی در تولید نتایج

> [!abstract]+ چرا این مهم است؟
> کنترلرهای MVC عمدتاً برای نمایش UI طراحی شده‌اند، بنابراین تولید نتایج در آنها با Minimal API تفاوت دارد. ViewResult مهم‌ترین نتیجه در MVC است.

## نتیجه اصلی: ViewResult

در برنامه‌های با رابط کاربری، مهم‌ترین نتیجه، **ViewResult** است که یک صفحه HTML کامل را برمی‌گرداند. برخلاف Minimal API که از نتایجی مثل `BadRequest` و `NotFound` برای خطاها استفاده می‌کند، در MVC خطاها معمولاً در همان صفحه View نمایش داده می‌شوند.

## انواع نتایج در MVC

با اینکه ViewResult مهم‌ترین است، کنترلرها چندین نوع نتیجه دیگر هم دارند:

| نتیجه | کاربرد |
|-------|--------|
| **ViewResult** | نمایش صفحه HTML (بخش بعدی) |
| **ContentResult** | بازگرداندن متن ساده یا HTML دلخواه |
| **JsonResult** | بازگرداندن JSON بدون توجه به فرمت خروجی |
| **FileResult** | دانلود فایل یا نمایش در مرورگر |
| **RedirectResult** | هدایت کاربر به صفحه دیگر |

## IActionResult — رابط مشترک

همه نتایج، واسط `IActionResult` را پیاده‌سازی می‌کنند. متدهای کمکی در کلاس پایه `Controller` به شما کمک می‌کنند بدون وهله‌سازی مستقیم کلاس‌ها، نتایج را تولید کنید:

```csharp
return View();          // ViewResult
return Content("...");  // ContentResult
return Json(obj);       // JsonResult
return File(...);       // FileResult
return Redirect(...);   // RedirectResult
```

> [!tip]+ تشبیه
> ViewResult مانند یک وب‌سایت کامل است، در حالی که ContentResult یک یادداشت متنی ساده، JsonResult یک کارت اطلاعات، FileResult یک فایل ضمیمه و RedirectResult یک تابلو راهنماست که شما را به جای دیگری هدایت می‌کند.

> [!warning]+ اشتباهات رایج
> - در برنامه‌های UI، از بازگرداندن مستقیم `BadRequest()` خودداری کنید — بهتر است خطاها را در همان View نمایش دهید
> - نوع خروجی اکشن متد را `IActionResult` قرار دهید تا انعطاف داشته باشید
> - ViewResult را در این بخش یاد نمی‌گیرید — در بخش‌های بعدی (Razor Views) پوشش داده می‌شود

[[10-00-فهرست-بخش|بازگشت به فهرست بخش]]
