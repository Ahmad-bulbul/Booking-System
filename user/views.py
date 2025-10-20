
from django.shortcuts import render
from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import User
from .serializers import UserSerializer

# Create your views here.


# class UserViewSet(viewsets.ModelViewSet):
#     queryset = User.objects.all()
#     serializer_class = UserSerializer

#     # ✅ تحديد الصلاحيات
#     def get_permissions(self):
#         if self.action in ["list", "destroy"]:  # عرض كل المستخدمين أو حذف
#             return [permissions.IsAdminUser()]  # فقط المشرف
#         elif self.action in ["retrieve", "update", "partial_update", "me"]:
#             return [permissions.IsAuthenticated()]  # أي مستخدم مسجّل
#         else:
#             return [permissions.AllowAny()]  # مثلاً التسجيل (لو أضفنا لاحقاً register)

#     # ✅ تحديد المستخدمين الذين يمكن عرضهم
#     def get_queryset(self):
#         user = self.request.user
#         if user.is_staff or user.is_superuser:
#             return User.objects.all()  # admin يشوف الكل
#         return User.objects.filter(id=user.id)  # المستخدم العادي يشوف نفسه فقط

#     # ✅ Action إضافي لعرض الملف الشخصي
#     @action(detail=False, methods=["get"], permission_classes=[permissions.IsAuthenticated])
#     def me(self, request):
#         serializer = self.get_serializer(request.user)
#         return Response(serializer.data)

#     # ✅ عند التعديل: منع المستخدم من تغيير "role"
#     def perform_update(self, serializer):
#         if not self.request.user.is_staff:
#             serializer.save(role=self.request.user.role)
#         else:
#             serializer.save()



from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.contrib.auth.hashers import make_password
from .models import User
from .serializers import UserSerializer


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    
    def get_permissions(self):
        if self.action in ["list", "destroy"]:
            return [permissions.IsAdminUser()]
        elif self.action in ["retrieve", "update", "partial_update", "me"]:
            return [permissions.IsAuthenticated()]
        else:
            return [permissions.AllowAny()]

    
    def get_queryset(self):
        user = self.request.user
        if user.is_staff or user.is_superuser:
            return User.objects.all()
        return User.objects.filter(id=user.id)

    
    @action(detail=False, methods=["get"], permission_classes=[permissions.IsAuthenticated])
    def me(self, request):
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)

    
    @action(detail=False, methods=["post"], permission_classes=[permissions.AllowAny])
    def register(self, request):
        data = request.data.copy()

        
        if "password" in data:
            data["password"] = make_password(data["password"])

        serializer = self.get_serializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

  
    def perform_update(self, serializer):
        if not self.request.user.is_staff:
            serializer.save(role=self.request.user.role)
        else:
            serializer.save()

