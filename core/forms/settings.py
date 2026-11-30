from flask_wtf import FlaskForm
from wtforms import SubmitField
from core.models.settings import Setting
from core.models.settings import SettingCategory as SettingCategoryModel
from core.utils.settings import SettingCategory
from core.extensions import db

def create_settings_form(category: SettingCategory):
    """
    Create a dynamic WTForms form based on the registered settings for a given category.
    :param category: The settings category for which to create the form.
    :return: A dynamically generated WTForms form class.
    """

    class DynamicSettingsForm(FlaskForm):
        submit = SubmitField('Save Changes', name=category.name + '_submit', render_kw={"class": "fd-btn fd-btn-secondary fd-btn-sm"})

    for setting in category.settings:
        field = setting.field
        existing_setting = Setting.query.filter_by(key=setting.key).first()
        if existing_setting:
            field.default = existing_setting.value
            field.data = existing_setting.value
        else:
            category_row = SettingCategoryModel.query.filter_by(name=category.name).first()
            if category_row is None:
                category_row = SettingCategoryModel(
                    name=category.name,
                    nice_name=category.nice_name,
                    description=category.description,
                )
                db.session.add(category_row)
                db.session.commit()

            new_setting = Setting(
                key=setting.key,
                name=setting.name,
                value=setting.value,
                category_name=category.name,
            )
            db.session.add(new_setting)
            db.session.commit()
            field.default = setting.value

        setattr(DynamicSettingsForm, setting.key, field)

    return DynamicSettingsForm()