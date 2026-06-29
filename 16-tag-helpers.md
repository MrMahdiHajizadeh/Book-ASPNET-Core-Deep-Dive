# ۱۶. Tag Helpers

ویژگی‌های سمت سرور روی HTML که خودکار محتوا تولید می‌کنند.

```cshtml
<a asp-controller="Home" asp-action="Index">Home</a>
<form asp-action="Create" method="post">...</form>
<input asp-for="Name" class="form-control" />
<select asp-for="DeptId" asp-items="Model.Departments"></select>
<span asp-validation-for="Name" class="text-danger"></span>
<div asp-validation-summary="All"></div>
<script asp-append-version="true" src="~/js/site.js"></script>
<partial name="_Card" model="item" />
<vc:employee-list dept-id="1" />
```

## مزایا
- **IntelliSense:** کامل در VS
- **Type-safe:** خطاها در کامپایل
- **کد کمتر:** HTML خودکار تولید می‌شود

## Key Points
- فقط در .cshtml کار می‌کنند
- `asp-append-version` = cache busting خودکار
- `asp-for` = id + name + validation attributes
