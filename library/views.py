from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum
from django.utils import timezone
from .models import Book, Student, IssueBook

@staff_member_required
def home(request):
    books = Book.objects.all()
    students = Student.objects.count()

    active_issues = IssueBook.objects.filter(
        return_date__isnull=True
    )

    issued = active_issues.count()

    total_books = books.aggregate(
        total=Sum('quantity')
    )['total'] or 0

    overdue = active_issues.filter(
        due_date__lt=timezone.localdate()
    ).count()

    total_fine = sum(
        issue.fine for issue in IssueBook.objects.all()
    )

    context = {
        'books': books,
        'total_books': total_books,
        'total_students': students,
        'issued_books': issued,
        'available_books': total_books - issued,
        'overdue_books': overdue,
        'total_fine': total_fine,
    }

    return render(request, 'home.html', context)