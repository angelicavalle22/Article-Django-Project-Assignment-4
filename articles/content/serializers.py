from rest_framework import serializers
from .models import JobPosting

LOCKED_VALUE = "🔒 Premium Feature"


class JobPostingSerializer(serializers.ModelSerializer):
    company_name = serializers.SerializerMethodField()
    salary_range = serializers.SerializerMethodField()
    application_link = serializers.SerializerMethodField()

    class Meta:
        model = JobPosting
        fields = [
            'id',
            'title',
            'description',
            'location',
            'company_name',
            'salary_range',
            'application_link',
            'created_at',
        ]

    def _is_premium_user(self):
        request = self.context.get('request')
        if not request or not request.user or not request.user.is_authenticated:
            return False

        profile = getattr(request.user, 'userprofile', None)
        return bool(profile and profile.is_premium_member)

    def get_company_name(self, obj):
        return obj.company_name if self._is_premium_user() else LOCKED_VALUE

    def get_salary_range(self, obj):
        return obj.salary_range if self._is_premium_user() else LOCKED_VALUE

    def get_application_link(self, obj):
        return obj.application_link if self._is_premium_user() else LOCKED_VALUE
