from django.urls import path
from .views import RegisterView, MeView, UserListView, UserDetailView, LogoutView, UserProfileMeView, ChangePasswordView

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('me/', MeView.as_view()),
    path('logout/', LogoutView.as_view()),
    path('me/profile/', UserProfileMeView.as_view(), name='user-profile'),
    path('me/change-password/', ChangePasswordView.as_view(), name='change-password'),
    path('users/', UserListView.as_view()),
    path('users/<int:pk>/', UserDetailView.as_view()),
]
