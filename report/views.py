from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.conf import settings
from django.db import connections
from django.core.management import call_command
from report.models import Event, Signal, Cell

vector = None

# ---------------------------------------------------------------------
# generate report
# ---------------------------------------------------------------------
def gen_report(request, vector_name):
	global vector
	vector = vector_name
	settings.DATABASES['default']['NAME'] = vector_name + '.sqlite3'
	connections.close_all()
	call_command('migrate')
	context = {
		'vector_name': vector_name,
		'events': Event.objects.all(),
		'signals': Signal.objects.all(),
	}
	return render(request, 'report.html', context)

# ---------------------------------------------------------------------
# generate dashboard
# ---------------------------------------------------------------------
def gen_dashboard(request):
	return HttpResponse('Dashboard')

# ---------------------------------------------------------------------
# save waive
# ---------------------------------------------------------------------
def save_waive(request):
	global vector
	if request.method == 'POST':
		i = 0
		reason = request.POST.get('waive_reason')
		for signal in Signal.objects.all():
			for cell in signal.cell_set.all():
				check = True if request.POST.get(str(i)) else False
				if check:
					cell.reason = reason if not cell.waive else ''
					cell.waive = not cell.waive
					cell.save()
				i += 1
	context = {
		'vector_name': vector,
		'events': Event.objects.all(),
		'signals': Signal.objects.all(),
	}
	return render(request, 'report.html', context)
