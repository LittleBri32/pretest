import json
from django.http import JsonResponse
from functools import wraps

def check_token(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        from .views import ACCEPTED_TOKEN
        
        token = request.data.get("access_token")
        
        if token != ACCEPTED_TOKEN:
            return JsonResponse({"error": "Invalid access token"}, status=401)
            
        return view_func(request, *args, **kwargs)
        
    return _wrapped_view