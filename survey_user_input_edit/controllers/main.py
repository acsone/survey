# Copyright 2026 ApyCod - Pierre Verkest
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import http
from odoo.http import request

from odoo.addons.survey.controllers.main import Survey


class SurveyEdit(Survey):
    @http.route(
        "/survey/start/<string:survey_token>", type="http", auth="public", website=True
    )
    def survey_start(self, survey_token, answer_token=None, email=False, **post):
        if not answer_token:
            answer_token = request.cookies.get(f"survey_{survey_token}")

        access_data = self._get_access_data(
            survey_token, answer_token, ensure_token=False
        )

        if bool(answer_token) and access_data["validity_code"] in (
            "answer_wrong_user",
            "token_wrong",
        ):
            access_data = self._get_access_data(survey_token, None, ensure_token=False)
            answer_token = None

        if access_data["validity_code"] is not True:
            return self._redirect_with_error(access_data, access_data["validity_code"])

        survey_sudo = access_data["survey_sudo"]
        answer_sudo = access_data["answer_sudo"]

        if (
            not answer_sudo
            and survey_sudo.allow_editing
            and not request.env.user._is_public()
        ):
            answer_sudo = (
                self.env["survey.user_input"]
                .sudo()
                .search(
                    [
                        ("survey_id", "=", survey_sudo.id),
                        ("partner_id", "=", request.env.user.partner_id.id),
                        ("test_entry", "=", False),
                    ],
                    order="create_date desc",
                    limit=1,
                )
            )

        if (
            answer_sudo
            and survey_sudo.allow_editing
            and answer_sudo.state == "done"
            and post.get("edit")
        ):
            answer_sudo.action_reopen_for_edition()

        if answer_sudo and not answer_token:
            answer_token = answer_sudo.access_token

        return super().survey_start(
            survey_token, answer_token=answer_token, email=email, **post
        )

    @http.route(
        [
            "/survey/<string:survey_token>",
            "/survey/<string:survey_token>/<string:answer_token>",
        ],
        type="http",
        auth="public",
        website=True,
    )
    def survey_display_page(self, survey_token, answer_token=None, **post):
        if post.get("edit"):
            if not answer_token:
                answer_token = request.cookies.get(f"survey_{survey_token}")
            if answer_token:
                return request.redirect(
                    f"/survey/start/{survey_token}?answer_token={answer_token}&edit=1"
                )
        return super().survey_display_page(
            survey_token, answer_token=answer_token, **post
        )
