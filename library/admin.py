from django.contrib import admin
from .models import Book, Student, IssueBook


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'isbn', 'quantity')
    search_fields = ('title', 'author', 'isbn')


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'roll_number', 'student_class')
    search_fields = ('name', 'roll_number')
    list_filter = ('student_class',)


@admin.register(IssueBook)
class IssueBookAdmin(admin.ModelAdmin):
    list_display = (
        'student', 'book', 'issue_date',
        'due_date', 'return_date',
        'late_days', 'fine', 'status'
    )

    search_fields = ('student__name', 'book__title')
    list_filter = ('issue_date', 'due_date', 'return_date')
    readonly_fields = ('late_days', 'fine', 'status')


admin.site.site_header = "Library Management System"
admin.site.site_title = "Library Admin"
admin.site.index_title = "Library Dashboard"