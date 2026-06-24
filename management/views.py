from django.http import JsonResponse
from django.db.models import Prefetch
from .models import Contract, Labour, JobRequest, Payment


def platform_dashboard(request):
    """
    Returns an optimization-focused dashboard metrics response leveraging 
    select_related to prevent N+1 queries during cross-table operations.
    """
    active_contracts = Contract.objects.select_related('job', 'job__user', 'labour').all()
    
    contract_data = []
    for item in active_contracts:
        contract_data.append({
            "contract_id": item.contract_id,
            "job_id": item.job.job_id,
            "job_title": item.job.job_title,
            "required_skill": item.job.required_skill,
            "location": item.job.location,
            "client": {
                "client_id": item.job.user.user_id if item.job.user else None,
                "client_name": item.job.user.full_name if item.job.user else "N/A",
                "client_email": item.job.user.email if item.job.user else "N/A"
            },
            "labour": {
                "labour_id": item.labour.labour_id,
                "labour_name": item.labour.labour_name,
                "phone": item.labour.phone,
                "experience_years": item.labour.experience_years
            },
            "agreed_wage": float(item.agreed_wage)
        })
        
    return JsonResponse({
        "status": "success",
        "system_timestamp_status": "Operational",
        "data": {
            "active_contracts": contract_data,
            "metrics_summary": {
                "total_active_contracts": len(contract_data)
            }
        }
    }, safe=False)

def comprehensive_labour_registry(request):
    """
    Retrieves full profile lists of registered laborers, appending their mapping records, 
    skills, and certification portfolios via structured prefetching.
    """
    labourers = Labour.objects.prefetch_related('skills_assigned__skill', 'certifications').all()
    
    records = []
    for worker in labourers:
        skills = [mapping.skill.skill_name for mapping in worker.skills_assigned.all()]
        certs = [cert.certificate_name for cert in worker.certifications.all()]
        
        records.append({
            "labour_id": worker.labour_id,
            "name": worker.labour_name,
            "phone": worker.phone,
            "experience_years": worker.experience_years,
            "skills": skills,
            "certifications": certs
        })
        
    return JsonResponse({"status": "success", "labour_registry": records}, safe=False)
