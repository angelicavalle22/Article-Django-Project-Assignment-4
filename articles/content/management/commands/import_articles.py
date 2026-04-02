from django.core.management.base import BaseCommand
from content.models import JobPosting

class Command(BaseCommand):
    help = 'Imports sample job postings into the database'

    def handle(self, *args, **kwargs):
        jobs = [
            {
                'title': 'Backend Engineer',
                'description': 'Build scalable APIs with Django and DRF.',
                'location': 'Remote',
                'company_name': 'TechHire Labs',
                'salary_range': '$90k-$120k',
                'application_link': 'https://techhire.example.com/apply/backend-engineer',
            },
            {
                'title': 'Frontend Developer',
                'description': 'Create fast React applications for enterprise clients.',
                'location': 'New York, NY',
                'company_name': 'NextWave',
                'salary_range': '$80k-$110k',
                'application_link': 'https://techhire.example.com/apply/frontend-developer',
            },
            {
                'title': 'Data Engineer',
                'description': 'Design ETL pipelines and optimize data systems.',
                'location': 'Austin, TX',
                'company_name': 'DataCraft',
                'salary_range': '$100k-$140k',
                'application_link': 'https://techhire.example.com/apply/data-engineer',
            },
        ]

        for data in jobs:
            JobPosting.objects.get_or_create(**data)

        self.stdout.write(self.style.SUCCESS('Successfully imported sample job postings.'))
