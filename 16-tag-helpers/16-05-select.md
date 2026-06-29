---
tags:
  - select
  - options
  - tag_helpers
  - dropdown
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ تولید Option با Tag Helpers
> Tag Helper `asp-items` در کنار `asp-for` برای select، تولید خودکار optionها را امکان‌پذیر می‌کند.

# تولید Option با Tag Helpers

## Select با asp-for و asp-items

```cshtml
<select asp-for="Employee.DepartmentId" 
        asp-items="@(new SelectList(Model.Departments, "Id", "Name"))"
        class="form-control">
    <option value="">Please Select</option>
</select>
```

## استفاده از SelectList با شرط Selected

برای مواقعی که می‌خواهید یک گزینه به صورت پیش‌فرض انتخاب شود:

```csharp
// در PageModel
public IEnumerable<SelectListItem> DepartmentOptions =>
    Model.Departments.Select(d => new SelectListItem
    {
        Text = d.Name,
        Value = d.Id.ToString(),
        Selected = (ViewData["Action"]?.ToString() == "Edit" 
                    && d.Id == Model.Employee?.DepartmentId)
    });
```

```cshtml
<select asp-for="Employee.DepartmentId" 
        asp-items="@Model.DepartmentOptions"
        class="form-control">
    <option value="">Please Select</option>
</select>
```

## روش مستقیم با LINQ در View

```cshtml
<select asp-for="Employee.DepartmentId" class="form-control">
    <option value="">Select Department</option>
    @if (Model.Departments != null)
    {
        @foreach (var dept in Model.Departments)
        {
            var isSelected = (ViewData["Action"]?.ToString() == "Edit" 
                && dept.Id == Model.Employee?.DepartmentId);
            <option value="@dept.Id" selected="@isSelected">@dept.Name</option>
        }
    }
</select>
```

## نکته: اولویت محتوای دستی

اگر هم option دستی و هم `asp-items` داشته باشید، optionهای دستی در اولویت هستند و optionهای تولید شده توسط `asp-items` بعد از آنها اضافه می‌شوند.

[[16-00-فهرست-بخش|بازگشت به فهرست بخش]]

> [!tip]+ تشبیه
> `asp-items` مانند یک منوی رستوران است که توسط سرآشپز (Server) تهیه شده. به جای تایپ دستی هر گزینه، منو (لیست) را به مشتری (کاربر) نشان می‌دهید.

> [!warning]+ اشتباهات رایج
> - عدم تطابق نوع `Value` (مثلاً int به string تبدیل نشده)
> - فراموش کردن گزینه پیش‌فرض "Please Select"
> - استفاده نکردن از null check برای لیست Departments
