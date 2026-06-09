from django.contrib.auth.models import AbstractBaseUser , PermissionsMixin , BaseUserManager
from django.db import models

class UserManager(BaseUserManager):
    def create_user(self, email, username, password=None, **extra):
        if not email:
            raise ValueError('البريد الإلكتروني مطلوب')
        user = self.model(
            email=self.normalize_email(email),
            username=username,
            **extra
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, username, password=None, **extra):
        extra.setdefault('role', 'superadmin')
        extra.setdefault('is_staff', True)
        extra.setdefault('is_superuser', True)
        return self.create_user(email, username, password, **extra)

class User(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = [
        ('superadmin', 'Super Admin'),
        ('admin', 'Admin'),
    ]
    username   = models.CharField('اسم المستخدم', max_length=150, unique=True)
    email      = models.EmailField('البريد الإلكتروني', unique=True)
    role       = models.CharField('الصلاحية', max_length=20, choices=ROLE_CHOICES, default='admin')
    is_active  = models.BooleanField(default=True)
    is_staff   = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = UserManager()

    USERNAME_FIELD  = 'email'
    REQUIRED_FIELDS = ['username']

    class Meta:
        verbose_name = 'مدير'
        verbose_name_plural = 'المدراء'
        ordering = ['-created_at']

    def __str__(self):
        return self.email

        