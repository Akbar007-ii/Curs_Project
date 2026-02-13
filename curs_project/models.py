from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MaxValueValidator,MinValueValidator
from phonenumber_field.modelfields import PhoneNumberField

USER_ROLE = (
('teacher','teacher'),
('student','student')
)

class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(18),MaxValueValidator(70)],default=0)
    phone_number = PhoneNumberField(region='KG',default='+996')
    status = models.CharField(max_length=10,choices=USER_ROLE,default='student')

    def __str__(self):
        return self.username

class Category(models.Model):
    category_name = models.CharField(max_length=36,unique=True)

    def __str__(self):
        return self.category_name

class SubCategory(models.Model):
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    sub_category = models.CharField(max_length=36)

    def __str__(self):
        return self.sub_category


class Course(models.Model):
    course_name = models.CharField(max_length=36)
    course_image = models.ImageField(upload_to='course_image/')
    description = models.TextField(null=True,blank=True)
    sub_category = models.ForeignKey(SubCategory,on_delete=models.CASCADE)
    LEVEL = (
    ('начальный', 'начальный'),
    ('средний', 'средний'),
    ('продвинутый','продвинутый'),
    )
    level = models.CharField(max_length=12,choices=LEVEL)
    price = models.PositiveSmallIntegerField(null=True,blank=True)
    teacher = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)


    def get_avg_rating(self):
        reviews = self.ratings.all()
        if reviews.exists():
            return sum([i.comment for i in reviews]) / reviews.count()

        return 0

    def get_count_rating(self):
        reviews =self.ratings.all()
        if reviews.exists():
            return  reviews.count()
        return 0

    def __str__(self):
        return self.course_name


class Lesson(models.Model):
    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name='lesson_course')
    lesson_name = models.CharField(max_length=32)
    video = models.FileField(upload_to='video_lesson/',null=True,blank=True)
    video_url = models.URLField(null=True,blank=True)
    teacher = models.ForeignKey(UserProfile,on_delete=models.CASCADE)

    def __str__(self):
        return self.lesson_name

class Assignment(models.Model):
    course = models.ForeignKey(Course,on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson,on_delete=models.CASCADE,null=True,blank=True)
    title = models.CharField(max_length=100)
    description = models.TextField()
    due_date = models.DateField()

    def __str__(self):
        return self.title

class SolveAssignment(models.Model):
    assignment = models.ForeignKey(Assignment,on_delete=models.CASCADE)
    student = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    solve_text = models.TextField(null=True,blank=True)
    solve_file = models.FileField(null=True,blank=True)

class Exam(models.Model):
    course = models.ForeignKey(Course,on_delete=models.CASCADE)
    title = models.CharField(max_length=64)
    passing_score = models.PositiveSmallIntegerField(default=0)
    duration = models.TimeField()

    def __str__(self):
        return self.title


class Question(models.Model):
    exam = models.ForeignKey(Exam,on_delete=models.CASCADE,related_name='exam_question')
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title

class Variants(models.Model):
    question = models.ForeignKey(Question,on_delete=models.CASCADE,related_name='variants_question')
    VARIANTS = (
    ('A','A'),
    ('B','B'),
    ('D','D')
    )
    variants = models.CharField(max_length=1,choices=VARIANTS)
    variants_text = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.variants_text}:{self.variants}'

class Certificate(models.Model):
    course = models.ForeignKey(Course,on_delete=models.CASCADE)
    student = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    certificate_files = models.FileField(upload_to='certificate_files/')
    issued_at = models.DateField(auto_now_add=True)

class Review(models.Model):
    course = models.ForeignKey(Course,on_delete=models.CASCADE,related_name='ratings')
    student = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    comment = models.TextField(null=True,blank=True)
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i))for i in range(1,6)],null=True,blank=True)

class Cart(models.Model):
    student = models.OneToOneField(UserProfile,on_delete=models.CASCADE)

class CartItem(models.Model):
    cart = models.ForeignKey(Cart,on_delete=models.CASCADE)
    course = models.ForeignKey(Course,on_delete=models.CASCADE)

class Favorite(models.Model):
     student = models.OneToOneField(UserProfile,on_delete=models.CASCADE)

class FavoriteItem(models.Model):
    favorite = models.ForeignKey(Favorite,on_delete=models.CASCADE)
    course = models.ForeignKey(Course,on_delete=models.CASCADE)
    like = models.BooleanField(default=False)
















