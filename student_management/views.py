from django.shortcuts import render
from django.db.models import Sum
from students.models import Student
from attendance.models import Attendance
from fees.models import FeeRecord


def dashboard(request):
    students = Student.objects.count()
    attendance_total = Attendance.objects.count()
    present = Attendance.objects.filter(status='Present').count()
    absent = Attendance.objects.filter(status='Absent').count()

    total_fees = FeeRecord.objects.aggregate(total=Sum('total_amount'))['total'] or 0
    collected = FeeRecord.objects.aggregate(total=Sum('amount_paid'))['total'] or 0
    pending = total_fees - collected

    context = {
        'students': students,
        'attendance_total': attendance_total,
        'present': present,
        'absent': absent,
        'total_fees': total_fees,
        'collected': collected,
        'pending': pending,
    }

    return render(request, 'dashboard.html', context)
