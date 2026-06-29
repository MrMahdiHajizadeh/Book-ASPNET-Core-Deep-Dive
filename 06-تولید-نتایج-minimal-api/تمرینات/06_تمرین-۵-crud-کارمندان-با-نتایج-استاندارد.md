---
tags:
  - تمرین
  - crud
  - minimal_api
  - استانداردسازی
cssclasses:
  - rtl
dir: rtl
---

# تمرین ۵ — پیاده‌سازی CRUD Employees با نتایج استاندارد


---

## هدف

پیاده‌سازی یک CRUD کامل برای مدیریت کارمندان با استفاده از Minimal API و استانداردسازی نتایج با Problem Details.

---

## سناریو

یک API برای مدیریت کارمندان با endpointهای زیر پیاده‌سازی کنید. همه خطاها باید با فرمت Problem Details برگردند.

## موجودیت


```csharp
public record Employee(int Id, string Name, string Position, decimal Salary);
```


## Endpointهای مورد نیاز

| متد | مسیر | توضیح |
|-----|------|-------|
| GET | `/employees` | لیست همه کارمندان |
| GET | `/employees/{id}` | دریافت یک کارمند با Id |
| POST | `/employees` | ایجاد کارمند جدید |
| PUT | `/employees/{id}` | به‌روزرسانی کارمند |
| DELETE | `/employees/{id}` | حذف کارمند |

## الزامات

1. **GET /employees**: اگر لیست خالی بود، آرایه خالی (نه null) برگردانید
2. **GET /employees/{id}**: اگر id ≤ 0 باشد، 400 Bad Request با Problem Details برگردانید. اگر کارمند پیدا نشد، 404 NotFound با Problem Details.
3. **POST /employees**: validation انجام دهید (Name نباید خالی باشد، Salary باید مثبت باشد). در صورت خطا از `Results.ValidationProblem` استفاده کنید. در صورت موفقیت 201 Created.
4. **PUT /employees/{id}**: اگر کارمند وجود نداشت، 404 برگردانید.
5. **DELETE /employees/{id}**: در صورت موفقیت 204 NoContent برگردانید.

## راهنمایی

- از یک repository ساده درون حافظه (List) استفاده کنید
- Idها به صورت خودکار افزایش یابند
- از `TypedResults` استفاده کنید
- تمام خطاها را با `Results.Problem` یا `Results.ValidationProblem` برگردانید

---

## خروجی نمونه (POST با خطای اعتبارسنجی)


```json
{
  "type": "https://tools.ietf.org/html/rfc7231#section-6.5.1",
  "title": "One or more validation errors occurred.",
  "status": 400,
  "errors": {
    "Name": ["Name is required"],
    "Salary": ["Salary must be greater than 0"]
  }
}
```


---

## مفاهیم مرتبط

- [[06-01-انواع-بازگشتی|انواع بازگشتی]]
- [[06-02-iresult-و-typedresults|IResult و TypedResults]]
- [[06-04-استانداردسازی-نتایج-api|استانداردسازی نتایج API]]
