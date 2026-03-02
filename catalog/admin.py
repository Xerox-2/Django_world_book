from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Author, Book, Genre, Language, Status, BookInstance

#admin.site.register(Author)
#admin.site.register(Book)
#admin.site.register(Genre)
#admin.site.register(Language)
#admin.site.register(Status)
#admin.site.register(BookInstance)

#Определения к классу администратор
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'date_of_birth', 'date_of_death')
    fields = [('first_name', 'last_name'), ('date_of_birth', 'date_of_death')]
    pass
# Зарегистрируйте класс admin с соответствующей моделью
admin.site.register(Author, AuthorAdmin)

class BooksInstanceInline(admin.TabularInline):
    model = BookInstance
    extra = 1

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'display_author', 'genre', 'language')
    list_filter = ('genre', 'author')
    inlines = [BooksInstanceInline]

    pass
#Регистрируем классы администратора для экземпляра книги
@admin.register(BookInstance)
class BookInstanceAdmin(admin.ModelAdmin):
 list_display = ('book', 'status', 'borrower', 'due_back', 'id')
 list_filter = ('status', 'due_back')
 fieldsets = (
    (None, {
        'fields': ('book', 'imprint', 'inv_nom')
    }),
    ('Availability', {
        'fields': ('status', 'due_back', 'borrower')
    }),
 )
