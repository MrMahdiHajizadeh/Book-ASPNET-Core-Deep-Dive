---
tags:
  - mvc
  - viewstart
  - layout
  - convention
  - razor_view
cssclasses:
  - rtl
dir: rtl
---

# `_ViewStart` — مرکزی‌سازی تنظیم Layout

> [!abstract]+ چرا این مهم است؟
> در Viewهای مختلف کد تکراری `@{ Layout = "_Layout"; }` را می‌نویسید. `_ViewStart.cshtml` این مشکل را حل کرده و Layout را به صورت سراسری تنظیم می‌کند.

## مشکل: تکرار تنظیم Layout

هر View نیاز به تنظیم Layout داشت:

```cshtml
@* در هر View *@
@{
    Layout = "_Layout";
}
```

## راه‌حل: `_ViewStart.cshtml`

فایل `_ViewStart.cshtml` را در پوشه `Views` قرار دهید. این فایل قبل از هر View اجرا می‌شود:

```cshtml
@* Views/_ViewStart.cshtml *@
@{
    Layout = "_Layout";
}
```

حالا می‌توانید `@{}` مربوط به Layout را از همه Viewها حذف کنید.

## ترتیب اجرا: Viewهای تو در تو

می‌توانید `_ViewStart` را هم در ریشه `Views` و هم در زیرپوشه‌ها (مثل `Views/Department`) قرار دهید:

1. ابتدا `_ViewStart` در ریشه (`Views/_ViewStart.cshtml`) اجرا می‌شود
2. سپس `_ViewStart` در پوشه کنترلر (مثل `Views/Department/_ViewStart.cshtml`) اجرا می‌شود

این قابلیت برای تنظیم Layout پیش‌فرض در سطح عمومی و overriding در سطح کنترلر مفید است.

```cshtml
@* Views/Department/_ViewStart.cshtml — فقط برای Department *@
@{
    Layout = "_DepartmentLayout"; // Layout متفاوت برای این بخش
}
```

## کاربردهای دیگر

علاوه بر Layout، می‌توانید تنظیمات سراسری دیگر را هم در `_ViewStart` قرار دهید:

```cshtml
@{
    Layout = "_Layout";
    ViewBag.Title = "My Application";
}
```

> [!tip]+ تشبیه
> `_ViewStart` مانند بخش‌نامه داخلی شرکت است. یکبار ابلاغ می‌شود و همه بخش‌ها (Viewها) ملزم به پیروی هستند. اگر نیاز به استثنا دارید، در همان بخش (پوشه) یک ابلاغیه جدید صادر کنید.

> [!warning]+ اشتباهات رایج
> - اگر `_ViewStart` را حذف کنید، هیچ Layoutی اعمال نمی‌شود و صفحه‌ها ناقص نمایش می‌یابند
> - `_ViewStart` فقط در پوشه `Views` کار می‌کند — آن را جاهای دیگر قرار ندهید
> - اگر `_ViewStart` در ریشه و زیرپوشه هر دو Layout متفاوت تنظیم کنند، Layout زیرپوشه اولویت دارد (دومی اجرا می‌شود)

[[12-00-فهرست-بخش|بازگفت به فهرست بخش]]
