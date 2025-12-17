
from django.contrib import admin
from django.urls import path,include
from api.views import Home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls')),
    path('api/v1',include('api.urls')),
    path("",Home)
]
