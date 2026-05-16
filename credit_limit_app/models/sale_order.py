from odoo import models, api, _
from odoo.exceptions import ValidationError

class SaleOrderCreditCheck(models.Model):
    _inherit = 'sale.order' # Kế thừa bảng Đơn hàng

    # Ghi đè hàm action_confirm (Hàm này chạy khi bấm nút Confirm/Xác nhận)
    def action_confirm(self):
        for order in self:
            # 1. Lấy tổng tiền của đơn hàng đang chuẩn bị xác nhận
            amount_to_check = order.amount_total
            
            # 2. Gọi lại hàm kiểm tra mà chúng ta đã viết bên res.partner
            # (Tái sử dụng logic cũ để code gọn gàng)
            partner = order.partner_id
            is_allowed, message = partner.check_credit_allowed(amount_to_check)
            
            # 3. Nếu không được phép -> Bắn lỗi ra màn hình (Chặn lại)
            if not is_allowed:
                raise ValidationError(f"⛔ CHẶN TÍN DỤNG!\n{message}")
        
        # 4. Nếu mọi thứ OK, cho phép chạy tiếp quy trình chuẩn của Odoo
        return super(SaleOrderCreditCheck, self).action_confirm()