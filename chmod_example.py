import os

# اسم الملف اللي نغير صلاحياته
filename = "example.txt"

# إنشاء ملف للتجربة
with open(filename, "w") as f:
    f.write("Test file for chmod example")

# تغيير الصلاحيات إلى rwxrwxr-x (775)
os.chmod(filename, 0o775)

print(f"Permissions for {filename} changed to rwxrwxr-x (775)")
