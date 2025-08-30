#! /usr/bin/python3
import os, sys, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'avs.settings')
django.setup()
from django.conf import settings
from django.db import connections
from django.core.management import call_command
from report.models import Event, Signal, Cell

# ---------------------------------------------------------------------
# generate report data
# ---------------------------------------------------------------------
def gen_report_data(vector_name):
	global vectors
	event_name, bias_name = vectors[vector_name]
	settings.DATABASES['default']['NAME'] = vector_name + '.sqlite3'
	connections.close_all()
	call_command("migrate")
	call_command('flush', '--noinput')
	event_num = 6
	plane_num = 6
	gwl_num = 2
	for i in range(event_num):
		event = Event(name = f'{event_name}_{i}', time = str(i) + '.0us')
		event.save()
	for i in range(plane_num):
		for j in range(gwl_num):
			signal = Signal(index = i * gwl_num + j + 1, plane = i, alias = f'gwl_{j}',
				  		 	path = f'xarray.xplane{i}.gwl[{j}]')
			signal.save()
	for signal in Signal.objects.all():
		if signal.alias == 'gwl_0':
			signal.cell_set.create(bias = 'gnd', ref = 0.0, sim = 0.03, color = 'green')
			signal.cell_set.create(bias = bias_name + '_pgr0', ref = 4.8, sim = 3.5, color = 'orange')
			signal.cell_set.create(bias = bias_name + '_pgr0', ref = 7.8, sim = 7.9, color = 'green')
			signal.cell_set.create(bias = bias_name + '_pgr0', ref = 7.8, sim = 8.2, color = 'green')
			signal.cell_set.create(bias = bias_name + '_pgr1', ref = 3.8, sim = 4.5, color = 'red')
			signal.cell_set.create(bias = 'gnd', ref = 0.0, sim = 0.25, color = 'yellow')
		else:
			signal.cell_set.create(bias = 'gnd', ref = 0.0, sim = 0.02, color = 'green')
			signal.cell_set.create(bias = bias_name + '_pgr0', ref = 4.5, sim = 4.3, color = 'green')
			signal.cell_set.create(bias = 'vwlrv_pgr0', ref = 6.5, sim = 6.1, color = 'yellow')
			signal.cell_set.create(bias = 'vwlrv_pgr0', ref = 6.5, sim = 6.6, color = 'green')
			signal.cell_set.create(bias = bias_name + '_pgr0', ref = 3.8, sim = 3.3, color = 'yellow', waive = True)
			signal.cell_set.create(bias = 'gnd', ref = 0.0, sim = 0.15, color = 'green')

# ---------------------------------------------------------------------
# main program
# ---------------------------------------------------------------------
vectors = {'lprd_p0': ['rd_final', 'vpass'],
		   'qlcpgm_p0': ['pgm_final','vsgdrv'],
		   'erase_ev_allpln': ['ev_final','vpass2']}

for vector in vectors:
	gen_report_data(vector)
