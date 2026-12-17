from django.db import models


class FeeRecord(models.Model):
    student = models.ForeignKey('students.Student', on_delete=models.CASCADE)
    fee_type = models.CharField(max_length=100, default='Tuition Fee')
    academic_year = models.CharField(max_length=20, default='2026-2027')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    due_date = models.DateField(null=True, blank=True)

    @property
    def balance(self):
        return self.total_amount - self.amount_paid

    @property
    def status(self):
        if self.amount_paid >= self.total_amount:
            return 'Paid'
        if self.amount_paid > 0:
            return 'Partially Paid'
        return 'Pending'

    def __str__(self):
        return f"{self.student.student_name} - {self.fee_type}"
