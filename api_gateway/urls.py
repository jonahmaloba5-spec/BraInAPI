from django.urls import path, include
from engines.auth_engine.engine_config import register_auth_engine

urlpatterns = [
    # Register all auth engine URLs
    *register_auth_engine(),
]