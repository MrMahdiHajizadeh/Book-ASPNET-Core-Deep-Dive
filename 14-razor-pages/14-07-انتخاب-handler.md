---
tags:
  - pagehandler
  - selection
  - razor_pages
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ انتخاب PageHandler
> PageHandlerها بر اساس HTTP Verb و Handler Name انتخاب می‌شوند. این امکان را می‌دهد چندین Handler برای یک Verb در یک PageModel داشته باشیم.

# انتخاب PageHandler

## نام‌گذاری بر اساس Convention

PageHandlerها از الگوی `On{Verb}{HandlerName}` پیروی می‌کنند:

```csharp
public class EditModel : PageModel
{
    // HTTP GET
    public void OnGet() { }
    
    // HTTP POST
    public void OnPost() { }
    
    // HTTP POST با Handler Name
    public void OnPostSave() { }
    public void OnPostDelete() { }
}
```

## تمایز با HTTP Verb + URL

ترکیب URL (Route Template) و HTTP Verb مشخص می‌کند کدام Handler اجرا شود:

```txt
GET  /Employees/Edit/1  → OnGet()
POST /Employees/Edit/1  → OnPost()
```

## تمایز Handlerهای مشابه با Handler Name

برای POSTهای مختلف از Handler Name استفاده می‌شود:

```html
<form method="post" asp-page-handler="save">
    <button type="submit">Save</button>
</form>

<form method="post" asp-page-handler="delete">
    <button type="submit">Delete</button>
</form>
```

## ارسال Handler Name از طریق Query String

```txt
GET /Employees/Index?handler=test → OnGetTest()
```

## تعریف Handler Name در Route

می‌توان Handler Name را به عنوان پارامتر مسیر تعریف کرد:

```cshtml
@page "{handler?}"
```

[[14-00-فهرست-بخش|بازگشت به فهرست بخش]]

> [!tip]+ تشبیه
> انتخاب Handler مانند مراجعه به یک بانک است: به یک آدرس می‌روید (URL)، اما بسته به اینکه می‌خواهید واریز کنید یا برداشت (HTTP Verb)، به باجه مربوطه (Handler) هدایت می‌شوید.

> [!warning]+ اشتباهات رایج
> - تعریف دو Handler با یک Verb و بدون Handler Name
> - فراموش کردن `On` در ابتدای نام Handler
> - استفاده از نام Handler نامعتبر در فرم
