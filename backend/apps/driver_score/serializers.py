from rest_framework import serializers

from apps.driver_score.models import Complaint


class ComplaintSerializer(serializers.ModelSerializer):
    class Meta:
        model = Complaint
        fields = "__all__"
        read_only_fields = ["created_at"]


class DriverScoreSerializer(serializers.Serializer):
    driverId = serializers.IntegerField()
    driverName = serializers.CharField()
    avgRating = serializers.FloatField()
    complaintCount = serializers.IntegerField()
    comprehensiveScore = serializers.FloatField()
    needsTalk = serializers.BooleanField()
