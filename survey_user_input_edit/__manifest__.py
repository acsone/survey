# Copyright 2026 ApyCod - Pierre Verkest
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Survey user input edit",
    "summary": "Allow respondents to modify their submitted survey responses",
    "version": "19.0.1.0.0",
    "development_status": "Beta",
    "category": "Marketing/Survey",
    "website": "https://github.com/OCA/survey",
    "author": "Apycod, Tecnativa, Odoo Community Association (OCA)",
    "maintainers": ["petrus-v"],
    "license": "AGPL-3",
    "depends": ["survey"],
    "data": [
        "views/survey_survey_views.xml",
        "views/survey_templates.xml",
    ],
    "assets": {
        "web.assets_tests": [
            "survey_user_input_edit/static/tests/tours/*.js",
        ],
    },
    "installable": True,
}
