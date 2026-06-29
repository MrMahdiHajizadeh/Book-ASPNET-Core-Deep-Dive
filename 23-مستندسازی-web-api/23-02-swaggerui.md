---
tags:
  - schemas
  - swagger_ui
  - testing
  - try_it_out
  - visualization
  - webapi
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ چرا این مهم است؟
> Swagger UI یک رابط تعاملی برای تست API است که کار تیم‌های فرانت‌اند و Backend را بسیار ساده می‌کند.


---

Swagger UI یک صفحه وب است که مستندات API را به صورت تعاملی نمایش می‌دهد.


بعد از اجرای برنامه، به آدرس زیر بروید:

```
https://localhost:5001/swagger
```


| بخش | توضیح |
|-----|-------|
| **لیست Controllerها** | هر Controller یک گروه مجزا |
| **Endpointها** | Method (GET/POST) + Path |
| **Try it out** | دکمه تست — درخواست واقعی ارسال می‌کند |
| **Request Body** | نمونه JSON برای ارسال |
| **Response** | Status Code + بدنه پاسخ |
| **Schemas** | تعریف اشیاء (Employee, Department) |


Controller شما:


```csharp
[Route("api/[controller]")]
[ApiController]
public class EmployeesController : ControllerBase
{
    [HttpGet]
    public IActionResult GetAll() => Ok(new[] { new Employee() });
}
```


در Swagger UI به صورت زیر نمایش می‌یابد:

```
GET /api/Employees
  ▶ Parameters: (none)
  ▶ Responses:
      200 → Employee[]
```


با کلیک روی **Try it out** می‌توانید:
- پارامترها را وارد کنید
- دکمه **Execute** را بزنید
- Response واقعی را با Status Code و Headers ببینید

[[23-03-جزئیات|درس بعد: جزئیات]]

---

> [!tip]+ تشبیه
> Swagger UI مثل یک مرکز تست خودرو است — می‌توانید قبل از استفاده واقعی، همه چیز را امتحان کنید.

> [!warning]+ نکات مهم
> - فعال بودن Swagger UI در Production اطلاعات داخلی API را افشا می‌کند
> - تست نکردن همه سناریوها (موفقیت، خطا، اعتبارسنجی) با Try It Out
> - عدم توجه به Schemas و مستندات تولیدشده خودکار


