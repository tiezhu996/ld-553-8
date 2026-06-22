from rest_framework import response, viewsets
from rest_framework.decorators import action

from apps.common.permissions import IsOperatorOrAdmin
from apps.driver_score.models import Complaint
from apps.driver_score.serializers import ComplaintSerializer, DriverScoreSerializer
from apps.driver_score.services import DriverScoreService


class ComplaintViewSet(viewsets.ModelViewSet):
    serializer_class = ComplaintSerializer
    permission_classes = [IsOperatorOrAdmin]

    def get_queryset(self):
        queryset = Complaint.objects.select_related("driver", "order")
        if driver_id := self.request.query_params.get("driver"):
            queryset = queryset.filter(driver_id=driver_id)
        if complaint_type := self.request.query_params.get("type"):
            queryset = queryset.filter(type=complaint_type)
        return queryset


class DriverScoreViewSet(viewsets.ViewSet):
    permission_classes = [IsOperatorOrAdmin]

    def list(self, request):
        filters = {
            "minScore": request.query_params.get("minScore"),
            "maxScore": request.query_params.get("maxScore"),
            "needsTalk": request.query_params.get("needsTalk"),
        }
        filters = {k: v for k, v in filters.items() if v is not None}
        scores = DriverScoreService.list_scores(filters or None)
        return response.Response(DriverScoreSerializer(scores, many=True).data)

    def retrieve(self, request, pk=None):
        score = DriverScoreService.get_score(pk)
        if score is None:
            return response.Response(status=404)
        return response.Response(DriverScoreSerializer(score).data)

    @action(detail=False, methods=["get"], url_path="stats")
    def stats(self, request):
        return response.Response(DriverScoreService.dashboard_stats())
