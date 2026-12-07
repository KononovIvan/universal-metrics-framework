> ИСТОРИЧЕСКАЯ ЗАПИСЬ: выборка отклонена; часть ссылок на удалённые материалы больше не действует. Не использовать как текущую подборку. См. REJECTIONS.md и CHECKPOINT.md.

# Сравнительный отбор — итерация 04
Предварительная десятка для просмотра и дальнейшего допуска, НЕ итоговая десять эталонов. Пул 60 записей (включает leads/duplicates), скрининг не полный. Приоритет определяется предметным соответствием и доступной визуальной доказательностью, не готовностью скачанных файлов. Четыре верхних — визуально изученные релевантные оригиналы/наборы страниц; остальные шесть — приоритетные кандидаты с неполной проверкой. Непросмотренным числовые баллы не присваиваются. Ни один не удовлетворяет всем артефактным требованиям; только 53 получил частичную HTML-реконструкцию на проверенных raw данных в этой итерации.

## 1. Microsoft ESS — Organization Adoption (ID 53)
Прямой AI-ассистент HR/IT; 5 оригинальных PNG, 4 CSV; совпадение проверенных агрегатов; частичный HTML. [Оригинал/материал](53-microsoft-ess/adoption-reconstruction.html) · [Источник](https://github.com/microsoft/ESS). Ограничение: Частичный визуальный референс; нет denominator, retention; не весь оригинал.

## 2. Metabase — Product Retention (ID 12)
Сильный вертикальный overview → trends → cohorts; illustrative. [Оригинал/материал](https://cdn.metabase.com/images/dashboards/product-retention-dashboard.webp) · [Источник](https://www.metabase.com/dashboards/product-retention). Ограничение: Полный снимок, нет опубликованных raw данных; не корпоративный rollout.

## 3. Microsoft Copilot Metrics Web (ID 17)
Полный длинный оригинал, ясные KPI и временные ряды, OSS. [Оригинал/материал](17-microsoft-copilot-web/original/dashboard_2025.png) · [Источник](https://github.com/microsoft/copilot-metrics-dashboard). Ограничение: Нет cohort retention, авторский sample не соответствует периоду.

## 4. Microsoft M365 Usage Analytics (ID 11)
Все 10 страниц просмотрены; исходник PBIX и PNG; coverage/department/momentum. [Оригинал/материал](11-microsoft-m365-usage/index.html) · [Источник](https://github.com/microsoft/M365UsageAnalytics). Ограничение: Некоторые страницы вне цели, слабый общий обзор; данные не извлечены.

## 5. Microsoft Copilot Adoption Report (ID 02)
Наиболее релевантные definitions и group/feature/usage level. [Оригинал/материал](https://learn.microsoft.com/en-us/viva/insights/advanced/analyst/templates/microsoft-365-copilot-adoption) · [Источник](https://learn.microsoft.com/en-us/viva/insights/advanced/analyst/templates/microsoft-365-copilot-adoption). Ограничение: Демо есть, полный визуальный рендер недоступен.

## 6. Playfair Tableau Cloud Usage Swift (ID 21)
Внутренний BI adoption, IIB Awards longlist 2023. [Оригинал/материал](https://public.tableau.com/app/profile/playfair.data/viz/IIBTableauCloudUsageSwift/TableauCloudUsageSwift) · [Источник](https://www.informationisbeautifulawards.com/showcase/6438-tableau-cloud-usage-swift). Ограничение: Не просмотрен полный оригинал; longlist не победа.

## 7. Mixpanel Feature Launch (ID 33)
Adoption, repeat, lifecycle; верх просмотрен. [Оригинал/материал](https://mixpanel.com/public/5dbqyToAtFMaDJVJNzUeuG) · [Источник](https://mixpanel.com/template-gallery/feature-launch). Ограничение: Полный public board не рендерился.

## 8. Mixpanel Company KPIs (ID 32)
Engagement, activation, retention, growth; верх просмотрен. [Оригинал/материал](https://mixpanel.com/public/QLBHa24vdYuK2MJLiNUA1S) · [Источник](https://mixpanel.com/template-gallery/company-kpis). Ограничение: Полный public board не рендерился.

## 9. Microsoft Agent Dashboard (ID 54)
Организационная динамика recurring users; отдельный agent deep dive. [Оригинал/материал](https://learn.microsoft.com/en-us/viva/insights/org-team-insights/images/agent-dashboard-agent-deep-dive.png) · [Источник](https://learn.microsoft.com/en-us/viva/insights/org-team-insights/agent-dashboard). Ограничение: Верх страницы; нет полного скрина и данных.

## 10. Microsoft 365 Usage Analytics (ID 15)
Enabled/active/returning/first-time, 12 months, department drilldown. [Оригинал/материал](https://learn.microsoft.com/en-us/microsoft-365/admin/usage-analytics/usage-analytics?view=o365-worldwide) · [Источник](https://learn.microsoft.com/en-us/microsoft-365/admin/usage-analytics/usage-analytics?view=o365-worldwide). Ограничение: Полный оригинал не просмотрен.

## Отсев
09 — перегруженный UI и недостаточный adoption; 03/10 — impact/observability; 16 — product usage portfolio, недостаток retention/rollout и неоднозначное сравнение users/events; 55 — leaderboard, автор прямо предупреждает о непроверенности; 34 — коллаж, не полный dashboard; 18 WalkMe — portfolio table/side panel, не single product; 22 — retention fragment, перегруженность; 43 — KPI fragment. Слабые или незавершённые материалы не удалены. Отсев предварительный, не абсолютный вердикт о продукте.

## Границы
Нет подтверждения, что это финальные 10 лучших из всех 60. Не удалось отрендерить JS/Power BI/Tableau и Amplitude SVG, не было независимой оценки качества; полная реконструкция 10 не завершена. Следующий шаг: визуальный аудит 02/21/32/33/54/15, альтернативы 13/14/19/20/38/44–46/58–60, далее сравнительный балл и сохранение победителей. Обновлять checkpoint.