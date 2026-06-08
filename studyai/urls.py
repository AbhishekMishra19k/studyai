from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render
from django.conf import settings
from django.conf.urls.static import static


def home(request):
    return render(request, 'home.html')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('accounts/', include('accounts.urls')),
    path('helping-ai/', include('helping_ai.urls')),
    path('mcq-ai/', include('mcq_ai.urls')),
    path('analyze-ai/', include('analyze_ai.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

