---
tags:
  - mvc
  - file_result
  - virtual_file
  - physical_file
  - file_content
cssclasses:
  - rtl
dir: rtl
---

# File Results

> [!abstract]+ چرا این مهم است؟
> برنامه‌های وب نیاز به ارائه فایل به کاربران دارند — چه برای مشاهده آنلاین و چه برای دانلود. FileResult این امکان را با سه روش مختلف فراهم می‌کند.

## سه نوع FileResult

### ۱. VirtualFileResult — فایل در پوشه wwwroot

برای فایل‌هایی که در پوشه `wwwroot` قرار دارند:

```csharp
public IActionResult DownloadVRF()
{
    return new VirtualFileResult("readme.txt", "text/plain");
}
```

### ۲. PhysicalFileResult — فایل خارج از wwwroot

برای فایل‌هایی که در جای دیگری از دیسک قرار دارند:

```csharp
public IActionResult DownloadPDF()
{
    return new PhysicalFileResult(@"C:\temp\sample.pdf", "application/pdf");
}
```

### ۳. FileContentResult — محتوای فایل

زمانی که محتوای فایل را از یک منبع غیرفیزیکی (مثل دیتابیس) دارید:

```csharp
public IActionResult DownloadCF()
{
    byte[] fileBytes = System.IO.File.ReadAllBytes(@"C:\temp\sample.pdf");
    return new FileContentResult(fileBytes, "application/pdf");
}
```

## متدهای کمکی

کلاس `Controller` متد `File()` با ۲۴ overload مختلف دارد:

```csharp
return File("readme.txt", "text/plain");           // Virtual
return PhysicalFile("path", "application/pdf");    // Physical
return File(fileBytes, "application/pdf");         // Content
```

## دانلود در مقابل نمایش

- اگر MIME type را مشخص کنید (مثل `application/pdf`)، مرورگر فایل را نمایش می‌دهد
- اگر از `application/octet-stream` استفاده کنید، مرورگر فایل را **دانلود** می‌کند

> [!tip]+ تشبیه
> VirtualFileResult = فایلی که داخل گاوصندوق (wwwroot) است. PhysicalFileResult = فایلی که در جای دیگری از خانه است. FileContentResult = فایلی که محتوای آن را حفظ کرده‌اید اما اصل فایل را ندارید.

> [!warning]+ اشتباهات رایج
> - برای فایل‌های خارج از `wwwroot` از `PhysicalFileResult` استفاده کنید نه `VirtualFileResult`
> - اگر می‌خواهید فایل دانلود شود از `application/octet-stream` استفاده کنید
> - اسم فایل ارسالی را با هدر `Content-Disposition` کنترل کنید

[[10-00-فهرست-بخش|بازگشت به فهرست بخش]]
