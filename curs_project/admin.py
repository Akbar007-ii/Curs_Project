from django.contrib import admin
from .models import (UserProfile,Course,Category,SolveAssignment,SubCategory,Cart,CartItem,Favorite,FavoriteItem,Lesson,Assignment,Question,Exam,
                     Variants,Certificate,Review)
from modeltranslation.admin import TranslationAdmin

@admin.register(Category,SubCategory)
class AllAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1

class AssignmentInline(admin.TabularInline):
    model = Assignment
    extra = 1

class CourseAdmin(admin.ModelAdmin):
    inlines = [LessonInline,AssignmentInline]

class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1

class ExamAdmin(admin.ModelAdmin):
    inlines = [QuestionInline]

admin.site.register(UserProfile)
admin.site.register(Course,CourseAdmin)
admin.site.register(Exam,ExamAdmin)
admin.site.register(Assignment)
admin.site.register(SolveAssignment)
admin.site.register(Variants)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Favorite)
admin.site.register(FavoriteItem)
admin.site.register(Certificate)
admin.site.register(Review)



