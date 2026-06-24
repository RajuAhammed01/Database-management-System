from django.core.management.base import BaseCommand
from django.db import transaction
from datetime import date
from management.models import (
    UserClient, Labour, Skill, LabourSkill, JobRequest,
    Bid, LabourHiring, Contract, Attendance, Payment,
    ReviewRating, Certification
)


class Command(BaseCommand):
    help = 'Seeds the database with exact database records safely without duplications.'

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING('Beginning database data execution process...'))
        
        with transaction.atomic():
            # 1. Seeding Users
            u1, _ = UserClient.objects.get_or_create(user_id=1, defaults={'full_name': 'Rahim Ahmed', 'phone': '01711111111', 'email': 'rahim@gmail.com'})
            u2, _ = UserClient.objects.get_or_create(user_id=2, defaults={'full_name': 'Karim Hasan', 'phone': '01822222222', 'email': 'karim@gmail.com'})

            # 2. Seeding Labourers
            l101, _ = Labour.objects.get_or_create(labour_id=101, defaults={'labour_name': 'Alamgir', 'phone': '01911111111', 'experience_years': 5})
            l102, _ = Labour.objects.get_or_create(labour_id=102, defaults={'labour_name': 'Sohel', 'phone': '01922222222', 'experience_years': 3})
            l103, _ = Labour.objects.get_or_create(labour_id=103, defaults={'labour_name': 'Rakib', 'phone': '01933333333', 'experience_years': 7})

            # 3. Seeding Skills
            s1, _ = Skill.objects.get_or_create(skill_id=1, defaults={'skill_name': 'Electrician'})
            s2, _ = Skill.objects.get_or_create(skill_id=2, defaults={'skill_name': 'Plumber'})
            s3, _ = Skill.objects.get_or_create(skill_id=3, defaults={'skill_name': 'Painter'})
            s4, _ = Skill.objects.get_or_create(skill_id=4, defaults={'skill_name': 'Mason'})

            # 4. Seeding Labour Skill Mappings
            LabourSkill.objects.get_or_create(labour=l101, skill=s1)
            LabourSkill.objects.get_or_create(labour=l101, skill=s4)
            LabourSkill.objects.get_or_create(labour=l102, skill=s2)
            LabourSkill.objects.get_or_create(labour=l103, skill=s3)

            # 5. Seeding Job Requests
            j201, _ = JobRequest.objects.get_or_create(job_id=201, defaults={'user': u1, 'job_title': 'House Wiring', 'required_skill': 'Electrician', 'location': 'Dhaka'})
            j202, _ = JobRequest.objects.get_or_create(job_id=202, defaults={'user': u2, 'job_title': 'Wall Painting', 'required_skill': 'Painter', 'location': 'Gazipur'})

            # 6. Seeding Bids
            Bid.objects.get_or_create(bid_id=1, defaults={'job': j201, 'labour': l101, 'proposed_wage': 5000.00})
            Bid.objects.get_or_create(bid_id=2, defaults={'job': j202, 'labour': l103, 'proposed_wage': 4000.00})

            # 7. Seeding Hirings
            LabourHiring.objects.get_or_create(hiring_id=1, defaults={'job': j201, 'labour': l101, 'hire_date': date(2026, 8, 1)})
            LabourHiring.objects.get_or_create(hiring_id=2, defaults={'job': j202, 'labour': l103, 'hire_date': date(2026, 8, 2)})

            # 8. Seeding Contracts
            Contract.objects.get_or_create(contract_id=1, defaults={'job': j201, 'labour': l101, 'agreed_wage': 5500.00})
            Contract.objects.get_or_create(contract_id=2, defaults={'job': j202, 'labour': l103, 'agreed_wage': 4500.00})

            # 9. Seeding Attendance
            Attendance.objects.get_or_create(attendance_id=1, defaults={'labour': l101, 'date': date(2026, 8, 3), 'status': 'Present'})
            Attendance.objects.get_or_create(attendance_id=2, defaults={'labour': l103, 'date': date(2026, 8, 3), 'status': 'Present'})

            # 10. Seeding Payments
            Payment.objects.get_or_create(payment_id=1, defaults={'user': u1, 'job': j201, 'amount': 5500.00})
            Payment.objects.get_or_create(payment_id=2, defaults={'user': u2, 'job': j202, 'amount': 4500.00})

            # 11. Seeding Reviews
            ReviewRating.objects.get_or_create(review_id=1, defaults={'user': u1, 'labour': l101, 'rating': 5})
            ReviewRating.objects.get_or_create(review_id=2, defaults={'user': u2, 'labour': l103, 'rating': 4})

            # 12. Seeding Certifications
            Certification.objects.get_or_create(certificate_id=1, defaults={'labour': l101, 'certificate_name': 'Electrical Safety'})
            Certification.objects.get_or_create(certificate_id=2, defaults={'labour': l103, 'certificate_name': 'Professional Painter'})

        self.stdout.write(self.style.SUCCESS('Successfully seeded all 12 operational entities without any errors!'))
