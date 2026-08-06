from django.db import models


class Student(models.Model):
    username = models.CharField(max_length=100)
    registration_number = models.CharField(max_length=50)
    email = models.EmailField()
    mobile = models.CharField(max_length=15)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username


class Teacher(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField(default="")
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username


class AdminUser(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username


class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)

    status = models.CharField(
        max_length=10,
        choices=[
            ("Present", "Present"),
            ("Absent", "Absent")
        ]
    )