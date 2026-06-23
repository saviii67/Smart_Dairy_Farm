"""Scheduling & Task Management schemas."""

from marshmallow import Schema, fields, validate


class TaskSchema(Schema):
    """Task serialization and validation."""

    id = fields.Integer(dump_only=True)
    title = fields.String(required=True, validate=validate.Length(min=1, max=200))
    description = fields.String(allow_none=True)
    assigned_to_id = fields.Integer(allow_none=True)
    due_date = fields.Date(allow_none=True)
    priority = fields.String(allow_none=True, validate=validate.OneOf(['low', 'medium', 'high']))
    status = fields.String(default='pending', validate=validate.OneOf(['pending', 'in-progress', 'completed', 'cancelled']))
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'title', 'description', 'assigned_to_id', 'due_date', 'priority', 'status', 'metadata', 'created_at', 'updated_at')


class StaffScheduleSchema(Schema):
    """Staff schedule serialization and validation."""

    id = fields.Integer(dump_only=True)
    user_id = fields.Integer(required=True)
    role_id = fields.Integer(allow_none=True)
    schedule_date = fields.Date(required=True)
    shift_name = fields.String(required=True)
    start_time = fields.Time(required=True)
    end_time = fields.Time(required=True)
    status = fields.String(default='scheduled', validate=validate.OneOf(['scheduled', 'completed', 'cancelled']))
    notes = fields.String(allow_none=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'user_id', 'role_id', 'schedule_date', 'shift_name', 'start_time', 'end_time', 'status', 'notes', 'created_at', 'updated_at')


class MaintenanceScheduleSchema(Schema):
    """Maintenance scheduling serialization and validation."""

    id = fields.Integer(dump_only=True)
    asset_id = fields.Integer(allow_none=True)
    maintenance_type = fields.String(required=True)
    scheduled_date = fields.Date(required=True)
    frequency = fields.String(allow_none=True)
    status = fields.String(default='scheduled', validate=validate.OneOf(['scheduled', 'in-progress', 'completed']))
    metadata = fields.Dict(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'asset_id', 'maintenance_type', 'scheduled_date', 'frequency', 'status', 'metadata', 'created_at')


class ReminderSchema(Schema):
    """Reminder notification serialization and validation."""

    id = fields.Integer(dump_only=True)
    user_id = fields.Integer(required=True)
    reminder_type = fields.String(required=True)
    message = fields.String(allow_none=True)
    reminder_date = fields.Date(required=True)
    reminder_time = fields.Time(allow_none=True)
    acknowledged = fields.Boolean(default=False)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'user_id', 'reminder_type', 'message', 'reminder_date', 'reminder_time', 'acknowledged', 'created_at')


class AttendanceSchema(Schema):
    """Staff attendance serialization and validation."""

    id = fields.Integer(dump_only=True)
    user_id = fields.Integer(required=True)
    attendance_date = fields.Date(required=True)
    check_in_time = fields.Time(allow_none=True)
    check_out_time = fields.Time(allow_none=True)
    status = fields.String(default='absent', validate=validate.OneOf(['present', 'absent', 'late', 'excused']))
    notes = fields.String(allow_none=True)
    created_at = fields.DateTime(dump_only=True)

    class Meta:
        fields = ('id', 'user_id', 'attendance_date', 'check_in_time', 'check_out_time', 'status', 'notes', 'created_at')
