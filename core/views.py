from django.shortcuts import render
from django.db.models import Sum, Avg, Count
from .models import Project, Asset, Department


def dashboard_view(request):
    stats = Project.objects.aggregate(
        total_budget=Sum('budget'),
        avg_budget=Avg('budget'),
        project_count=Count('id')
    )

    recent_assets = Asset.objects.select_related(
        'assigned_to',
        'assigned_to__department'
    ).all()[:5]

    # ✅ Cost by Department
    cost_by_department = Department.objects.annotate(
        total_cost=Sum('user__assets__cost')
    )

    context = {
        'stats': stats,
        'recent_assets': recent_assets,
        'cost_by_department': cost_by_department,
    }

    return render(request, 'core/dashboard.html', context)