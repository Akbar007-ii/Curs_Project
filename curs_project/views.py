from rest_framework import viewsets,generics,permissions
from .models import (UserProfile,Course,Category,SolveAssignment,SubCategory,Cart,CartItem,Favorite,FavoriteItem,Lesson,Assignment,Question,Exam,
                     Variants,Certificate,Review)
from .serializers import (UserProfileSerializers,CourseListSerializers,CourseDetailSerializers,CategorySerializers,
                          SubCategorySerializers,SolveAssignmentSerializers,AssignmentSerializers,
                          ExamListSerializers,ExamDetailSerializers,QuestionSerializers,LessonSerializers,VariantsSerializers,
                          ReviewSerializers,CartSerializers,CartItemSerializers,
                          FavoriteItemSerializers,FavoriteSerializers,CertificateSerializers)
from rest_framework.filters import SearchFilter,OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .filters import CourseFilter
from .pagination import CoursePagination
from .permissions import CheckTeacher,CheckUserProfileStatus


class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CourseListViewSet(generics.ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseListSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['course_name', 'level']
    ordering_fields = ['price', 'create_at']
    filterset_class = CourseFilter
    pagination_class = CoursePagination
    permission_classes = [permissions.IsAuthenticatedOrReadOnly,CheckUserProfileStatus]

class CourseDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseDetailSerializers
    filter_backends = [DjangoFilterBackend,SearchFilter,OrderingFilter]
    search_fields = ['course_name','level']
    ordering_fields = ['price', 'create_at']
    filterset_class = CourseFilter
    pagination_class = CoursePagination
    permission_classes = [permissions.IsAuthenticatedOrReadOnly,CheckTeacher]

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers
    filter_backends = [DjangoFilterBackend,SearchFilter]
    search_fields = ['category_name']
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class SubCategoryViewSet(viewsets.ModelViewSet):
    queryset = SubCategory.objects.all()
    serializer_class = SubCategorySerializers
    filter_backends = [DjangoFilterBackend,SearchFilter]
    search_fields = ['sub_category']
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class LessonViewSet(viewsets.ModelViewSet):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class SolveAssignmentViewSet(viewsets.ModelViewSet):
    queryset = SolveAssignment.objects.all()
    serializer_class = SolveAssignmentSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ExamListViewSet(generics.ListCreateAPIView):
    queryset = Exam.objects.all()
    serializer_class = ExamListSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ExamDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Exam.objects.all()
    serializer_class = ExamDetailSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class QuestionViewSet(viewsets.ModelViewSet):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class VariantsViewSet(viewsets.ModelViewSet):
    queryset = Variants.objects.all()
    serializer_class = VariantsSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CartViewSet(viewsets.ModelViewSet):
    queryset = Cart.objects.all()
    serializer_class = CartSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CartItemViewSet(viewsets.ModelViewSet):
    queryset = CartItem.objects.all()
    serializer_class = CartItemSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class FavoriteViewSet(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class FavoriteItemViewSet(viewsets.ModelViewSet):
    queryset = FavoriteItem.objects.all()
    serializer_class = FavoriteItemSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class CertificateViewSet(viewsets.ModelViewSet):
    queryset = Certificate.objects.all()
    serializer_class = CertificateSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]