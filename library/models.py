from django.db import models
from django.utils import timezone


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=20, unique=True)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.title


class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=30, unique=True)
    student_class = models.CharField(max_length=30)

    def __str__(self):
        return self.name


class IssueBook(models.Model):
    book = models.ForeignKey(Book, on_delete=models.PROTECT)
    student = models.ForeignKey(Student, on_delete=models.PROTECT)
    issue_date = models.DateField(auto_now_add=True)
    due_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)

    @property
    def late_days(self):
        date = self.return_date or timezone.localdate()
        return max(0, (date - self.due_date).days)

    @property
    def fine(self):
        return self.late_days * 5

    @property
    def status(self):
        if self.return_date:
            return "Returned"
        if self.late_days > 0:
            return "Overdue"
        return "Issued"

    def __str__(self):
        return f"{self.student.name} - {self.book.title}"