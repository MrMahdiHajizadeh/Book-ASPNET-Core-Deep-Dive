---
tags:
  - ����������
  - crud
  - mvc
  - controller
  - html_������
  - iactionresult
  - ddd;
  - 4CAF50;
cssclasses:
  - rtl
dir: rtl
---

# ���������� �� ��� CRUD UI �������� Departments ���� HTML ������

> **������ ������ ������ ��������** ������ ���������� �������� ������������ Controller�� ������������������ ������ ���������������� �� ���������� ���������� ���� ���� ���� �������������� ���������� ���������� �������������.

**#���������� #crud #mvc #controller #html_������ #iactionresult**

---

## ������

��������������������� ���� CRUD �������� �������� ������������ ����������������������� ���� �������������� ���� MVC Controller �� **�������� Razor View** ��� ������ ���� `ContentResult` ���� HTML ������ �����������������������.

---

## ������������

���� Controller ���� ������ `DepartmentController` ���� Action Method������ ������ ���������� ��������. ������ View���� ���� ���� `Content()` �� HTML strings ������ ������������ (�������� �������� `.cshtml`).

## ��������������



```csharp
public class Department
{
    public int Id { get; set; }
    public string Name { get; set; }
    public string Code { get; set; }
    public int EmployeeCount { get; set; }
}
```



## Action������ �������� ��������

| ������ | �������� | Action | ���������� |
|-----|------|--------|-------|
| GET | `/department` | Index | �������� ������ ����������������������� |
| GET | `/department/details/{id}` | Details | ������������ ���� ���������������� |
| GET | `/department/create` | Create | ������ ���������� (GET) |
| POST | `/department/create` | Create | ���������� ���������������� �������� |
| GET | `/department/edit/{id}` | Edit | ������ ������������ (GET) |
| POST | `/department/edit/{id}` | Edit | ���������� �������������� |
| POST | `/department/delete/{id}` | Delete | ������ ���������������� |

## ��������������

1. **Index**: �������� HTML ���� ����������������� Id, Name, Code, EmployeeCount �� ����������������� Details/Edit/Delete
2. **Details**: ���������� ������������ ���� ���������������� ���� �������� ������������ ���� Index
3. **Create (GET)**: ������ HTML ���� �������������� Name, Code
4. **Create (POST)**: validation (Name �� Code ������������)�� ���� �������� ������ ������ ���� ���� ���������� �������������������� ���� �������� ������������ `RedirectToAction("Index")`
5. **Edit (GET)**: ������ ������������ ���� ����������������� ����������
6. **Edit (POST)**: validation + ���������� + ����������
7. **Delete**: ������ �� Redirect ���� Index
8. **Redirect ������ ���� POST**: ���� PRG Pattern �������������� ��������
9. **������������**: ������������������� ���� inline CSS ���� `<style>` ���� ������ HTML �������������� ��������

## ����������������

- ���� ���� `HttpContext.Items` ���� ���� repository �������� `List<Department>` ���� `Program.cs` ���� `AddSingleton` �������������� ��������
- �������� ���������� HTML ���� string interpolation �������������� ��������
- HTML ������ �������� ������ ������ �������� `return Content(html, "text/html")` ������

## ������������ HTML ����������

�������� Index�� HTML ������ ���� ���� ����������������� ���������� ���������� ��������:



```html
<!DOCTYPE html>
<html>
<head>
    <title>Departments</title>
    <style>
        table { border-collapse: collapse; width: 100%; }
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
        th { background-color: #4CAF50; color: white; }
    </style>
</head>
<body>
    <h1>Department List</h1>
    <a href="/department/create">Create New</a>
    <table>
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Code</th>
            <th>Employees</th>
            <th>Actions</th>
        </tr>
        <tr>
            <td>1</td>
            <td>Engineering</td>
            <td>ENG</td>
            <td>25</td>
            <td>
                <a href="/department/details/1">Details</a> |
                <a href="/department/edit/1">Edit</a> |
                <form method="post" action="/department/delete/1" 
                      style="display:inline">
                    <button type="submit">Delete</button>
                </form>
            </td>
        </tr>
    </table>
</body>
</html>
```



---

## ������������ ����������

- [[10-01-����������-����-minimal-api|���������� MVC ���� Minimal API]]
- [[10-02-content-result|Content Result]]
- [[10-05-redirect-result|Redirect Result]]
- [[09-01-����������-����-��������������-������|���������� ���� �������������� ������]]
- [[09-06-model-state|Model State]]

---

> **���� ����������:** ������ ���������� ������ ���������� ���� �������������� �������� ���� ���������� ������������ ������ ��� ������ ������ ���� ���� ������ ����������������� ���� ������������ ���������� MVC ���� ������������ ������ ��������.

> **������ ���������������� ��������:**
> - ������������ �������� ���������� `Content-Type: text/html` ���� `Content()`
> - ������ �������������� ���� PRG Pattern ��� �������� ���������� �������� ������ �������������
> - ������������ �������� `[HttpPost]` �������� Action������ POST

[[��������������/��������������-������-����|�������� ���� �������������� ������ ������]]


