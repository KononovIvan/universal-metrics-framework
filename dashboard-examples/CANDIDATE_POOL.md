# Реестр широкого поиска — 2026-12-07
Статус: discovery, не финальная десятка. Номера — идентификаторы, не рейтинг. Предыдущие 01–16 описаны в README.md / ITERATION_02.md, 17–31 ниже. Не все лиды являются доказанными полными оригиналами; не считать ссылки принятыми. В следующем проходе дедуплицировать близкие отчёты и расширить пул до 40–60 (ориентир агента), затем ранжировать по BRIEF.md.

## Старый пул
01–10 из первой партии; 11 M365 Usage Analytics (все 10 страниц визуально просмотрены, полезен частично); 12 Metabase Retention; 13 Amplitude KPI; 14 MyFitnessPal template; 15 Microsoft 365 Usage Analytics; 16 Ignacio Spreafico (полный PNG просмотрен, synthetic 12k, лицензия не найдена, смешение users/events и нет retention/rollout; не копировать без разрешения). 09 просмотрены все 4 PNG, как цельный визуальный эталон отбракован. 03 impact и 10 technical observability вне предмета.

## Новые лиды (поиск по источникам)
17. [Microsoft Copilot Metrics Dashboard](https://github.com/microsoft/copilot-metrics-dashboard) — внутренний AI, полный длинный PNG визуально проверен, оригинал и sample сохранены в 17-microsoft-copilot-web/. 2044 seats на снимке, не headcount, sample не соответствует датам снимка. Не финальный эталон.
18. [WalkMe System Overview](https://support.walkme.com/knowledge-base/system-overview/) — корпоративное software adoption, overview/active users/sessions, проверить полный экран и знаменатель; vendor docs.
19. [Mozilla Growth & Usage](https://mozilla.github.io/data-docs/cookbooks/looker/growth_usage_dashboards.html) — реальные внутренние продуктовые отчёты Firefox, retention и частота; проверить доступ/полные оригиналы.
20. [Firefox Public Data Report](https://data.firefox.com/) — production public telemetry и открытый проект; проверить целостную композицию, отличать от 19, возможно объединить.
21. [Tableau Cloud Usage Swift, Playfair Data](https://www.informationisbeautifulawards.com/showcase/6438-tableau-cloud-usage-swift) — adoption внутреннего BI-продукта; независимый longlist Information is Beautiful Awards 2023 (не победитель), авторы и Tableau Public ссылка; открыть полный workbook, проверить шкалу adoption и полноту данных. Высокий приоритет.
22. [Contentsquare retention dashboard](https://contentsquare.com/guides/product-analytics/dashboard/#4-real-product-analytics-dashboard-examples) — издатель заявляет реальный собственный dashboard, DAU/MAU, retention и repeat usage; проверить полный снимок, происхождение и доступность.
23. [Amplitude out-of-the-box Product Analytics](https://amplitude.com/docs/analytics/product-analytics) — overview/onboarding/feature engagement/retention, отдельный продуктовый отчёт, дедуп с 13 после визуального просмотра.
24. [Mammoth Product Analytics](https://mammoth.io/dashboard-examples/product-analytics/) — авторские шаблоны, WAU, activation, adoption, retention; отфильтровать финансовые блоки, проверить картинки/данные.
25. [Fastero SaaS dashboard](https://fastero.com/examples/saas-dashboard) — вымышленный продукт, growth/engagement/retention, sample; проверить оригинал.
26. [Whatfix Analytics Summary](https://support.whatfix.com/docs/analytics-summary-new-guidance-analytics-dashboard) — employee guidance reach and engagement, проверить полноту и отличать adoption подсказок от внедрения продукта.
27. [Microsoft 365 Experience Insights](https://learn.microsoft.com/en-us/microsoft-365/admin/misc/experience-insights-dashboard?view=o365-worldwide) — usage and sentiment, цели adoption, отдельный admin report; проверить визуал и глубину.
28. [Vizforge Product Analytics & Feature Adoption](https://vizforge.ai/templates/product-analytics-feature-adoption) — авторский template, work-management app synthetic, активность/активация/когорты; проверить источник, визуал, dataset и лицензию.
29. [GitLab DevOps adoption by group/instance](https://docs.gitlab.com/user/analytics/) — корпоративный продукт, feature adoption и distribution across groups; найти непосредственный оригинал.
30. [GitLab Centralized Product Usage Metrics](https://handbook.gitlab.com/handbook/product/groups/product-analysis/dashboards-analysis-insights/) — реальные внутренние продуктовые Tableau отчёты перечислены в handbook; доступ и изображение не установлены.
31. [Pendo employee software analytics](https://www.pendo.io/digital-adoption/) — employee adoption/usage; пока направление, не установлен полный конкретный dashboard, не включать в число полноценных кандидатов.

## Текущий этап
Новые источники найдены запросами по DAP, usage/retention, профессиональным наградам, открытой продуктовой аналитике. 31 запись включая прежние и leads (не 31 проверенный dashboard). 09,11,16,17 визуально проверены в текущей итерации; архив 17 сохранён. Остальные новые источники — предварительный скрининг; 0/10 финально приняты. Следующий шаг: расширить пул, отдельно проверить 21/22/18/19/20/23/29, сделать comparative shortlist, потом полные снимки/данные/HTML для победителей. Не тратить время на реплики до отбора.

## Итерация 04: расширение пула (2026-12-07)
Новые 32–52, отдельные отчёты или направления, не обязательно полный dashboard. Поиск независимыми запросами employee software adoption, product retention, public dashboards, open-source, feature adoption, corporate collaboration. Дубликаты платформы допустимы только для разных отчётов; 52 записи — не 52 прошедших скрининг.
32. [Mixpanel Company KPIs](https://mixpanel.com/template-gallery/company-kpis) — engagement/activation/retention/growth; верх снимка просмотрен, [public board](https://mixpanel.com/public/QLBHa24vdYuK2MJLiNUA1S) без JS не рендерится. Перспективный.
33. [Mixpanel Feature Launch](https://mixpanel.com/template-gallery/feature-launch) — rollout функции, repeat use; верх снимка просмотрен, [public board](https://mixpanel.com/public/5dbqyToAtFMaDJVJNzUeuG) без JS не рендерится. Перспективный.
34. [PostHog Product Analytics](https://posthog.com/templates/product-analytics) — active users, retention, growth accounting; опубликованный thumbnail — коллаж 2 карточек, не полный оригинал. 
35. [PostHog User Retention](https://posthog.com/templates/retention-dashboard) — специализированный шаблон удержания; не полноценный adoption dashboard.
36. [PostHog Product Health](https://posthog.com/templates/product-health-metrics) — проверить точный URL и содержание; lead из каталога.
37. [Pug dashboard](https://github.com/pug-sh/pug) — OSS, demo pet shop, seeded events, проверить оригинал и лицензию.
38. [Hymetry](https://github.com/Hymetry/Hymetry) — B2B account/user adoption, synthetic demo, AGPL; перспективный для организационного разреза.
39. [Falorb](https://falorb.com/) — web/product analytics, обзор/retention, проверить полноценный оригинал; преимущественно web analytics.
40. [Supermetry](https://github.com/velixio/supermetry) — web traffic/retention, OSS, ниже предметное соответствие.
41. [Pulse](https://zerosoft.ai/en/products/pulse) — отдельные charts, не установлен полный dashboard.
42. [InsightFlow](https://github.com/isidhartha/insightflow-ai) — OSS demo, funnels/retention; смешанный marketing/usage.
43. [Pendo App Health](https://support.pendo.io/hc/en-us/articles/47667283513371-Measure-app-health) — портфель приложений, adoption, engagement, retention; проверить оригинал.
44. [Salesforce User Behavior & Adoption](https://help.salesforce.com/s/articleView?id=xcloud.real_time_em_elo_user_behavior_adoption_dashboards.htm&language=en_US&type=5) — внутреннее приложение, app/object engagement, paths; проверить оригинал.
45. [Salesforce Lightning Usage App](https://help.salesforce.com/s/articleView?id=lex_lightning_usage_app.htm&language=en_US&type=5) — корпоративные DAU, страницы, лицензии; проверить оригинал.
46. [Salesforce Chatter Adoption by Department](https://help.salesforce.com/s/articleView?id=sf.collab_chatter_reporting.htm&language=en_US&type=5) — близкий аналог Slack; проверить полный original.
47. [GitHub native Copilot Usage Metrics](https://docs.github.com/en/copilot/how-tos/administer-copilot/view-usage-and-adoption) — отличается от 09/17; tenant UI закрыт, поиск публичного снимка.
48. [Salesforce Agentforce Adoption](https://help.salesforce.com/s/articleView?id=ai.copilot_reports_dashboards.htm&language=en_US) — enabled/active and sessions; устаревшая версия, проверить scope.
49. [Tableau User Engagement Dashboard](https://public.tableau.com/app/profile/yaryna.rudyk/viz/UserEngagementDashboard_17653158156900/Dashboard1) — когортное удержание, паттерны активности, public workbook; визуально не проверено.
50. [Wikimedia Search User Engagement](https://www.mediawiki.org/wiki/Product_Analytics/Data_products) — production report listed, доступ не установлен.
51. [Mixpanel Activation Exploration](https://mixpanel.com/blog/analytics-uses-business-data-warehouse/) — описание реального рабочего процесса Mixpanel, но пример картинки не реальные данные; signup-to-paid, ниже приоритет.
52. [Product analytics dashboard portfolio](https://github.com/ChinweA/ai-product-analytics-dashboard) — revenue в KPI, live demo не опубликовано; отложить.

Перепроверены 21: longlist и Tableau public URL подтверждены, JS не рендерится; 22: издатель прямо называет retention dashboard реальным, требуется просмотр изображения; 12: подтверждены полный оригинальный illustrative layout и SQL; 02: актуальная документация подтверждает 3 страницы и настраиваемые activity windows, demo iframe; 01: актуальная Viva документация показывает значительно более богатую модель adoption (frequency/consistency, usage levels, comparison), не ограничиваться старым PDF.

## Продолжение итерации 04
53. [Microsoft ESS Adoption Intelligence](https://github.com/microsoft/ESS) — прямой аналог employee HR/IT assistant; четыре продуктовые страницы просмотрены, пять PNG и четыре author synthetic CSV сохранены с совпадением SHA; 168 sessions/25 users/96% repeat проверены по raw CSV. Не хватает target denominator и cohort retention, независимого одобрения нет. Сильный прикладной референс.
54. [Microsoft Agent Dashboard](https://learn.microsoft.com/en-us/viva/insights/org-team-insights/agent-dashboard) — agent/user adoption, recurring users, groups, deep dive; [оригинальный снимок](https://learn.microsoft.com/en-us/viva/insights/org-team-insights/images/agent-dashboard-agent-deep-dive.png) визуально просмотрен, лишь верх, не весь отчёт. 
55. [zahhar/ghcp-dashboard](https://github.com/zahhar/ghcp-dashboard) — оригинал screenshot.jpg визуально просмотрен, KPI и DAU + leaderboard, нет полноценного retention; автор прямо предупреждает об отсутствии comprehensive review/testing; исключить из эталонов.
56. [josemzr/copilot-metrics-dashboard](https://github.com/josemzr/copilot-metrics-dashboard) — Docker synthetic demo, tree проверено, PNG не найден, runtime не проверен.
57. [naoki1213mj/copilot-metrics-otel-dashboard](https://github.com/naoki1213mj/copilot-metrics-otel-dashboard) — usage, agent, mock; визуально не проверен.
58. [chancecontra/M365-Copilot-Adoption-Dashboard](https://github.com/chancecontra/M365-Copilot-Adoption-Dashboard) — пять dashboard PNG существуют в tree; визуально не проверены, LICENSE не найден.
59. [Amplitude Product Engagement Dashboard](https://amplitude.com/templates/product-engagement-dashboard) — отдельный feature usage/retention template, оригинал не рендерился.
60. [Amplitude Product Analytics Dashboard](https://amplitude.com/templates/product-analytics-dashboard) — feature adoption, engagement; SVG недоступен. Проверить дубликат 13.
Дополнительно: визуально просмотрен 22 Contentsquare Retention — реальный экран по заявлению автора, виден scrollbar, не весь отчёт; слабая визуальная иерархия, перегруженные legends; вспомогательный. WalkMe Apps Dashboard (18/31 related lead): оригинал table and detail panel просмотрены, portfolio, не целостный single-product report. Pendo 43 — только KPI fragment. 24 Mammoth full image не открывается. 21 Tableau PNG endpoint недоступен. Всего 60 записей, включая неустранённые потенциальные дубликаты и направления; не 60 независимых проверенных дашбордов.
## Итерация 05
См. ITERATION_05.md — 61 Workvivo Activation, 62 Usage, 63 Snapshot (перекрывающиеся отчёты, не считать тремя эталонами), 64 ServiceNow Employee Portal (reject), 65 Metabase Product Team (pending), уточнены 12/19/27. Старые 01–10/53 артефакты удалены по запросу пользователя, причины REJECTIONS.md. Не восстанавливать собственные макеты и не считать исторические записи каталогом. Пул не дедуплицирован, количественный итог не отражает качество.