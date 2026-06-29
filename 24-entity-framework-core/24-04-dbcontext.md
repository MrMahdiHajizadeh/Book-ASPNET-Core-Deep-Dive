---
tags:
  - dbcontext
  - dbset
  - efcore
  - fluentapi
  - mapping
cssclasses:
  - rtl
dir: rtl
---

> [!abstract]+ چرا این مهم است؟
> DbContext نقطه مرکزی تعامل با دیتابیس است — درک درست آن از بروز مشکلات Performance و حافظه جلوگیری می‌کند.

`DbContext` کلاس اصلی EF Core است. هر کدام از جداول دیتابیس به صورت `DbSet<Entity>` در DbContext تعریف می‌شوند.


```csharp
public class AppDbContext : DbContext
{
    public AppDbContext(DbContextOptions<AppDbContext> options)
        : base(options) { }

    public DbSet<Department> Departments { get; set; }
    public DbSet<Employee> Employees { get; set; }

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        // تنظیم روابط و محدودیت‌ها با Fluent API
        modelBuilder.Entity<Employee>(entity =>
        {
            entity.ToTable("Employees");
            entity.HasKey(e => e.Id);
            entity.Property(e => e.Name).HasMaxLength(100).IsRequired();
            entity.Property(e => e.Salary).HasColumnType("decimal(18,2)");

            // رابطه: هر کارمند به یک دپارتمان تعلق دارد
            entity.HasOne(e => e.Department)
                  .WithMany(d => d.Employees)
                  .HasForeignKey(e => e.DepartmentId);
        });
    }
}
```


- `DbSet<T>` نماینده یک جدول در دیتابیس است
- `OnModelCreating` جایی است که تنظیمات Fluent API انجام می‌شود
- Data Annotations روی Entityها جایگزین ساده‌تری هستند اما Fluent API قدرتمندتر است
- `DbContextOptions` از طریق DI تزریق می‌شود و Connection String را حمل می‌کند


```csharp
[Table("Employees")]
public class Employee
{
    [Key]
    public int Id { get; set; }

    [Required, MaxLength(100)]
    public string Name { get; set; }

    [Column(TypeName = "decimal(18,2)")]
    public decimal Salary { get; set; }
}
```


[[24-00-فهرست-بخش|بازگشت به فهرست بخش]]

---

> [!tip]+ تشبیه
> DbContext مثل میز کار شماست با کشوهای مرتبی که هر کدام نماینده یک جدول دیتابیس هستند — همه چیز در دسترس و سازماندهی شده.

> [!warning]+ نکات مهم
> - DbContext به صورت Scoped ثبت می‌شود — هر درخواست یک نمونه جدید دریافت می‌کند
> - فراموش کردن `SaveChangesAsync()` — تغییرات در دیتابیس ذخیره نمی‌شوند
> - DbContext Thread-Safe نیست — هرگز از یک نمونه در چند Thread استفاده نکنید

[[تمرینات/تمرینات-بخش-بیست-و-چهارم|رفتن به تمرینات این بخش]]


