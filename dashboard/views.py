from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Count
from django.shortcuts import render
from profiles.models import Profile
from interests.models import Interest


@staff_member_required
def analytics(request):
    profiles = Profile.objects.all()

    by_city = profiles.values('city').annotate(n=Count('id')).order_by('-n')[:10]
    by_status = Interest.objects.values('status').annotate(n=Count('id'))

    buckets = {'18-22': 0, '23-27': 0, '28-32': 0, '33+': 0}
    for p in profiles:
        age = p.age
        if age <= 22:
            buckets['18-22'] += 1
        elif age <= 27:
            buckets['23-27'] += 1
        elif age <= 32:
            buckets['28-32'] += 1
        else:
            buckets['33+'] += 1

    context = {
        'total': profiles.count(),
        'approved': profiles.filter(is_approved=True).count(),
        'interests_total': Interest.objects.count(),
        'city_labels': [c['city'] for c in by_city],
        'city_data': [c['n'] for c in by_city],
        'status_labels': [s['status'] for s in by_status],
        'status_data': [s['n'] for s in by_status],
        'age_labels': list(buckets.keys()),
        'age_data': list(buckets.values()),
    }
    return render(request, 'dashboard/analytics.html', context)