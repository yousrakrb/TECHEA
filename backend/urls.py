from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # EVENTS APP
    path('api/events/', include('events.urls')),

    # REGISTRATIONS APP
    path('api/registrations/', include('registrations.urls')),

    # PAPERS/SUBMISSIONS APP
    path('api/papers/', include('papers.urls')),

    # REVIEWS APP
    path('api/reviews/', include('reviews.urls')),

    # PROFILES APP
    path('api/profiles/', include('profiles.urls')),

    # CERTIFICATES APP
    path('api/certificates/', include('certificates.urls')),
]
