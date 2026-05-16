from odoo import http
from odoo.http import request
import json

class CreditLimitController(http.Controller):

    @http.route('/api/create_order_checked', type='http', auth='public', methods=['POST'], csrf=False)
    def create_order_with_check(self, **kwargs):
        try:
            # 1. Đọc dữ liệu đầu vào
            data = json.loads(request.httprequest.data or '{}')
            partner_id = data.get('partner_id')
            lines = data.get('lines') # Danh sách sản phẩm: [{'product_id': 10, 'qty': 2}, ...]
            
            if not partner_id or not lines:
                return request.make_response(json.dumps({'error': 'Thiếu thông tin Khách hàng hoặc Sản phẩm'}))

            # 2. Kiểm tra Khách hàng
            partner = request.env['res.partner'].sudo().browse(partner_id)
            if not partner.exists():
                return request.make_response(json.dumps({'error': 'Khách hàng không tồn tại'}))

            # 3. Tính toán Tổng tiền đơn hàng (Dựa trên giá Odoo)
            total_amount = 0
            order_lines_command = []
            
            for line in lines:
                p_id = line.get('product_id')
                qty = line.get('qty', 1)
                
                # Lấy sản phẩm từ kho để xem giá chuẩn
                product = request.env['product.product'].sudo().browse(p_id)
                if not product.exists():
                    return request.make_response(json.dumps({'error': f'Sản phẩm ID {p_id} không tồn tại'}))
                
                # Tính tiền: Giá niêm yết * Số lượng
                line_total = product.list_price * qty
                total_amount += line_total
                
                # Chuẩn bị dòng đơn hàng (Ghi đè thuế = 0 để dễ tính toán demo)
                order_lines_command.append((0, 0, {
                    'product_id': p_id,
                    'product_uom_qty': qty,
                    'price_unit': product.list_price,
                    'tax_ids': [(6, 0, [])] # Bỏ thuế cho đơn giản
                }))

            # 4. Kiểm tra Hạn mức Tín dụng (Với tổng tiền vừa tính được)
            # Hàm check_credit_allowed nằm bên models/res_partner_credit.py
            is_allowed, message = partner.check_credit_allowed(total_amount)

            if not is_allowed:
                return request.make_response(
                    json.dumps({
                        'status': 'blocked',
                        'total_attempted': total_amount,
                        'message': message
                    }),
                    headers=[('Content-Type', 'application/json')]
                )

            # 5. Tạo đơn hàng (Nếu đủ điều kiện)
            vals = {
                'partner_id': partner_id,
                'state': 'draft',
                'note': f'Đơn hàng API. Tổng trị giá: {total_amount:,.0f}',
                'order_line': order_lines_command
            }
            
            order = request.env['sale.order'].sudo().create(vals)

            return request.make_response(
                json.dumps({
                    'status': 'success',
                    'order_id': order.id,
                    'order_name': order.name,
                    'total_amount': total_amount,
                    'message': 'Tạo đơn thành công! Tín dụng hợp lệ.'
                }),
                headers=[('Content-Type', 'application/json')]
            )

        except Exception as e:
            return request.make_response(json.dumps({'error': str(e)}))