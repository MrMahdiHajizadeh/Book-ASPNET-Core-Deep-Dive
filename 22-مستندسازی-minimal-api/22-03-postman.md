---
tags:
  - collection
  - import
  - minimal_api
  - openapi
  - postman
  - testing
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ چرا این مهم است؟
> Postman مثل یک منتقد غذا است که همه غذاهای منو را می‌چشد و نظر می‌دهد — می‌توانید هر API را بدون نوشتن کد تست کنید.


---

**Postman** یک ابزار محبوب برای تست API است. می‌توانید فایل OpenAPI JSON را به Postman **وارد (Import)** کنید تا یک Collection آماده داشته باشید.


1. برنامه را اجرا کنید
2. به `GET /openapi/v1.json` بروید و فایل JSON را ذخیره کنید
3. در Postman: **File → Import**
4. فایل JSON را انتخاب کنید
5. یک Collection با تمام endpointها ساخته می‌شود


- تمام endpointها با Method و Path صحیح از قبل تنظیم شده‌اند
- پارامترها و Body نمونه (Sample) در اختیار شماست
- می‌توانید درخواست‌ها را ذخیره و مرتب کنید
- تست خودکار (Automated Testing) با Collection Runner


- پس از تغییر API، دوباره فایل JSON را import کنید تا Postman به‌روز شود
- می‌توانید از **Postman Environment** برای تغییر Base URL بین محیط‌های مختلف استفاده کنید


اگر نمی‌خواهید از Postman استفاده کنید، درس بعد **Swagger UI** را معرفی می‌کند که یک رابط مستقیم در مرورگر برای تست API است.

[[22-04-swagger|درس بعد: Swagger UI]]


> [!tip]+ تشبیه
> Postman مثل یک منتقد حرفه‌ای غذاست — منوی API را import می‌کند، هر غذا (endpoint) را می‌چشد و نتیجه را ثبت می‌کند.

> [!warning]+ اشتباهات رایج
> - بعد از تغییر API، حتماً فایل OpenAPI را دوباره import کنید
> - از Postman Environment برای مدیریت Base URLهای مختلف استفاده کنید
> - Postman Collection Runner برای تست خودکار API مفید است

[[تمرینات/تمرینات-بخش-۲۲|رفتن به تمرینات این بخش]]

