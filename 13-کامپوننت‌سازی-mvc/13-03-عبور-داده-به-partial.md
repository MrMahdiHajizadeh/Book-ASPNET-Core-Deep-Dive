---
tags:
  - partial_view
  - model
  - viewdata
  - mvc
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ عبور داده به Partial View
> برای Dynamic کردن Partial View باید داده‌ها را از View والد به آن ارسال کنیم. این کار از طریق Model، ViewData یا ViewBag انجام می‌شود.

# عبور داده به Partial View

## Partial View با Strongly Typed Model

```cshtml
@* _DepartmentDetail.cshtml *@
@model Department

@if (Model != null)
{
    <form method="post">
        <input type="hidden" name="Id" value="@Model.Id" />
        <div>
            <label>Name:</label>
            <input type="text" name="Name" value="@Model.Name" />
        </div>
        <div>
            <label>Description:</label>
            <input type="text" name="Description" value="@Model.Description" />
        </div>
        <button type="submit">Save</button>
    </form>
}
```

## استفاده با Model

```cshtml
@* ارسال Model از View والد *@
@await Html.PartialAsync("_DepartmentDetail", Model)
```

## استفاده از ViewData/ViewBag برای اطلاعات اضافی

می‌توان از ViewData برای ارسال اطلاعات اضافی مانند نوع عملیات (Create/Edit) استفاده کرد:

```cshtml
@* تنظیم ViewData در View والد *@
@{
    ViewData["Action"] = "Edit";
}
@await Html.PartialAsync("_DepartmentDetail", Model)
```

```cshtml
@* استفاده در Partial View *@
@if (ViewData["Action"]?.ToString() == "Edit")
{
    <input type="hidden" name="Id" value="@Model.Id" />
}
```

## تودرتو کردن Partial Viewها

می‌توان Partial View را درون Partial View دیگری استفاده کرد. این کار برای تفکیک بیشتر مؤلفه‌ها مفید است.

[[13-00-فهرست-بخش|بازگشت به فهرست بخش]]

> [!tip]+ تشبیه
> عبور داده به Partial View مانند سفارش پیتزا با تاپینگ‌های دلخواه است. View والد مواد اولیه (داده) را مشخص می‌کند و Partial View نتیجه نهایی را تحویل می‌دهد.

> [!warning]+ اشتباهات رایج
> - فراموش کردن `await` هنگام فراخوانی Partial View
> - عدم تطابق نوع Model ارسالی با نوع تعریف شده در Partial View
> - استفاده از ViewData برای داده‌هایی که باید strongly typed باشند
