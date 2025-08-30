from django import template

register = template.Library()

@register.simple_tag

def get_cell_idx(i, j, event_num):
	return int(i * event_num + j)
