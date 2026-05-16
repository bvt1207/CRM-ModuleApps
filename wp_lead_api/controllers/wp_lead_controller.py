# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request
import json
import logging

_logger = logging.getLogger(__name__)

class WpLeadController(http.Controller):

    @http.route('/wp/leads/create', type='http', auth='public', methods=['POST'], csrf=False)
    def create_wp_lead(self, **kwargs):
        try:
            # --- 1. Đọc raw body ---
            raw_data = request.httprequest.data.decode('utf-8').strip()
            if not raw_data:
                return http.Response(
                    json.dumps({"status": "error", "message": "Empty body"}),
                    status=400,
                    content_type="application/json"
                )

            # --- 2. Parse JSON ---
            try:
                data = json.loads(raw_data)
            except json.JSONDecodeError:
                return http.Response(
                    json.dumps({"status": "error", "message": "Invalid JSON"}),
                    status=400,
                    content_type="application/json"
                )

            # --- 3. Extract fields ---
            name = data.get("name") or "Lead from WordPress"
            phone = data.get("phone") or ""
            email = data.get("email") or ""
            description = (
                data.get("description")
                or data.get("note")
                or data.get("message")
                or ""
            )

            # --- 4. Tạo lead ---
            lead = request.env["crm.lead"].sudo().create({
                "name": name,
                "contact_name": name,
                "phone": phone,
                "email_from": email,
                "description": description,
                "type": "lead",
            })

            # --- Log ---
            _logger.info(" Lead created from WP: %s", lead.id)

            # --- 5. Response JSON ---
            return http.Response(
                json.dumps({"status": "success", "id": lead.id}),
                status=200,
                content_type="application/json"
            )

        except Exception as e:
            _logger.exception(" Error WP Lead")
            return http.Response(
                json.dumps({"status": "error", "message": str(e)}),
                status=500,
                content_type="application/json"
            )
