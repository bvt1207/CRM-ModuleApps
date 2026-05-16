<!-- Banner -->
<p align="center">
  <a href="https://www.uit.edu.vn/" title="Trường Đại học Công nghệ Thông tin" style="border: none;">
    <img src="https://i.imgur.com/WmMnSRt.png" alt="Trường Đại học Công nghệ Thông tin | University of Information Technology">
  </a>
</p>

<h1 align="center"><b>Quản trị quan hệ khách hàng và nhà cung cấp</b></h>

## THÀNH VIÊN NHÓM

| STT |   MSSV   |              Họ và Tên |                  Email |
| --- | :------: | ---------------------: | ---------------------: |
| 1   | 23521410 |          Bùi Văn Thạch | 23521410@gm.uit.edu.vn |
| 2   | 23520527 |        Nguyễn Bá Hoàng | 23520527@gm.uit.edu.vn |
| 3   | 23520697 | Nguyễn Quốc Nhật Khang | 23520697@gm.uit.edu.vn |
| 4   | 23521393 |           Trần Hữu Tâm | 23521393@gm.uit.edu.vn |
| 5   | 23521449 |       Nguyễn Đắc Thành | 23521449@gm.uit.edu.vn |

## GIỚI THIỆU MÔN HỌC

- **Tên môn học:** Quản trị quan hệ khách hàng và nhà cung cấp
- **Mã môn học:** EC213
- **Mã lớp:** EC213.Q12
- **Năm học:** HK1 (2025 - 2026)
- **Giảng viên**: ThS.Văn Đức Sơn Hà

## GIỚI THIỆU ĐỒ ÁN

Đồ án cuối kỳ môn Quản trị quan hệ khách hàng và nhà cung cấp - EC213.Q12 - thầy Văn Đức Sơn Hà

# 🤝 Odoo Advanced CRM Ecosystem - Tối Ưu Phễu Bán Hàng & Quản Trị Rủi Ro Financial

[![Platform](https://img.shields.io/badge/Platform-Odoo%20CRM%20%7C%20WordPress%20%7C%20Looker%20Studio-blue)](https://www.odoo.com/)
[![Focus](https://img.shields.io/badge/Focus-Lead%20Generation%20%26%20Risk%20Management-red)](#)
[![Role](https://img.shields.io/badge/Role-Product%20Owner%20%2F%20Data%20Analyst-orange)](#)

## 📌 Tổng quan hệ thống (Ecosystem Overview)

Hệ sinh thái **CRM mở rộng** này được thiết kế nhằm giải quyết trọn vẹn 3 bài toán cốt lõi trong phễu bán hàng B2B của doanh nghiệp:

1. **Tự động hóa chuyển đổi (Marketing Automation):** Thu thập dữ liệu khách hàng tiềm năng từ Website vệ tinh về CRM.
2. **Quản trị rủi ro tài chính (Risk Management):** Kiểm soát công nợ và hạn mức tín dụng của khách hàng ngay khi lên đơn.
3. **Phân tích dữ liệu chuyên sâu (Business Intelligence):** Trực quan hóa hiệu suất kinh doanh phục vụ quyết định chiến lược.

---

## 🏗 Kiến trúc dòng chảy dữ liệu (Data Pipeline Architecture)

Hệ thống kết nối mượt mà dữ liệu từ điểm chạm đầu tiên (Touchpoint) đến bảng báo cáo của Ban Giám đốc (Executive Dashboard):

```text
[ WordPress Website ] ──(wp_lead_api)──> [ Odoo CRM Core ] ──(credit_limit_app)──> [ Sales Order ]
                                                 │
                                           (Data Source)
                                                 ▼
                                        [ Looker Studio ] ──> (BI Dashboard)
```

## 📂 Cấu trúc dự án

```text
CRM-ModuleApps/
├── wp_lead_api/          # Module kết nối API WordPress -> Odoo CRM
├── credit_limit_app/     # Module logic cấu hình và kiểm tra hạn mức tín dụng
├── looker_studio/        # Tài liệu cấu hình, Data Mapping & Mẫu Dashboard BI
└── README.md
```
