from datetime import datetime, date, timedelta

from ...extensions import db
from ...models.milking_session import MilkingSession
from ...models.milk_quality import MilkQuality
from ...models.production_record import ProductionRecord
from ...models.cow import Cow


class ProductionAnalyticsService:
    """Service for production analytics and aggregation. Placeholder methods prepare data for future insights."""

    @classmethod
    def generate_daily_production_summary(cls, summary_date: date | None = None):
        """Generate aggregated production data for all animals on a date."""

        summary_date = summary_date or date.today()
        cows = Cow.query.filter_by(active=True).all()

        for cow in cows:
            morning_sessions = MilkingSession.query.filter_by(
                cow_id=cow.id,
                session_date=summary_date,
                shift='morning',
                status='completed',
            ).all()

            evening_sessions = MilkingSession.query.filter_by(
                cow_id=cow.id,
                session_date=summary_date,
                shift='evening',
                status='completed',
            ).all()

            morning_yield = sum(s.yield_liters for s in morning_sessions if s.yield_liters) or 0.0
            evening_yield = sum(s.yield_liters for s in evening_sessions if s.yield_liters) or 0.0
            total_yield = morning_yield + evening_yield

            all_quality = MilkQuality.query.filter(
                MilkQuality.milking_session_id.in_([s.id for s in morning_sessions + evening_sessions]),
            ).all()

            avg_fat = None
            avg_protein = None
            avg_lactose = None
            avg_snf = None
            avg_density = None

            if all_quality:
                fat_values = [q.fat_percentage for q in all_quality if q.fat_percentage is not None]
                protein_values = [q.protein_percentage for q in all_quality if q.protein_percentage is not None]
                lactose_values = [q.lactose_percentage for q in all_quality if q.lactose_percentage is not None]
                snf_values = [q.snf_percentage for q in all_quality if q.snf_percentage is not None]
                density_values = [q.density for q in all_quality if q.density is not None]

                avg_fat = sum(fat_values) / len(fat_values) if fat_values else None
                avg_protein = sum(protein_values) / len(protein_values) if protein_values else None
                avg_lactose = sum(lactose_values) / len(lactose_values) if lactose_values else None
                avg_snf = sum(snf_values) / len(snf_values) if snf_values else None
                avg_density = sum(density_values) / len(density_values) if density_values else None

            quality_status = 'normal'
            if any(q.quality_status == 'flag' for q in all_quality):
                quality_status = 'flag'

            existing_record = ProductionRecord.query.filter_by(cow_id=cow.id, record_date=summary_date).first()

            if existing_record:
                existing_record.morning_yield_liters = morning_yield
                existing_record.evening_yield_liters = evening_yield
                existing_record.total_daily_yield_liters = total_yield
                existing_record.avg_fat_percentage = avg_fat
                existing_record.avg_protein_percentage = avg_protein
                existing_record.avg_lactose_percentage = avg_lactose
                existing_record.avg_snf_percentage = avg_snf
                existing_record.avg_density = avg_density
                existing_record.quality_status = quality_status
            else:
                record = ProductionRecord(
                    cow_id=cow.id,
                    record_date=summary_date,
                    morning_yield_liters=morning_yield,
                    evening_yield_liters=evening_yield,
                    total_daily_yield_liters=total_yield,
                    avg_fat_percentage=avg_fat,
                    avg_protein_percentage=avg_protein,
                    avg_lactose_percentage=avg_lactose,
                    avg_snf_percentage=avg_snf,
                    avg_density=avg_density,
                    quality_status=quality_status,
                )
                db.session.add(record)

        db.session.commit()
        return len(cows)

    @classmethod
    def get_production_trend(cls, cow_id: int, days: int = 30):
        """Retrieve production trend data for an animal. Foundation for future trend analysis."""

        from_date = date.today() - timedelta(days=days)
        records = ProductionRecord.query.filter(
            ProductionRecord.cow_id == cow_id,
            ProductionRecord.record_date >= from_date,
        ).order_by(ProductionRecord.record_date).all()

        return {
            'cow_id': cow_id,
            'period_days': days,
            'records': [
                {
                    'date': r.record_date,
                    'morning_yield': r.morning_yield_liters,
                    'evening_yield': r.evening_yield_liters,
                    'total_yield': r.total_daily_yield_liters,
                    'avg_fat': r.avg_fat_percentage,
                    'avg_protein': r.avg_protein_percentage,
                }
                for r in records
            ],
        }

    @classmethod
    def rank_animals_by_yield(cls, from_date: date | None = None, to_date: date | None = None, limit: int = 20):
        """Rank animals by average daily yield. Placeholder for future ranking logic and dashboards."""

        from_date = from_date or date.today() - timedelta(days=30)
        to_date = to_date or date.today()

        query = db.session.query(
            Cow.id,
            Cow.animal_id,
            db.func.avg(ProductionRecord.total_daily_yield_liters).label('avg_yield'),
            db.func.count(ProductionRecord.id).label('record_count'),
        ).join(ProductionRecord, Cow.id == ProductionRecord.cow_id).filter(
            ProductionRecord.record_date.between(from_date, to_date),
            Cow.active == True,
        ).group_by(Cow.id, Cow.animal_id).order_by(db.func.avg(ProductionRecord.total_daily_yield_liters).desc()).limit(
            limit,
        )

        return [
            {
                'cow_id': row.id,
                'animal_id': row.animal_id,
                'avg_daily_yield': row.avg_yield,
                'record_count': row.record_count,
            }
            for row in query.all()
        ]

    @classmethod
    def calculate_lactation_curve(cls, cow_id: int):
        """Calculate lactation curve for an animal. Placeholder for future lactation analysis."""

        records = ProductionRecord.query.filter_by(cow_id=cow_id).order_by(ProductionRecord.record_date).all()

        if not records:
            return {
                'cow_id': cow_id,
                'status': 'no_data',
                'message': 'No production records available for lactation curve calculation.',
            }

        yield_trend = [r.total_daily_yield_liters for r in records if r.total_daily_yield_liters]

        return {
            'cow_id': cow_id,
            'status': 'placeholder',
            'message': 'Lactation curve calculation placeholder. Future implementation will include curve fitting.',
            'total_records': len(records),
            'yield_trend_length': len(yield_trend),
        }

    @classmethod
    def get_production_summary_for_cow(cls, cow_id: int, from_date: date | None = None, to_date: date | None = None):
        """Get aggregated production summary for a single animal over a period."""

        from_date = from_date or date.today() - timedelta(days=30)
        to_date = to_date or date.today()

        records = ProductionRecord.query.filter(
            ProductionRecord.cow_id == cow_id,
            ProductionRecord.record_date.between(from_date, to_date),
        ).all()

        if not records:
            return {
                'cow_id': cow_id,
                'period': f'{from_date} to {to_date}',
                'status': 'no_data',
            }

        yields = [r.total_daily_yield_liters for r in records if r.total_daily_yield_liters]
        fats = [r.avg_fat_percentage for r in records if r.avg_fat_percentage is not None]
        proteins = [r.avg_protein_percentage for r in records if r.avg_protein_percentage is not None]

        return {
            'cow_id': cow_id,
            'period': f'{from_date} to {to_date}',
            'total_records': len(records),
            'total_yield_liters': sum(yields),
            'avg_daily_yield_liters': sum(yields) / len(yields) if yields else 0.0,
            'min_daily_yield_liters': min(yields) if yields else None,
            'max_daily_yield_liters': max(yields) if yields else None,
            'avg_fat_percentage': sum(fats) / len(fats) if fats else None,
            'avg_protein_percentage': sum(proteins) / len(proteins) if proteins else None,
        }
