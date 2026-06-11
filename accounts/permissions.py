from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsTeacher(BasePermission):
    message = "Только учителя могут выполнять это действие."

    def has_permission(self, request, view):
        return bool(
            request.user and
            request.user.is_authenticated and
            request.user.role == 'teacher'
        )
    
class IsStudent(BasePermission):
    message = "Только студенты могут выполнять это действие."

    def has_permission(self, request, view):
        return bool(
            request.user and
            request.user.is_authenticated and
            request.user.role == 'student'
            )
    
class IsAdminRole(BasePermission):
    message = "Только администраторы могут выполнять это действие."

    def has_permission(self, request, view):
        return bool(
            request.user and
            request.user.is_authenticated and
            request.user.role == 'admin'
        )
    
class IsTeacherOrAdmin(BasePermission):
    message = "Только учителя и администраторы могут выполнять это действие."

    def has_permission(self, request, view):
        return bool(
            request.user and
            request.user.is_authenticated and
            request.user.role in ['teacher', 'admin']
        )
    
class IsStudentOrAdmin(BasePermission):
    message = "Только студенты и администраторы могут выполнять это действие."

    def has_permission(self, request, view, obj):
        if request.user.role == 'admin':
            return True
        return obj.user == request.user
    
class ReadOnlyOrTeacher(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if request.method in SAFE_METHODS:
            return True
        return request.user.role == 'teacher' 

class IsSelfOrAdmin(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user and (request.user.is_staff or request.user.is_superuser):
            return True
        return obj == request.user