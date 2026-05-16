{
    'name': 'Credit Limit Check',
    'version': '1.0',
    'summary': 'Kiem soat han muc tin dung khach hang',
    'depends': ['base', 'sale_management', 'account'], # Cần module kế toán để xem công nợ
    'data': [
        'views/res_partner_view.xml',
    ],
    'installable': True,
    'application': True,
}