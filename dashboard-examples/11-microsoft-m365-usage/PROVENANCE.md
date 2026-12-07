# Microsoft M365 Usage Analytics — источник и статус
Upstream https://github.com/microsoft/M365UsageAnalytics ; tree 6f2914804771dc94769b54b9cdbdf1a24e6d788f. MIT LICENSE сохранён. Все 10 PNG и demo PBIX скопированы с совпадением Git SHA; PBIX содержит cached synthetic users по README автора, не проверен запуском/извлечением. Полная численность реальной компании не установлена. Визуально просмотрена страница 4 Adoption Momentum: KPI сверху, распределение состояний, diverging bars по отделам, таблица drill-down; нет кумулятивного охвата, retention и доли от целевой аудитории на этой странице. Остальные страницы не проверены визуально. HTML index.html — галерея оригинальных снимков, не интерактивная реконструкция. Не принятый эталон до полного аудита. Лицензирование и рекомендации вне предмета, usage/engagement/adoption приоритет. 

- LICENSE: 5260eb2d0a8c19421842d4559344e2e871b19770
- M365 Dashboard - DEMO PBIX.pbix: 9451a18b591e738406741efda78b20221f3518df
- images/1 - Executive Summary.png: 8d0c9859e8b6eba146f789ce1b4bb1762b781450
- images/2 - M365 Usage Trends.png: b5c4d5cc5c259693debcf962b3e05b3fdad36c14
- images/3 - Department Readiness Benchmark.png: d1990920cfb60bbafc9d773254b7b17018909bab
- images/4 - Adoption Momentum.png: 9e2dea3ea790d5f288d3ec3dd1fdd6d6440687bf
- images/5 - Copilot License Recommendations.png: c11d30d57b9d0fcf423beb6de7d94d64a3d506d4
- images/6 - M365 Usage Activity.png: c93c3612e9a3d8973bc1663d74ba0013f9911fa7
- images/7 - Copilot Enablement Strategy.png: 9d79a794c1cc0da06315093b14a285148a95d95a
- images/8 - Copilot License Optimizer.png: 7d2a58dbbe38b5cf22b0f078f1df88bbf6039e61
- images/9 - Copilot Champions.png: faf1ea9e13963e297714b3d7959c5e60135d741f
- images/10 - Glossary and Metric Definitions.png: 6f68d16773704b0f6940984ca62b7ba8e7d11494
## Дополнительный визуальный аудит
Просмотрены также страницы 1,2,3. На стр.1 41 M365 users, 37 Copilot users, 4 отдела; синтетика автора, не штат компании. Слабость: KPI абсолютные без тренда и целевого знаменателя, слишком крупная текстовая подсказка, обзор приложений вместо adoption overview. Стр.2: KPI, недельные тренды, разрез по приложениям, таблица сегментов; сильный usage-мониторинг, но сравнивает разнородные действия и дублирует доли donut с барчартом. Стр.3: coverage и licensed utilization разделены, department benchmarks и таблица; полезный пример rollout, но знаменатели необходимо читать в glossary. Стр.4: хорошие KPI → движение по когортам → отделы → пользователи, недостаточно охвата/удержания. Страницы 5–10 ещё не просмотрены. Не считать все 10 страниц десятью дашбордами.