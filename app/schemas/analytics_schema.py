"""Analytics & Dashboard schemas."""

from marshmallow import Schema, fields, validate


class AnalyticsMetricSchema(Schema):
    """Analytics metric serialization and validation."""

    id = fields.Integer(dump_only=True)
    metric_name = fields.String(required=True)
    metric_category = fields.String(allow_none=True)
    value = fields.Float(allow_none=True)
    unit = fields.String(allow_none=True)
    recorded_at = fields.DateTime(required=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'metric_name', 'metric_category', 'value', 'unit', 'recorded_at', 'metadata', 'created_at')


class AnalyticsReportSchema(Schema):
    """Analytics report serialization and validation."""

    id = fields.Integer(dump_only=True)
    title = fields.String(required=True)
    report_type = fields.String(required=True)
    date_range_start = fields.Date(required=True)
    date_range_end = fields.Date(required=True)
    summary = fields.String(allow_none=True)
    data = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'title', 'report_type', 'date_range_start', 'date_range_end', 'summary', 'data', 'created_at')


class PredictionScoreSchema(Schema):
    """Prediction score serialization and validation."""

    id = fields.Integer(dump_only=True)
    cow_id = fields.Integer(required=True)
    prediction_type = fields.String(required=True)
    score = fields.Float(required=True)
    confidence = fields.Float(allow_none=True)
    predicted_at = fields.DateTime(required=True)
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'cow_id', 'prediction_type', 'score', 'confidence', 'predicted_at', 'metadata', 'created_at')


class AnimalRankingSchema(Schema):
    """Animal ranking serialization and validation."""

    id = fields.Integer(dump_only=True)
    cow_id = fields.Integer(required=True)
    ranking_category = fields.String(required=True)
    rank = fields.Integer(allow_none=True)
    score = fields.Float(allow_none=True)
    ranked_at = fields.DateTime(required=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'cow_id', 'ranking_category', 'rank', 'score', 'ranked_at', 'created_at')


class FarmScorecardSchema(Schema):
    """Farm scorecard serialization and validation."""

    id = fields.Integer(dump_only=True)
    farm_id = fields.Integer(required=True)
    scorecard_date = fields.Date(required=True)
    overall_score = fields.Float(allow_none=True)
    metrics = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'farm_id', 'scorecard_date', 'overall_score', 'metrics', 'created_at')


class TimeSeriesAnalyticSchema(Schema):
    """Time series analytic data serialization and validation."""

    id = fields.Integer(dump_only=True)
    metric_name = fields.String(required=True)
    timestamp = fields.DateTime(required=True)
    value = fields.Float(allow_none=True)
    aggregation_type = fields.String(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'metric_name', 'timestamp', 'value', 'aggregation_type', 'created_at')
