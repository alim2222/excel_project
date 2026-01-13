from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import ExcelFile
# def demo(request):
#     return HttpResponse("demo")

# from django.shortcuts import render

# def home(request):
#     return render(request, 'index.html')
# import pandas as pd
# from django.shortcuts import render

# def mult_exel_data_insert(request):
#     tables = {}

#     if request.method == "POST":
#         for idx in range(1, 4):  # 3টা Excel ফাইল
#             excel_file = request.FILES.get(f'excel{idx}')
#             if excel_file:
#                 df = pd.read_excel(excel_file)
#                 df.columns = df.columns.str.strip()

#                 # Duplicate Columns Remove
#                 # df = df.T.drop_duplicates().T

#                 # Duplicate Rows Remove
#                 # df = df.drop_duplicates()

#                 tables[f'table{idx}'] = df.to_html(index=False, classes='data-table', justify='left')

#     return render(request, 'index.html', {"tables": tables})


# def dashboard(request):
#     # Draft & Published data আলাদা করা হচ্ছে
#     draft_files = ExcelFile.objects.filter(status='draft')
#     published_files = ExcelFile.objects.filter(status='published')

#     return render(request, 'index.html', {
#         'draft_files': draft_files,
#         'published_files': published_files
#     })
from django.shortcuts import render, redirect, get_object_or_404
from .models import ExcelFile

def mult_exel_data_insert(request):
    if request.method == "POST":
        excel1 = request.FILES.get('excel1')
        status = request.POST.get('status')
        uploaded_by = "Admin"  # পরে চাইলে login user দিও

        if excel1:
            ExcelFile.objects.create(
                file=excel1,
                uploaded_by=uploaded_by,
                status=status
            )
        return redirect('mult_exel_data_insert')

    draft_files = ExcelFile.objects.filter(status='draft').order_by('-uploaded_date')
    published_files = ExcelFile.objects.filter(status='published').order_by('-uploaded_date')

    context = {
        'draft_files': draft_files,
        'published_files': published_files
    }
    return render(request, 'index.html', context)


# ✅ ফাইল Published করা (Draft → Published)
def confirm_file(request, file_id):
    file = get_object_or_404(ExcelFile, id=file_id)
    file.status = 'published'
    file.save()
    return redirect('mult_exel_data_insert')


# ✅ ফাইল Delete করা
def delete_file(request, file_id):
    file = get_object_or_404(ExcelFile, id=file_id)
    file.delete()
    return redirect('mult_exel_data_insert')


# ✅ ফাইল Edit করা (নতুন ফাইল আপলোড)
def edit_file(request, file_id):
    file = get_object_or_404(ExcelFile, id=file_id)

    if request.method == "POST":
        new_file = request.FILES.get('excel1')
        if new_file:
            file.file = new_file
        file.status = request.POST.get('status')
        file.save()
        return redirect('mult_exel_data_insert')

    return render(request, 'edit_file.html', {'file': file})
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def course(request):
    return render(request, 'course.html')

def excel_entry(request):
    return render(request, 'excel_entry.html')

def published(request):
    return render(request, 'published.html')

def analyzer(request):
    return render(request, 'analyzer.html')


from django.shortcuts import render

# def dashboard_home(request):
#     return render(request, 'dashboard_home.html')
# app/views.py
from django.shortcuts import render

def dashboard_home(request):
    return render(request, 'dashboard_home.html')

def course_view(request):
    return render(request, 'course.html')

def excel_entry_view(request):
    return render(request, 'excel_entry.html')

def published_view(request):
    return render(request, 'published.html')

def analyzer_view(request):
    return render(request, 'analyzer.html')
