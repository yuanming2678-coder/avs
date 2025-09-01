import matplotlib
matplotlib.use('Agg')
import os, time, matplotlib.pyplot as plt
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.conf import settings
from django.db import connections
from django.core.management import call_command
from report.models import Event, Signal, Cell

colors = {'aqua': '99F7F5',
		  'white': 'FFFFFF',
		  'green': 'A1F28F',
		  'yellow': 'FAFF87',
		  'orange': 'FFB736',
		  'red': 'FF7A7A',
		  'dark_green': '36872E'}

vector = None

# ---------------------------------------------------------------------
# auto percentage
# ---------------------------------------------------------------------
def auto_pct(pct, total):
	count = int(pct * total / 100)
	return f'{pct:.1f}%\n({count})'

# ---------------------------------------------------------------------
# generate report
# ---------------------------------------------------------------------
def gen_report(request, vector_name):
	global vector, colors
	vector = vector_name
	settings.DATABASES['default']['NAME'] = 'sqlite3/' + vector_name + '.sqlite3'
	connections.close_all()
	call_command('migrate')
	events = Event.objects.all()
	signals = Signal.objects.all()
	total = len(signals) * len(events)
	color_count = {}
	for signal in signals:
		for cell in signal.cell_set.all():
			color = cell.color if not cell.waive else 'dark_green'
			if color not in color_count:
				color_count[color] = 0
			color_count[color] += 1
	labels = [f'{i}(#{colors[i]})' for i in list(color_count.keys())]
	sizes = list(color_count.values())
	codes = ['#' + colors[color] for color in color_count]	
	plt.pie(sizes, labels = labels, colors = codes,
			autopct = lambda p: auto_pct(p, total),
			wedgeprops = {'linewidth': 1, 'edgecolor': 'grey'})
	rel_path = f'{vector}.jpg'
	pic_path = f'report/static/{rel_path}'
	plt.savefig(pic_path)
	plt.close('all')
	context = {
		'vector_name': vector_name,
		'events': events,
		'signals': signals,
		'colors': colors,
		'rel_path': rel_path
	}
	return render(request, 'report.html', context)

# ---------------------------------------------------------------------
# generate dashboard
# ---------------------------------------------------------------------
def gen_dashboard(request):
	return HttpResponse('Dashboard')

# ---------------------------------------------------------------------
# generate cell
# ---------------------------------------------------------------------
def gen_cell(request, event_id, signal_id, cell_id):
	event = get_object_or_404(Event, pk = event_id)
	signal = get_object_or_404(Signal, pk = signal_id)
	cell = get_object_or_404(Cell, pk = cell_id)
	context = {
		'event': event,
		'signal': signal,
		'cell': cell
	}
	return render(request, 'cell.html', context)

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
	return gen_report(request, vector)
