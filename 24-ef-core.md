# ۲۴. Entity Framework Core

## چرا EF Core؟
ADO.NET خام نیاز به Connection, Command, Reader, Parameter, Mapping دستی دارد. EF Core با LINQ کوئری می‌نویسد و Mapping خودکار است.

```csharp
// ADO.NET — ۲۰+ خط کد تکراری
// EF Core — ۲ خط:
var emp = await _context.Employees
    .Include(e => e.Department)
    .FirstOrDefaultAsync(e => e.Id == id);
```

## Setup
```csharp
// ۱. نصب NuGet: Microsoft.EntityFrameworkCore.SqlServer + Tools
// ۲. DbContext
public class AppDbContext : DbContext {
    public DbSet<Employee> Employees { get; set; }
    public DbSet<Department> Departments { get; set; }
}
// ۳. Connection String در appsettings.json
// ۴. ثبت
builder.Services.AddDbContext<AppDbContext>(o =>
    o.UseSqlServer(builder.Configuration.GetConnectionString("Default")));
// ۵. Migration
// Add-Migration InitialCreate → Update-Database
```

## LINQ Queries
```csharp
db.Employees.Where(e => e.Salary > 50000).ToListAsync();
db.Employees.Include(e => e.Department).FirstOrDefaultAsync(e => e.Id == id);
db.Entry(emp).Reference(e => e.Department).LoadAsync(); // Explicit Loading
```

## Repository Pattern
```csharp
public class DeptRepository : IDeptRepository {
    private readonly AppDbContext _db;
    public DeptRepository(AppDbContext db) => _db = db;
    public async Task<List<Department>> GetAll() => await _db.Departments.ToListAsync();
}
```

## Key Points
- N+1 problem: از `.Include()` استفاده کنید
- `AsNoTracking()` برای کوئری‌های فقط خواندنی
- Migrations = blueprint تاریخچه دیتابیس
