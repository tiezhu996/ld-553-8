from django.db.models import Avg, Count, Q

from apps.driver_score.models import Complaint
from apps.orders.models import TripOrder
from apps.users.models import User

TALK_THRESHOLD = 60.0
RATING_WEIGHT = 0.7
COMPLAINT_PENALTY = 5.0


class DriverScoreService:
    @staticmethod
    def list_scores(filters: dict | None = None) -> list[dict]:
        drivers = User.objects.filter(role="DRIVER")
        if filters:
            if min_score := filters.get("minScore"):
                pass
            if max_score := filters.get("maxScore"):
                pass
            if needs_talk := filters.get("needsTalk"):
                pass

        results = []
        for driver in drivers:
            score_data = DriverScoreService._compute_driver_score(driver)
            if filters:
                if (min_score := filters.get("minScore")) is not None and score_data["comprehensiveScore"] < float(min_score):
                    continue
                if (max_score := filters.get("maxScore")) is not None and score_data["comprehensiveScore"] > float(max_score):
                    continue
                if (needs_talk := filters.get("needsTalk")) is not None:
                    want_talk = needs_talk.lower() in ("true", "1", "yes")
                    if score_data["needsTalk"] != want_talk:
                        continue
            results.append(score_data)
        results.sort(key=lambda x: x["comprehensiveScore"])
        return results

    @staticmethod
    def get_score(driver_id: int) -> dict | None:
        try:
            driver = User.objects.get(id=driver_id, role="DRIVER")
        except User.DoesNotExist:
            return None
        return DriverScoreService._compute_driver_score(driver)

    @staticmethod
    def _compute_driver_score(driver: User) -> dict:
        rating_agg = TripOrder.objects.filter(
            vehicle__driver=driver, rating__isnull=False
        ).aggregate(avg=Avg("rating"), count=Count("id"))

        avg_rating = rating_agg["avg"] or 0.0
        rating_count = rating_agg["count"] or 0

        complaint_count = Complaint.objects.filter(driver=driver).count()

        rating_score = (avg_rating / 5.0) * 100.0 if rating_count > 0 else 0.0
        complaint_penalty = complaint_count * COMPLAINT_PENALTY
        comprehensive_score = max(0.0, round(rating_score * RATING_WEIGHT + (100.0 - complaint_penalty) * (1 - RATING_WEIGHT), 1))
        if rating_count == 0 and complaint_count == 0:
            comprehensive_score = 0.0

        return {
            "driverId": driver.id,
            "driverName": driver.get_full_name() or driver.username,
            "avgRating": round(avg_rating, 1),
            "complaintCount": complaint_count,
            "comprehensiveScore": comprehensive_score,
            "needsTalk": comprehensive_score > 0 and comprehensive_score < TALK_THRESHOLD,
        }

    @staticmethod
    def dashboard_stats() -> dict:
        scores = DriverScoreService.list_scores()
        valid_scores = [s for s in scores if s["comprehensiveScore"] > 0]
        avg_score = round(sum(s["comprehensiveScore"] for s in valid_scores) / len(valid_scores), 1) if valid_scores else 0.0
        talk_count = sum(1 for s in scores if s["needsTalk"])
        return {"avgDriverScore": avg_score, "talkCount": talk_count}
