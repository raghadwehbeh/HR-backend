from django.db import models
from django.conf import settings

class Service(models.Model):
    title       = models.CharField('العنوان', max_length=255)
    description = models.TextField('الوصف')
    image       = models.ImageField(
                    'الصورة',
                    upload_to='services/%Y/%m/',
                    blank=True,
                    null=True
                  )
    order       = models.PositiveIntegerField('الترتيب', default=0)
    is_active   = models.BooleanField('نشط', default=True)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)
    created_by  = models.ForeignKey(
                    settings.AUTH_USER_MODEL,
                    on_delete=models.SET_NULL,
                    null=True,
                    related_name='services'
                  )

    class Meta:
        verbose_name = 'خدمة'
        verbose_name_plural = 'الخدمات'
        ordering     = ['order', '-created_at']

    def __str__(self):
        return self.title
