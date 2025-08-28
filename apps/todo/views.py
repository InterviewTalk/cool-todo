from rest_framework import viewsets, filters
from .models import Task
from .serializers import TaskSerializer
from rest_framework.permissions import AllowAny

class TaskViewSet(viewsets.ModelViewSet):
	queryset = Task.objects.all()
	serializer_class = TaskSerializer
	permission_classes = [AllowAny]
	filter_backends = [filters.OrderingFilter]
	ordering_fields = ['created_at', 'title', 'due_date']

	def get_queryset(self):
		query_set = super().get_queryset()
		return query_set
		