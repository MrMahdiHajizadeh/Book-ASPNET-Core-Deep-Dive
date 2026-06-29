import re
import os
import glob

base_path = r"D:\C# .net\Udemy.ASP.NET.Core.Deep-Dive.in.NET.9_p30download.com\ASPNET-Core-Deep-Dive-Book"

files = [
    "README.md",
    "09-کنترلرهای-mvc-مدل-بایندینگ/09-00-فهرست-بخش.md",
    "09-کنترلرهای-mvc-مدل-بایندینگ/09-01-بایند-به-فیلدهای-فرم.md",
    "09-کنترلرهای-mvc-مدل-بایندینگ/09-02-انواع-پیچیده.md",
    "09-کنترلرهای-mvc-مدل-بایندینگ/09-03-اولویت-منابع.md",
    "09-کنترلرهای-mvc-مدل-بایندینگ/09-04-منبع-گمشده.md",
    "09-کنترلرهای-mvc-مدل-بایندینگ/09-05-input-formatter.md",
    "09-کنترلرهای-mvc-مدل-بایندینگ/09-06-model-state.md",
    "10-کنترلرهای-mvc-تولید-نتایج/10-00-فهرست-بخش.md",
    "10-کنترلرهای-mvc-تولید-نتایج/10-01-تفاوت-با-minimal-api.md",
    "10-کنترلرهای-mvc-تولید-نتایج/10-02-content-result.md",
    "10-کنترلرهای-mvc-تولید-نتایج/10-03-json-result.md",
    "10-کنترلرهای-mvc-تولید-نتایج/10-04-file-result.md",
    "10-کنترلرهای-mvc-تولید-نتایج/10-05-redirect-result.md",
    "10-کنترلرهای-mvc-تولید-نتایج/تمرینات/10_تمرین-۶-crud-ui-دپارتمان‌ها.md",
    "11-mvc-razor-views/11-00-فهرست-بخش.md",
    "11-mvc-razor-views/11-01-الگوی-mvc.md",
    "11-mvc-razor-views/11-02-نمایه-razor.md",
    "11-mvc-razor-views/11-03-عبور-مدل-و-عبارت-ضمنی.md",
    "11-mvc-razor-views/11-04-عبارت-صریح.md",
    "11-mvc-razor-views/11-05-بلوک-کد.md",
    "11-mvc-razor-views/11-06-ساختار-شرطی.md",
    "11-mvc-razor-views/11-07-ساختار-تکراری.md",
    "11-mvc-razor-views/11-08-viewdata-و-viewbag.md",
    "11-mvc-razor-views/11-09-لیترال-razor.md",
    "12-mvc-layout-views/12-00-فهرست-بخش.md",
    "12-mvc-layout-views/12-01-نمایه-layout.md",
    "12-mvc-layout-views/12-02-چندین-layout.md",
    "12-mvc-layout-views/12-03-viewstart.md",
    "12-mvc-layout-views/12-04-viewimports.md",
    "12-mvc-layout-views/12-05-ارتباط-با-layout.md",
    "12-mvc-layout-views/12-06-بخش‌ها.md",
    "13-کامپوننت‌سازی-mvc/13-00-فهرست-بخش.md",
    "13-کامپوننت‌سازی-mvc/13-01-تئوری-کامپوننت‌سازی.md",
    "13-کامپوننت‌سازی-mvc/13-02-کامپوننت-با-partial-view.md",
    "13-کامپوننت‌سازی-mvc/13-03-عبور-داده-به-partial.md",
    "13-کامپوننت‌سازی-mvc/13-04-ترکیب-partial-و-javascript.md",
    "13-کامپوننت‌سازی-mvc/13-05-viewcomponent-قسمت‌ها.md",
    "13-کامپوننت‌سازی-mvc/13-06-viewcomponent-پارامتر.md",
    "13-کامپوننت‌سازی-mvc/13-07-مقایسه-viewcomponent-و-partial.md",
    "14-razor-pages/14-00-فهرست-بخش.md",
    "14-razor-pages/14-01-چرا-razor-pages.md",
    "14-razor-pages/14-02-اولین-برنامه.md",
    "14-razor-pages/14-03-چگونگی-کار.md",
    "14-razor-pages/14-04-الگوهای-مسیر.md",
    "14-razor-pages/14-05-سفارشی‌سازی-مسیر.md",
    "14-razor-pages/14-06-پارامترهای-مسیر.md",
    "14-razor-pages/14-07-انتخاب-handler.md",
    "14-razor-pages/14-08-handler-ضمنی.md",
    "14-razor-pages/14-09-مدل-بایندینگ.md",
    "14-razor-pages/14-10-اعتبارسنجی.md",
    "14-razor-pages/14-11-تولید-نتایج.md",
    "14-razor-pages/14-12-layout-و-section.md",
    "14-razor-pages/14-13-partial-و-viewcomponent.md",
    "14-razor-pages/14-14-مقایسه-mvc-و-razor.md",
    "15-پروژه-مدیریت-کارمندان/15-00-فهرست-بخش.md",
    "15-پروژه-مدیریت-کارمندان/15-01-شروع-پروژه.md",
    "15-پروژه-مدیریت-کارمندان/15-02-کلاس‌های-به‌روز.md",
    "15-پروژه-مدیریت-کارمندان/15-03-لیست-کارمندان.md",
    "15-پروژه-مدیریت-کارمندان/15-04-کامپوننت‌سازی.md",
    "15-پروژه-مدیریت-کارمندان/15-05-تعامل.md",
    "15-پروژه-مدیریت-کارمندان/15-06-صفحه-کارمندان-دپارتمان.md",
    "15-پروژه-مدیریت-کارمندان/15-07-ایجاد-کارمند.md",
    "15-پروژه-مدیریت-کارمندان/15-08-صفحه-خطا.md",
    "15-پروژه-مدیریت-کارمندان/15-09-به‌روزرسانی-کارمند.md",
    "15-پروژه-مدیریت-کارمندان/15-10-حذف-کارمند.md",
    "16-tag-helpers/16-00-فهرست-بخش.md",
    "16-tag-helpers/16-01-معرفی.md",
    "16-tag-helpers/16-02-تولید-url.md",
    "16-tag-helpers/16-03-فرم.md",
    "16-tag-helpers/16-04-input.md",
    "16-tag-helpers/16-05-select.md",
    "16-tag-helpers/16-06-اعتبارسنجی-کلاینت.md",
    "16-tag-helpers/16-07-version.md",
    "16-tag-helpers/16-08-جزئی-و-viewcomponent.md",
]

count = 0

for rel_path in files:
    full_path = os.path.join(base_path, rel_path)
    if not os.path.exists(full_path):
        print(f"NOT FOUND: {rel_path}")
        continue

    with open(full_path, 'r', encoding='utf-8') as f:
        content = f.read()

    original = content

    # Step 2: Convert blockquotes to callouts
    content = re.sub(r'^> \*\*چرا این مهم است\?\*\*(.*)$', r'> [!abstract]+ چرا این مهم است؟\1', content, flags=re.MULTILINE)
    content = re.sub(r'^> \*\*🧠 تشبیه:\*\*(.*)$', r'> [!tip]+ تشبیه\1', content, flags=re.MULTILINE)
    content = re.sub(r'^> \*\*🤔 تشبیه:\*\*(.*)$', r'> [!tip]+ تشبیه\1', content, flags=re.MULTILINE)
    content = re.sub(r'^> \*\*⚠️ اشتباهات رایج:\*\*$', r'> [!warning]+ اشتباهات رایج', content, flags=re.MULTILINE)
    content = re.sub(r'^> \*\*⚠️ نکات مهم:\*\*$', r'> [!warning]+ نکات مهم', content, flags=re.MULTILINE)

    if content != original:
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  Callouts fixed: {rel_path}")
    
    count += 1

print(f"\nProcessed {count} files for callout conversion")
