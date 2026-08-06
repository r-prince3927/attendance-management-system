from django.shortcuts import render, redirect
from .models import Student, Teacher, AdminUser, Attendance


def home(request):
    return render(request, "home.html")


def signup(request):

    role = request.GET.get("role")

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        if role == "student":

            registration_number = request.POST.get("registration_number")
            email = request.POST.get("email")
            mobile = request.POST.get("mobile")

            Student.objects.create(
                username=username,
                registration_number=registration_number,
                email=email,
                mobile=mobile,
                password=password
            )

        elif role == "teacher":

            email = request.POST.get("email")

            Teacher.objects.create(
                username=username,
                email=email,
                password=password
            )

        elif role == "admin":

            AdminUser.objects.create(
                username=username,
                password=password
            )

        return redirect("login")

    return render(request, "signup.html", {"role": role})


def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        admin = AdminUser.objects.filter(username=username, password=password).first()
        if admin:
            request.session["admin_id"] = admin.id
            return redirect("admin_dashboard")

        teacher = Teacher.objects.filter(username=username, password=password).first()
        if teacher:
            request.session["teacher_id"] = teacher.id
            return redirect("teacher_dashboard")

        student = Student.objects.filter(username=username, password=password).first()
        if student:
            request.session["student_id"] = student.id
            return redirect("student_dashboard")

    return render(request, "login.html")


def teacher_dashboard(request):

    teacher_id = request.session.get("teacher_id")
    teacher = Teacher.objects.get(id=teacher_id)

    students = Student.objects.all()

    if request.method == "POST":

        student_id = request.POST.get("student_id")
        status = request.POST.get("status")

        student = Student.objects.get(id=student_id)

        Attendance.objects.create(
            student=student,
            teacher=teacher,
            status=status
        )

    return render(request, "teacher.html", {"students": students})


def student_dashboard(request):

    student_id = request.session.get("student_id")
    student = Student.objects.get(id=student_id)

    present = Attendance.objects.filter(student=student, status="Present").count()
    absent = Attendance.objects.filter(student=student, status="Absent").count()

    return render(request, "student.html", {
        "present": present,
        "absent": absent
    })


def admin_dashboard(request):

    students = Student.objects.all()
    teachers = Teacher.objects.all()

    return render(request, "admin_dashboard.html", {
        "students": students,
        "teachers": teachers
    })


def delete_student(request, student_id):

    student = Student.objects.get(id=student_id)
    student.delete()

    return redirect("admin_dashboard")


def delete_teacher(request, teacher_id):

    teacher = Teacher.objects.get(id=teacher_id)
    teacher.delete()

    return redirect("admin_dashboard")


def logout_view(request):

    request.session.clear()

    return redirect("login")