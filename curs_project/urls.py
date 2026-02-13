from django.urls import path,include
from rest_framework import routers

from .views import (UserProfileViewSet,CourseListViewSet,CourseDetailViewSet,CategoryViewSet,
                    SubCategoryViewSet,LessonViewSet,AssignmentViewSet,
                    SolveAssignmentViewSet,ExamListViewSet,ExamDetailViewSet,QuestionViewSet,
                    VariantsViewSet,ReviewViewSet,CartViewSet,
                    CartItemViewSet,FavoriteViewSet,FavoriteItemViewSet,CertificateViewSet)


router = routers.DefaultRouter()

router.register(r'user_profile',UserProfileViewSet,basename='user-profile')
router.register(r'category',CategoryViewSet,basename='category')
router.register(r'sub_category',SubCategoryViewSet,basename='sub-category')
router.register(r'lesson',LessonViewSet,basename='lesson')
router.register(r'assignment',AssignmentViewSet,basename='assignment')
router.register(r'solve_assignment',SolveAssignmentViewSet,basename='solve-assignment')
router.register(r'question',QuestionViewSet,basename='question')
router.register(r'variants',VariantsViewSet,basename='variants')
router.register(r'review',ReviewViewSet,basename='review')
router.register(r'cart',CartViewSet,basename='cart')
router.register(r'cart_item',CartItemViewSet,basename='cart-item')
router.register(r'favorite',FavoriteViewSet,basename='favorite')
router.register(r'favorite_item',FavoriteItemViewSet,basename='favorite-item')
router.register(r'certificate',CertificateViewSet,basename='certificate')

urlpatterns = [
    path('',include(router.urls)),

    path('course/', CourseListViewSet.as_view(), name='course_list'),
    path('course/<int:pk>/', CourseDetailViewSet.as_view(), name='course_detail'),

    path('exam/', ExamListViewSet.as_view(), name='exam_list'),
    path('exam/<int:pk>/', ExamDetailViewSet.as_view(), name='exam_detail'),
]
