# ۱۰. MVC — Producing Results

## انواع نتایج
```csharp
return View(model);        // HTML — رایج‌ترین
return Content("text");    // plain text
return Json(data);         // JSON
return File(bytes, "pdf"); // فایل
return Redirect("/home");  // Redirect
return RedirectToAction("Index"); // به Action دیگر
return RedirectToPage("/Index");  // به Razor Page
return NotFound();         // 404
return BadRequest();       // 400
return Unauthorized();     // 401
return StatusCode(500);    // وضعیت دلخواه
return PhysicalFile(path, "jpg"); // فایل از مسیر فیزیکی
```

## ViewResult
معمولاً با helper `View()` برگردانده می‌شود. View discovery: `Views/{Controller}/{Action}.cshtml`
```csharp
return View();                         // Views/Home/Index.cshtml
return View("CustomView", model);      // Views/Home/CustomView.cshtml
return View("../Shared/_Layout.cshtml"); // مسیر نسبی
```

## ActionResult<T>
```csharp
[HttpGet] public ActionResult<Employee> Get(int id) {
    var emp = repo.Find(id);
    if (emp == null) return NotFound();
    return emp;  // implicit conversion to Ok(emp)
}
```

## Content Negotiation
بسته به Accept header خروجی JSON یا XML برمی‌گرداند:
```csharp
[Produces("application/json")]
[ProducesResponseType(typeof(Employee), 200)]
public IActionResult Get(int id) { ... }
```

## Key Points
- View = HTML, Json = API, File = دانلود, Redirect = هدایت
- helper methodها در Controller Base Class وجود دارند
- ActionResult<T> = ترکیب نتیجه موفق و خطا در یک امضا
- Content Negotiation = خروجی متناسب با درخواست کلاینت
