from odoo import models, fields, api

class ResPartnerCredit(models.Model):
    _inherit = 'res.partner' # Kế thừa bảng Khách hàng

    # 1. Thêm cột Hạn mức tín dụng (Mặc định là 0 - không giới hạn hoặc giới hạn bằng 0)
    x_credit_limit_amount = fields.Float(string='Hạn mức tín dụng (VNĐ)', default=0.0)

    # 2. Hàm logic kiểm tra (Đây là ORM thuần túy)
    def check_credit_allowed(self, new_amount):
        self.ensure_one() # Đảm bảo chỉ xử lý 1 khách hàng
        
        # Nếu hạn mức = 0 thì coi như không giới hạn (hoặc tùy logic bạn)
        if self.x_credit_limit_amount == 0:
            return True, "Không giới hạn hạn mức"

        # Tính tổng nợ hiện tại (Odoo có sẵn trường 'credit' lưu công nợ)
        current_debt = self.credit 
        total_after_new = current_debt + new_amount

        if total_after_new > self.x_credit_limit_amount:
            return False, f"Vượt hạn mức! Nợ hiện tại: {current_debt:,.0f}. Hạn mức: {self.x_credit_limit_amount:,.0f}"
        
        return True, "Đủ điều kiện"