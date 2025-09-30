from django.utils.translation import ugettext_lazy as _
from admin_tools.dashboard import modules, Dashboard, AppIndexDashboard
from admin_tools.dashboard.dashboards import DefaultIndexDashboard


class CustomIndexDashboard(DefaultIndexDashboard):
    """
    Custom index dashboard for admin panel.
    """
    def init_with_context(self, context):
        # Add analytics module
        self.children.append(modules.LinkList(
            title=_('Analytics'),
            children=[
                {
                    'title': _('Overview Dashboard'),
                    'url': '/admin/analytics/',
                    'external': False,
                },
                {
                    'title': _('Booking Analytics'),
                    'url': '/admin/analytics/bookings/',
                    'external': False,
                },
                {
                    'title': _('Hotel Performance'),
                    'url': '/admin/analytics/hotels/',
                    'external': False,
                },
                {
                    'title': _('User Statistics'),
                    'url': '/admin/analytics/users/',
                    'external': False,
                },
            ]
        ))

        # Add recent bookings module
        self.children.append(modules.ModelList(
            title=_('Recent Bookings'),
            models=('secret_guest_api.Booking',),
            limit=5,
        ))

        # Add hotel statistics
        self.children.append(modules.ModelList(
            title=_('Hotel Management'),
            models=('secret_guest_api.Hotel', 'secret_guest_api.City', 'secret_guest_api.Country'),
        ))

        # Add user management
        self.children.append(modules.ModelList(
            title=_('User Management'),
            models=('secret_guest_api.User', 'secret_guest_api.Role', 'secret_guest_api.UserRole'),
        ))

        # Add criteria and reviews
        self.children.append(modules.ModelList(
            title=_('Reviews & Criteria'),
            models=('secret_guest_api.Criterion', 'secret_guest_api.CriterionAnswer', 'secret_guest_api.Visit'),
        ))


class CustomAppIndexDashboard(AppIndexDashboard):
    """
    Custom app index dashboard.
    """
    def init_with_context(self, context):
        self.children.append(modules.ModelList(
            title=_('Application Models'),
            models=self.app_config.get_models(),
        ))
