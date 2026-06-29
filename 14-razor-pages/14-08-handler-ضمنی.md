---
tags:
  - implicit_handler
  - razor_pages
  - pagehandler
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ Handler ضمنی
> اگر PageHandler متناظر با درخواست وجود نداشته باشد، ASP.NET Core به طور خودکار یک Handler خالی ایجاد کرده و صفحه مربوطه را رندر می‌کند.

# Handler ضمنی (Implicit Page Handler)

## مشکل: درخواست بدون Handler متناظر

گاهی اوقات یک فرم یا لینک به Handlerای اشاره می‌کند که در PageModel تعریف نشده است:

```html
<form method="post" asp-page-handler="saveOne">
    <button type="submit">Save</button>
</form>
```

```csharp
public class EditModel : PageModel
{
    // OnPostSave تعریف شده، اما OnPostSaveOne تعریف نشده
    public void OnPostSave() { }
}
```

## راهکار: Handler ضمنی

ASP.NET Core به طور خودکار یک Handler خالی ایجاد کرده و صفحه را رندر می‌کند:

```txt
POST /Employees/Edit?handler=saveOne
→ Handler ضمنی اجرا می‌شود
→ همان صفحه بدون تغییر رندر می‌شود
```

کد معادل Handler ضمنی چیزی شبیه به این است:

```csharp
// این متد به صورت خودکار توسط فریمورک ساخته می‌شود
public void OnPostSaveOne()
{
    // هیچ کاری انجام نمی‌دهد - فقط صفحه را رندر می‌کند
}
```

## مزایا

- صفحات حتی با وجود باگ در لینک‌ها依然 کار می‌کنند
- خطای 404 برای Handlerهای ناموجود رخ نمی‌دهد
- فرم‌ها همیشه حداقل صفحه فعلی را رندر می‌کنند

## نکته مهم

Handler ضمنی فقط صفحه را دوباره رندر می‌کند و هیچ منطقی را اجرا نمی‌کند. این یعنی داده‌های فرم پردازش نمی‌شوند.

[[14-00-فهرست-بخش|بازگشت به فهرست بخش]]

> [!tip]+ تشبیه
> Handler ضمنی مانند یک منشی خودکار است که اگر کسی را پشت خط پیدا نکند، پیغام می‌گذارد "کسی در دسترس نیست، بعداً تماس بگیرید" - صفحه را بدون تغییر برمی‌گرداند.

> [!warning]+ اشتباهات رایج
> - اعتماد به Handler ضمنی برای پردازش داده (داده پردازش نمی‌شود)
> - عدم تعریف Handler لازم و متکی بودن به Handler ضمنی
