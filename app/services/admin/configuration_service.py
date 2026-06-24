from ...extensions import db
from ...models.system_setting import SystemSetting
from ...models.configuration_change import ConfigurationChange


class ConfigurationService:
    """Manages application and platform configuration settings."""

    @staticmethod
    def get_setting(key: str):
        return SystemSetting.query.filter_by(key=key, active=True).first()

    @staticmethod
    def set_setting(key: str, value: str, description: str | None = None, category: str | None = None, metadata: dict | None = None, updated_by_id: int | None = None):
        setting = SystemSetting.query.filter_by(key=key).first()
        old_value = setting.value if setting else None

        if setting:
            setting.value = value
            setting.description = description if description is not None else setting.description
            setting.category = category if category is not None else setting.category
            setting.metadata = metadata if metadata is not None else setting.metadata
            setting.updated_by_id = updated_by_id
        else:
            setting = SystemSetting(
                key=key,
                value=value,
                description=description,
                category=category,
                metadata=metadata or {},
                updated_by_id=updated_by_id,
                active=True,
            )
            db.session.add(setting)

        change = ConfigurationChange(
            setting_key=key,
            old_value=old_value,
            new_value=value,
            changed_by_id=updated_by_id,
            metadata=metadata or {},
        )
        db.session.add(change)
        db.session.commit()
        return setting

    @staticmethod
    def list_settings(category: str | None = None):
        query = SystemSetting.query.filter_by(active=True)
        if category:
            query = query.filter_by(category=category)
        return query.order_by(SystemSetting.key).all()

    @staticmethod
    def deactivate_setting(key: str):
        setting = SystemSetting.query.filter_by(key=key).first()
        if not setting:
            raise ValueError(f'SystemSetting with key {key} not found.')
        setting.active = False
        db.session.commit()
        return setting
