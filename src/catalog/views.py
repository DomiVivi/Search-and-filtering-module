from django.shortcuts import render
from django.core.paginator import Paginator
import json
import hashlib
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views import generic

from .models import EducationalMaterial, Author, Type, Year, Tag, Cache


def material_list(request):
    query_params = request.GET.urlencode()

    if query_params:
        query_hash = hashlib.md5(query_params.encode("utf-8")).hexdigest()
        cached_entry = Cache.objects.filter(query_hash=query_hash).first()

        if cached_entry:
            material_ids = json.loads(cached_entry.results_json)
            materials = EducationalMaterial.objects.filter(id__in=material_ids)

            materials = sorted(materials, key=lambda x: material_ids.index(x.id))
        else:
            materials = get_filtered_materials(request)

            ids_list = [m.id for m in materials]
            Cache.objects.update_or_create(
                query_hash=query_hash,
                defaults={
                    "query_text": query_params,
                    "results_json": json.dumps(ids_list),
                },
            )
    else:
        materials = EducationalMaterial.objects.filter(is_active=True).order_by("id")

    paginator = Paginator(materials, 5)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "page_obj": page_obj,
        "types": Type.objects.all().order_by("name"),
        "authors": Author.objects.all().order_by("full_name"),
        "years": Year.objects.all().order_by("year"),
        "tags": Tag.objects.all().order_by("name"),
        "current_sort_field1": request.GET.get("sort_field1", ""),
        "current_sort_dir1": request.GET.get("sort_dir1", "asc"),
        "current_sort_field2": request.GET.get("sort_field2", ""),
        "current_sort_dir2": request.GET.get("sort_dir2", "asc"),
    }
    return render(request, "index.html", context)


def get_filtered_materials(request):
    materials = EducationalMaterial.objects.filter(is_active=True).order_by("id")

    type_id = request.GET.get("type", "")
    author_id = request.GET.get("author", "")
    year_id = request.GET.get("year", "")
    tag_id = request.GET.get("tag", "")

    if type_id:
        materials = materials.filter(type_id=type_id)
    if author_id:
        materials = materials.filter(author_id=author_id)
    if year_id:
        materials = materials.filter(year_id=year_id)
    if tag_id:
        materials = materials.filter(materialtag__tag_id=tag_id)

    sort_field1 = request.GET.get("sort_field1", "")
    sort_dir1 = request.GET.get("sort_dir1", "asc")
    sort_field2 = request.GET.get("sort_field2", "")
    sort_dir2 = request.GET.get("sort_dir2", "asc")

    order_by_list = []

    if sort_field1:
        prefix1 = "-" if sort_dir1 == "desc" else ""
        if sort_field1 == "name":
            order_by_list.append(f"{prefix1}name")
        elif sort_field1 == "author":
            order_by_list.append(f"{prefix1}author__full_name")
        elif sort_field1 == "year":
            order_by_list.append(f"{prefix1}year__year")
        elif sort_field1 == "discipline":
            order_by_list.append(f"{prefix1}discipline__name")
        elif sort_field1 == "language":
            order_by_list.append(f"{prefix1}language__name")

    if sort_field2:
        prefix2 = "-" if sort_dir2 == "desc" else ""
        if sort_field2 == "name":
            order_by_list.append(f"{prefix2}name")
        elif sort_field2 == "author":
            order_by_list.append(f"{prefix2}author__full_name")
        elif sort_field2 == "year":
            order_by_list.append(f"{prefix2}year__year")
        elif sort_field2 == "discipline":
            order_by_list.append(f"{prefix2}discipline__name")
        elif sort_field2 == "language":
            order_by_list.append(f"{prefix2}language__name")

    if order_by_list:
        materials = materials.order_by(*order_by_list)

    return materials


class SignUpView(generic.CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy("login")
    template_name = "registration/register.html"
