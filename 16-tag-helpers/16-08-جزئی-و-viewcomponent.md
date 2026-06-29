---
tags:
  - partial_view
  - viewcomponent
  - tag_helpers
  - vc
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ بارگذاری Partial View و ViewComponent با Tag Helpers
> Tag Helperهای `<partial>` و `<vc>` جایگزین بهتری برای HTML Helperهای `Html.PartialAsync` و `Component.InvokeAsync` هستند.

# بارگذاری Partial View و ViewComponent با Tag Helpers

## Partial Tag Helper

به جای استفاده از HTML Helper:

```cshtml
@await Html.PartialAsync("_EmployeeDetail", Model.EmployeeVM)
```

می‌توان از Tag Helper استفاده کرد:

```cshtml
<partial name="_EmployeeDetail" model="@Model.EmployeeVM" />
```

### Partial بدون Model

```cshtml
<partial name="_SearchBar" />
```

## ViewComponent Tag Helper

برای ViewComponentها از `vc` به عنوان پیشوند استفاده می‌شود:

```cshtml
@* روش قدیمی: *@
@await Component.InvokeAsync("EmployeeList", new { filter = "Sales" })

@* روش جدید با Tag Helper: *@
<vc:employee-list filter="Sales" />
```

### نکات مهم ViewComponent Tag Helper

1. نام ViewComponent به `kebab-case` نوشته می‌شود: `EmployeeList` → `employee-list`
2. پارامترها نیز به `kebab-case` نوشته می‌شوند: `departmentId` → `department-id`
3. باید اسمبلی پروژه را در `_ViewImports.cshtml` import کنید:

```cshtml
@* برای Razor Pages *@
@addTagHelper *, WebApp

@* همچنین برای MVC در Views/_ViewImports.cshtml *@
@addTagHelper *, WebApp
```

## مثال کامل

```cshtml
@* Partial Tag Helper *@
<partial name="_EmployeeDetail" model="@Model.EmployeeVM" />

@* ViewComponent Tag Helper *@
<vc:employee-list filter="@filter" department-id="@deptId" />
```

## مزایا

- شبیه‌تر به HTML خالص
- خوانایی بیشتر
- تایپ کمتر
- سازگار با ادیتورهای HTML

[[16-00-فهرست-بخش|بازگشت به فهرست بخش]]

> [!tip]+ تشبیه
> Tag Helperهای `<partial>` و `<vc>` مانند قطعات لگو هستند: آنها را در جای مناسب قرار می‌دهید و خانه (صفحه) ساخته می‌شود. برخلاف HTML Helperها که更像 کد C# هستند.

> [!warning]+ اشتباهات رایج
> - عدم import اسمبلی پروژه در `_ViewImports.cshtml`
> - استفاده نکردن از kebab-case برای نام کامپوننت و پارامترها
> - استفاده از `vc` در جایی که `partial` کافی است (ViewComponent برای منطق است)
