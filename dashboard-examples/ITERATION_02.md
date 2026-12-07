# Итерация 02 — 2026-12-07

Предмет: только adoption/usage/retention. Методологии: FRAMEWORKS.md. Все кандидаты отдельно от принятых эталонов.

## 11 Microsoft M365 Usage Analytics
https://github.com/microsoft/M365UsageAnalytics — 10 оригинальных PNG и demo PBIX с cached synthetic data сохранены в 11-microsoft-m365-usage/original/; SHA совпадают, MIT. Просмотрены страницы 1–4; детальная оценка в PROVENANCE.md. HTML index.html показывает оригинальные снимки, не полноценная реконструкция. Демо 41 пользователь, не реальная компания. Сильные стр. 3 и 4 для rollout; стр. 2 для ongoing usage. Не идеальный executive overview. Данные отдельно не извлечены. 

## 12 Metabase Product Retention Dashboard
https://www.metabase.com/dashboards/product-retention ; [полный оригинальный снимок](https://cdn.metabase.com/images/dashboards/product-retention-dashboard.webp) визуально просмотрен. Авторский illustrative example, не production. Очень близкая структура: top KPIs MAU/WAU/activation/W4 retention/stickiness, trends, growth accounting, time-to-value, cohorts и feature adoption. Плюс: компактная вертикальная логика overview → trends → cohorts, контекст и явные заголовки. Минусы: мелкие таблицы на уменьшенном изображении, нет корпоративного знаменателя или отделов, acquisition channels не приоритет для внутреннего rollout. Исходный dataset не опубликован на странице, есть пример SQL; снимок пока только ссылка, разрешение на копирование не установлено. HTML не сделан. 

## 13 Amplitude Product Analytics KPI Dashboard
https://amplitude.com/templates/product-kpi-dashboard — официальный шаблон и ссылка View dashboard in demo; DAU, funnel conversion/time, engagement, retention, resurrection. Изображение SVG не открылось инструментом, JS demo не проверено. Не принят.

## 14 MyFitnessPal — Mobile Subscription App Engagement and Retention (Olga Berezovsky)
https://amplitude.com/templates/mobile-subscription-app-engagement-and-retention-dashboard — опубликованный шаблон с названным автором, ранее руководителем продуктовой аналитики MyFitnessPal по описанию Amplitude. DAU, stickiness, частота, retention и lifecycle. Авторитетность по авторству, не независимое одобрение и не доказательство production dashboard. Демо доступно по ссылке, визуальная проверка не выполнена. Не принят.

## 15 Microsoft 365 Usage Analytics (отдельный классический отчёт)
https://learn.microsoft.com/en-us/microsoft-365/admin/usage-analytics/usage-analytics?view=o365-worldwide — 12 месяцев, enabled/active/returning/first-time users, usage drilldown, department segmentation. Не смешивать с новым открытым проектом 11. Визуальная проверка не выполнена. Не принят.

## 16 App Feature Adoption Dashboard (Ignacio Spreafico)
https://github.com/nachospreafico/app-feature-adoption-dashboard — портфолио, Power BI, synthetic 12k пользователей/~90k событий, CSV и PBIX заявлены; независимая экспертиза отсутствует. Визуально не проверен, не внутренний продукт. Низший приоритет, не принят.

Следующий шаг: проверить все страницы 11 и извлечь данные из PBIX, затем визуально открыть 13/14/15, искать дополнительные production/curated examples, не выдавать авторские демо за реальные организации. Полноценный HTML и локальные оригиналы остальных остаются открыты. 0/10 полностью принятых; 2 новых кандидата с визуально просмотренными оригинальными экранами. Не считать 10 страниц 11 отдельными примерами.