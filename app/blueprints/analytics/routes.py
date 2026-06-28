from flask import jsonify, request
from . import bp
from ...services.analytics.dashboard_service import DashboardService
from ...services.analytics.prediction_service import PredictionService
from ...services.analytics.ranking_service import RankingService
from ...services.analytics.scorecard_service import ScorecardService
from ...services.analytics.time_series_service import TimeSeriesAnalyticsService


@bp.route('/analytics/dashboards', methods=['GET'])
def list_dashboards():
    return jsonify([
        {
            "name": "Milk Production Dashboard",
            "status": "active"
        },
        {
            "name": "Health Monitoring Dashboard",
            "status": "active"
        }
    ])


@bp.route('/analytics/dashboards', methods=['POST'])
def create_dashboard():
    payload = request.json or {}

    summary = DashboardService.get_dashboard_summary()

    return jsonify({
        "message": "Dashboard generated",
        "dashboard": summary,
    }), 201

from ...models.analytics_metric import AnalyticsMetric
@bp.route('/analytics/metrics', methods=['GET'])
def list_metrics():
    metrics = AnalyticsMetric.query.all()

    return jsonify([
        {
          "id": metric.id,
          "name": metric.metric_name,
          "type": metric.metric_type,
          "value": metric.metric_value,
          "period_start": metric.period_start,
          "period_end": metric.period_end
        }
        for metric in metrics
    ])


@bp.route('/analytics/reports', methods=['POST'])
def generate_analytics_report():
    payload = request.json or {}

    scorecard = ScorecardService.create_farm_scorecard()

    return jsonify({
        "message": "Analytics report generated",
        "report": {
            "id": scorecard.id,
            "overall_score": scorecard.overall_score,
            "health_score": scorecard.health_score,
            "productivity_score": scorecard.productivity_score,
            "scorecard_period": scorecard.scorecard_period,
        }
    }), 201

@bp.route("/reports/latest", methods=["GET"])
def get_latest_report():
    scorecard = ScorecardService.get_latest_scorecard()

    if not scorecard:
        return {"message": "No scorecards found"}, 404

    return {
        "id": scorecard.id,
        "overall_score": scorecard.overall_score,
        "health_score": scorecard.health_score,
        "productivity_score": scorecard.productivity_score,
        "reproductive_efficiency_score": scorecard.reproductive_efficiency_score,
        "sustainability_score": scorecard.sustainability_score,
        "period": scorecard.scorecard_period,
        "created_at": scorecard.created_at.isoformat(),
    }, 200

@bp.route("/reports/history", methods=["GET"])
def get_scorecard_history():
    history = ScorecardService.get_scorecard_history()

    return {
        "count": len(history),
        "reports": [
            {
                "id": s.id,
                "overall_score": s.overall_score,
                "health_score": s.health_score,
                "productivity_score": s.productivity_score,
                "period": s.scorecard_period,
                "created_at": s.created_at.isoformat(),
            }
            for s in history
        ],
    }, 200

@bp.route("/analytics/predictions", methods=["POST"])
def generate_prediction():
    data = request.json or {}

    cow_id = data.get("cow_id")
    prediction_type = data.get("prediction_type")

    if prediction_type == "disease_risk":
        result = PredictionService.score_disease_risk(cow_id)

    elif prediction_type == "mastitis_risk":
        result = PredictionService.score_mastitis_risk(cow_id)

    else:
        return {
            "message": "Invalid prediction type"
        }, 400

    PredictionService.create_prediction_score(
        cow_id=cow_id,
        prediction_type=prediction_type,
        score=result["score"],
        risk_level=result["risk_level"],
    )

    return {
        "message": "Prediction generated",
        "prediction": result
    }, 201

@bp.route("/analytics/rankings/milk", methods=["GET"])
def milk_rankings():
    rankings = RankingService.calculate_milk_yield_ranking()

    return {
        "count": len(rankings),
        "rankings": rankings,
    }, 200


@bp.route("/analytics/rankings/health", methods=["GET"])
def health_rankings():
    rankings = RankingService.calculate_health_ranking()

    return {
        "count": len(rankings),
        "rankings": rankings,
    }, 200


@bp.route("/analytics/rankings/productivity", methods=["GET"])
def productivity_rankings():
    rankings = RankingService.calculate_productivity_ranking()

    return {
        "count": len(rankings),
        "rankings": rankings,
    }, 200


@bp.route("/analytics/breed-comparison", methods=["GET"])
def breed_comparison():
    return {
        "comparison": RankingService.compare_breed_performance()
    }, 200


@bp.route("/analytics/yield-comparison", methods=["GET"])
def yield_comparison():
    return {
        "comparison": RankingService.compare_yield_performance()
    }, 200

@bp.route("/analytics/timeseries/milk", methods=["GET"])
def milk_timeseries():
    data = TimeSeriesAnalyticsService.calculate_milk_production_trend()

    return {
        "count": len(data),
        "trend": data,
    }, 200

@bp.route("/analytics/timeseries/feed", methods=["GET"])
def feed_timeseries():
    data = TimeSeriesAnalyticsService.calculate_feed_consumption_trend()

    return {
        "count": len(data),
        "trend": data,
    }, 200

@bp.route("/analytics/timeseries/health", methods=["GET"])
def health_timeseries():
    data = TimeSeriesAnalyticsService.calculate_health_event_trend()

    return {
        "count": len(data),
        "trend": data,
    }, 200

@bp.route("/analytics/timeseries/dashboard", methods=["GET"])
def dashboard_timeseries():
    return {
        "milk": TimeSeriesAnalyticsService.calculate_milk_production_trend(),
        "feed": TimeSeriesAnalyticsService.calculate_feed_consumption_trend(),
        "health": TimeSeriesAnalyticsService.calculate_health_event_trend(),
    }, 200
    
       
