from django.shortcuts import render, redirect, get_object_or_404
from .models import Plant, Comment, Tag, Country


# All Plants
def all_plants(request):

    plants = Plant.objects.all().order_by('-created_at')

    # Get all countries
    countries = Country.objects.all().order_by('name')

    # Get selected filters
    category = request.GET.get('category', '')
    is_edible = request.GET.get('is_edible', '')
    selected_country_id = request.GET.get('country', '')

    # Filter by category
    if category:
        plants = plants.filter(category=category)

    # Filter by edible status
    if is_edible == 'True':
        plants = plants.filter(is_edible=True)

    elif is_edible == 'False':
        plants = plants.filter(is_edible=False)

    # Filter by country (Many-to-Many)
    if selected_country_id:
        if selected_country_id.isdigit():
            plants = plants.filter(
                countries__id=selected_country_id
            )
        else:
            plants = plants.none()

    return render(request, 'plants/all_plants.html', {
        'plants': plants,
        'categories': Plant.Category.choices,
        'category': category,
        'is_edible': is_edible,
        'countries': countries,
        'selected_country_id': selected_country_id
    })


# Add New Plant
def add_plant(request):

    tags = Tag.objects.all().order_by('name')
    countries = Country.objects.all().order_by('name')

    selected_tag_ids = []
    selected_country_ids = []

    if request.method == 'POST':

        name = request.POST.get('name')
        about = request.POST.get('about')
        used_for = request.POST.get('used_for')
        category = request.POST.get('category')
        is_edible = request.POST.get('is_edible') == 'True'
        image = request.FILES.get('image')

        # Get selected tags
        selected_tag_ids = [
            int(tag_id)
            for tag_id in request.POST.getlist('tags')
            if tag_id.isdigit()
        ]

        # Get selected countries
        selected_country_ids = [
            int(country_id)
            for country_id in request.POST.getlist('countries')
            if country_id.isdigit()
        ]

        if (
            name
            and about
            and used_for
            and image
            and category in Plant.Category.values
        ):

            new_plant = Plant(
                name=name,
                about=about,
                used_for=used_for,
                category=category,
                is_edible=is_edible,
                image=image
            )

            new_plant.save()

            # Save tags
            new_plant.tags.set(
                Tag.objects.filter(id__in=selected_tag_ids)
            )

            # Save countries
            new_plant.countries.set(
                Country.objects.filter(id__in=selected_country_ids)
            )

            return redirect('all_plants')

    return render(request, 'plants/add_plant.html', {
        'categories': Plant.Category.choices,
        'tags': tags,
        'countries': countries,
        'selected_tag_ids': selected_tag_ids,
        'selected_country_ids': selected_country_ids
    })


# Plant Details
def plant_detail(request, plant_id):

    plant = get_object_or_404(Plant, id=plant_id)

    related_plants = Plant.objects.filter(
        category=plant.category
    ).exclude(id=plant.id).order_by('-created_at')[:3]

    comments = plant.comment_set.all().order_by('-created_at')

    return render(request, 'plants/plant_detail.html', {
        'plant': plant,
        'related_plants': related_plants,
        'comments': comments
    })


# Update Plant
def update_plant(request, plant_id):

    plant = get_object_or_404(Plant, id=plant_id)

    tags = Tag.objects.all().order_by('name')
    countries = Country.objects.all().order_by('name')

    selected_tag_ids = list(
        plant.tags.values_list('id', flat=True)
    )

    selected_country_ids = list(
        plant.countries.values_list('id', flat=True)
    )

    if request.method == 'POST':

        name = request.POST.get('name')
        about = request.POST.get('about')
        used_for = request.POST.get('used_for')
        category = request.POST.get('category')

        # Get selected tags
        selected_tag_ids = [
            int(tag_id)
            for tag_id in request.POST.getlist('tags')
            if tag_id.isdigit()
        ]

        # Get selected countries
        selected_country_ids = [
            int(country_id)
            for country_id in request.POST.getlist('countries')
            if country_id.isdigit()
        ]

        if (
            name
            and about
            and used_for
            and category in Plant.Category.values
        ):

            plant.name = name
            plant.about = about
            plant.used_for = used_for
            plant.category = category

            plant.is_edible = (
                request.POST.get('is_edible') == 'True'
            )

            image = request.FILES.get('image')

            if image:
                plant.image = image

            plant.save()

            # Update tags
            plant.tags.set(
                Tag.objects.filter(id__in=selected_tag_ids)
            )

            # Update countries
            plant.countries.set(
                Country.objects.filter(id__in=selected_country_ids)
            )

            return redirect(
                'plant_detail',
                plant_id=plant.id
            )

    return render(request, 'plants/update_plant.html', {
        'plant': plant,
        'categories': Plant.Category.choices,
        'tags': tags,
        'countries': countries,
        'selected_tag_ids': selected_tag_ids,
        'selected_country_ids': selected_country_ids
    })


# Delete Plant
def delete_plant(request, plant_id):

    plant = get_object_or_404(Plant, id=plant_id)

    if request.method == 'POST':

        plant.delete()

        return redirect('all_plants')

    return redirect('plant_detail', plant_id=plant.id)


# Search Plants
def search_plant(request):

    search = request.GET.get('search', '').strip()

    if search:

        plants = Plant.objects.filter(
            name__icontains=search
        ).order_by('-created_at')

    else:
        plants = []

    return render(request, 'plants/search.html', {
        'plants': plants,
        'search': search
    })


# Add Comment
def add_comment(request, plant_id):

    plant = get_object_or_404(Plant, id=plant_id)

    if request.method == 'POST':

        full_name = request.POST.get(
            'full_name', ''
        ).strip()

        content = request.POST.get(
            'content', ''
        ).strip()

        if full_name and content and len(full_name) <= 200:

            new_comment = Comment(
                plant=plant,
                full_name=full_name,
                content=content
            )

            new_comment.save()

    return redirect(
        'plant_detail',
        plant_id=plant.id
    )


# Plants by Country
def country_plants(request, country_id):

    country = get_object_or_404(
        Country,
        id=country_id
    )

    plants = Plant.objects.filter(
        countries=country
    ).order_by('-created_at')

    return render(request, 'plants/country_plants.html', {
        'country': country,
        'plants': plants
    })