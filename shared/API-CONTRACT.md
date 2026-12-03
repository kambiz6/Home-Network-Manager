# قرارداد اولیه API

نسخه قرارداد: `0.1.0`

## قواعد عمومی
- پایه مسیرها در آینده `/api/v1` خواهد بود.
- پاسخ‌ها JSON هستند، مگر برای انتقال فایل.
- خطاها باید کد قابل فهم داشته باشند و اطلاعات محرمانه افشا نکنند.
- همه مسیرهای عملیاتی (به‌جز سلامت سرویس و جفت‌سازی کنترل‌شده) نیازمند احراز هویت و مجوز هستند.

## مسیر موجود
### `GET /health`
وضعیت سرویس را برمی‌گرداند. در حال حاضر تنها endpoint پیاده‌سازی‌شده است.

## مسیرهای برنامه‌ریزی‌شده (هنوز پیاده‌سازی نشده‌اند)
- `POST /api/v1/pairing/start`
- `POST /api/v1/pairing/confirm`
- `POST /api/v1/auth/refresh`
- `POST /api/v1/auth/logout`
- `GET /api/v1/devices`
- `GET /api/v1/shares`
- `GET /api/v1/files`
- `GET /api/v1/files/{id}/download`
- `POST /api/v1/files/upload`
