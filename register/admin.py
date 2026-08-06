from django.contrib import admin
from .models import Student, Teacher, AdminUser, Attendance

admin.site.register(Student)
admin.site.register(Teacher)
admin.site.register(AdminUser)
admin.site.register(Attendance)