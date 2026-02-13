from rest_framework import serializers
from .models import (UserProfile,Course,Category,SolveAssignment,SubCategory,Cart,CartItem,
                     Favorite,FavoriteItem,Lesson,Assignment,Question,Exam,
                     Variants,Certificate,Review)

class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id','username']



class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['category_name']

class SubCategorySerializers(serializers.ModelSerializer):
    category = CategorySerializers()
    class Meta:
        model = SubCategory
        fields = ['id','sub_category','category']



class LessonSerializers(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['id','lesson_name','video','video_url']

class AssignmentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = '__all__'

class SolveAssignmentSerializers(serializers.ModelSerializer):
    class Meta:
        model = SolveAssignment
        fields = '__all__'

class VariantsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Variants
        fields = ['id','variants','variants_text']

class QuestionSerializers(serializers.ModelSerializer):
    variants_question = VariantsSerializers(many=True)
    class Meta:
        model = Question
        fields = ['id','title','variants_question']

class CourseSimpleSerializers(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['course_name']

class ExamListSerializers(serializers.ModelSerializer):
    course = CourseSimpleSerializers()
    class Meta:
        model = Exam
        fields = ['id','title','passing_score','duration','course']

class ExamDetailSerializers(serializers.ModelSerializer):
    course = CourseSimpleSerializers()
    exam_question = QuestionSerializers(read_only=True,many=True)
    class Meta:
        model = Exam
        fields = ['id','course','title','passing_score','duration','exam_question']



class ReviewSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id','student','comment','rating']

class CartSerializers(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = '__all__'

class CartItemSerializers(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = '__all__'

class FavoriteSerializers(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'

class FavoriteItemSerializers(serializers.ModelSerializer):
    class Meta:
        model = FavoriteItem
        fields = '__all__'

class CertificateSerializers(serializers.ModelSerializer):
    class Meta:
        model = Certificate
        fields = '__all__'

class CourseListSerializers(serializers.ModelSerializer):
    teacher = UserProfileSerializers()
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()
    class Meta:
        model = Course
        fields = ['id','course_name','teacher','course_image','get_avg_rating','get_count_rating','price']

    def get_avg_rating(self,obj):
        return obj.get_avg_rating()

    def get_count_rating(self,obj):
        return obj.get_count_rating()

class CourseDetailSerializers(serializers.ModelSerializer):
    sub_category = SubCategorySerializers()
    teacher = UserProfileSerializers()
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()
    lesson_course = LessonSerializers(read_only=True,many=True)
    ratings = ReviewSerializers(read_only=True,many=True)
    class Meta:
        model = Course
        fields = ['id','course_name','course_image','get_avg_rating','get_count_rating','description','sub_category','level','lesson_course','price',
                  'teacher','created_at','updated_at','ratings']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_rating(self, obj):
        return obj.get_count_rating()