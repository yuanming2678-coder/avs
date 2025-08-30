from django.db import models

# ---------------------------------------------------------------------
# Class: Event
# ---------------------------------------------------------------------
class Event(models.Model):
	name = models.CharField(max_length = 25)
	time = models.CharField(max_length = 15)
	
	def __str__(self):
		return self.name

# ---------------------------------------------------------------------
# Class: Signal
# ---------------------------------------------------------------------
class Signal(models.Model):
	index = models.IntegerField()
	plane = models.IntegerField()
	alias = models.CharField(max_length = 25)
	path = models.CharField(max_length = 200)

	def __str__(self):
		return self.path

# ---------------------------------------------------------------------
# Class: Cell
# ---------------------------------------------------------------------
class Cell(models.Model):
	signal = models.ForeignKey(Signal, on_delete = models.CASCADE)
	bias = models.CharField(max_length = 25)
	ref = models.FloatField()
	sim	= models.FloatField()
	color = models.CharField(max_length = 15)
	waive = models.BooleanField(default = False)
	reason = models.CharField(max_length = 150, default = '')

	def __str__(self):
		return self.bias
