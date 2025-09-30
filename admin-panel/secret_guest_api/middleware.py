"""
Middleware to bypass Django admin authentication.
"""
from django.utils.deprecation import MiddlewareMixin


class BypassAuthMiddleware(MiddlewareMixin):
    """Middleware that bypasses authentication for admin panel."""
    
    def process_request(self, request):
        """Set a fake user for admin requests."""
        if request.path.startswith('/admin/'):
            # Create a fake user object
            class FakeUser:
                is_superuser = True
                is_active = True
                is_staff = True
                id = 1
                username = 'admin'
                email = 'admin@example.com'
                
                def has_module_perms(self, app_label):
                    return True
                
                def has_perm(self, perm, obj=None):
                    return True
                
                def __getattr__(self, name):
                    return True
            
            request.user = FakeUser()
