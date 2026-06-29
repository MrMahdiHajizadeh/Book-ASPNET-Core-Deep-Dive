---
tags:
  - javascript
  - partial_view
  - تعاملی
  - ajax
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ ترکیب Partial View و JavaScript
> با ترکیب Partial View و JavaScript می‌توان بدون رفرش کامل صفحه، تنها بخشی از آن را به‌روزرسانی کرد و تجربه کاربری بهتری ارائه داد.

# ترکیب Partial View و JavaScript برای تعاملی بودن

## معماری کار

به جای ارسال کل فرم به سرور و رندر مجدد کل صفحه، یک درخواست AJAX به یک Action Method فرستاده می‌شود که فقط یک Partial View را برمی‌گرداند. JavaScript این HTML را دریافت کرده و در محل مشخصی قرار می‌دهد.

```javascript
async function searchDepartments(filter) {
    const response = await fetch(`/Department/Search?filter=${filter}`);
    const html = await response.text();
    document.getElementById("departmentList").innerHTML = html;
}
```

```csharp
public IActionResult Search(string filter)
{
    var departments = _repo.GetDepartments(filter);
    return PartialView("_DepartmentList", departments);
}
```

## مزایا

- **رفرش ناقص صفحه**: فقط بخش مورد نظر به‌روزرسانی می‌شود
- **کاهش ترافیک**: حجم پاسخ بسیار کمتر از یک صفحه کامل است
- **تجربه کاربری بهتر**: ناپیوستگی کمتری احساس می‌شود

```cshtml
@* فرم جستجو *@
<input type="text" id="searchFilter" />
<button onclick="searchDepartments(document.getElementById('searchFilter').value)">
    Search
</button>

<div id="departmentList">
    @await Html.PartialAsync("_DepartmentList", Model.Departments)
</div>
```

[[13-00-فهرست-بخش|بازگشت به فهرست بخش]]

> [!tip]+ تشبیه
> این روش مانند تعویض روکش مبل بدون جابجا کردن کل مبل است. فقط بخشی که نیاز به تغییر دارد تعویض می‌شود.

> [!warning]+ اشتباهات رایج
> - فراموش نکردن مدیریت خطا در JavaScript (try/catch)
> - عدم بروزرسانی Event Handlerهای متصل به المان‌های جدید
> - ارسال درخواست‌های همزمان زیاد بدون مدیریت
