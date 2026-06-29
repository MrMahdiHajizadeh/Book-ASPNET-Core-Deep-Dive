---
tags:
  - input
  - label
  - tag_helpers
  - model_binding
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ اصلاح Input با Tag Helpers
> Tag Helper `asp-for` می‌تواند به طور خودکار type، name، id، value و ویژگی‌های اعتبارسنجی inputها را تولید کند.

# اصلاح Input با Tag Helpers

## asp-for برای Input

```cshtml
@* قبل: دستی *@
<input type="text" name="Name" value="@Model.Name" id="Name" class="form-control" />

@* بعد: با Tag Helper *@
<input asp-for="Name" class="form-control" />
```

خروجی تولید شده:

```html
<input type="text" name="Name" value="John" id="Name" 
       class="form-control" 
       data-val="true" data-val-required="The Name field is required." />
```

## asp-for برای Label

```cshtml
@* تولید label با for attribute *@
<label asp-for="Name"></label>
@* خروجی: <label for="Name">Name</label> *@
```

## Data Annotation و Tag Helper

Tag Helper از Data Annotation‌های روی Model برای تولید ویژگی‌های HTML استفاده می‌کند:

```csharp
public class Employee
{
    [Required(ErrorMessage = "Name is required")]
    [StringLength(100)]
    public string Name { get; set; }
    
    [EmailAddress]
    public string Email { get; set; }
    
    [HiddenInput]
    public int Id { get; set; }
}
```

```cshtml
@* به صورت خودکار type="email" تولید می‌شود *@
<input asp-for="Email" />

@* به صورت خودکار type="hidden" تولید می‌شود *@
<input asp-for="Id" />
```

## مزایا

- تولید خودکار `name` و `id` بر اساس Property
- تشخیص نوع (`string` → text, `int` → number, `EmailAddress` → email)
- اضافه کردن خودکار ویژگی‌های `data-val` برای اعتبارسنجی سمت کلاینت
- پر کردن خودکار `value`

[[16-00-فهرست-بخش|بازگشت به فهرست بخش]]

> [!tip]+ تشبیه
> `asp-for` مانند یک چاپگر هوشمند است: به آن می‌گویید چه Propertyای را می‌خواهید و آن تمام اطلاعات لازم (نام، نوع، مقدار، اعتبارسنجی) را روی برچسب (HTML) چاپ می‌کند.

> [!warning]+ اشتباهات رایج
> - نوشتن دستی `name` و `id` در کنار `asp-for` (دوباره‌کاری)
> - استفاده از `asp-for` برای Propertyهایی که در Model نیستند
