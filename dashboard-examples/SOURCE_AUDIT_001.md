# Проверка первоисточников 001 — 2026-12-07
Статус: документальная проверка, не визуальный аудит. Ни один эталон не принят.

## D010 — Employee Self-Service Adoption Intelligence
https://github.com/microsoft/ESS
Тип: авторский Power BI шаблон и синтетический demo, не раскрытый клиентский production dashboard. README перечисляет Executive Summary, Adoption, Conversation Outcomes, Time to Knowledge, Conversation Details, Improvement Opportunities, Agent Feedback, Glossary; также отдельные Business Impact/Assumptions вне нашей задачи. Подтверждены ссылки на ESS Dashboard - DEMO PBIX.pbix, CSV/Dataverse PBIT, Interpretation Guide.pptx, overview video, SampleData (168 вымышленных разговоров и оргатрибуты), MIT. Q1/Q3 перспективны; критичный пробел A: доступ/целевой знаменатель и activation из transcript-only данных не доказаны; для B проверить retention/frequency. Исходник доступен по ссылке, но не скачан/не запущен; не заявлять визуальный балл. Приоритет высокий.

## D011 — Microsoft Analytics Hub (lead, не отдельный отчёт)
https://github.com/microsoft/Analytics-Hub/blob/main/README.md
Новые отдельные записи:
- D016 A/B — GitHub Copilot Panel https://github.com/microsoft/GitHubCopilotPanel. Оригинальный PBIT, MIT, sample-data (200 вымышленных человек, 16 оргединиц, 26 недель), документация MEASURES.md, INTERPRETING.md, TESTING.md. Страницы Start Here, Executive Summary, Reach, Depth, Value, Models & Stacks, Appendix. Логика licensed → active → habitual → deep; регулярность 3 из 4 недель по умолчанию. Знаменатель seats_purchased задаётся вручную, экспорт не содержит неиспользованных лицензий. Value — модель, исключается из оценки. Нужны проверка охвата/когорт и полный визуальный аудит. Высокий приоритет, pending.
- D017 A/B — Decoding Super Usage https://github.com/microsoft/DecodingSuperUsage. Авторский шаблон: раннее поведение, переход к интенсивному использованию, скорость и подразделения. Наличие полной rollout-воронки и удержания не подтверждено; pending, возможный компонент.
- D018 A/B — Copilot Chat & Agent Intelligence https://github.com/microsoft/CopilotChatAnalytics. Два шаблона, отчёт Chat и отчёт Agent; на следующем этапе разделить при подтверждении полноты. Prompts, sessions, engagement tiers, agent usage, оргразрезы. Pending; доступность demo и retention не доказаны.

## D001 — Microsoft Copilot Dashboard
https://learn.microsoft.com/en-us/viva/insights/org-team-insights/copilot-dashboard
Документированы Readiness/Adoption, 6-месячная динамика по группам, доли активных и лицензированных, фильтры и разные возможности по лицензиям. Анализируемая популяция включает назначенные лицензии; не подменять всей целевой аудиторией. Оригинал требует корпоративного доступа; искать официальные полноразмерные изображения текущей версии. Pending.

## D003 — Glean Assistant Insights
https://docs.glean.com/administration/insights/assistant-insights
Adoption rate — Glean MAU / Total MAU, не доля всех сотрудников. Карточки cumulative и не меняются выбранным периодом; определение активного пользователя и denominator требуют уточнения. Есть DAU/WAU/MAU тренды, объём действий по типам, фильтр отдела. Для A недостаточно доказательств охвата целевой аудитории; для B не доказана когортная retention. Pending, понижен приоритет.

## D012 — GitHub Copilot Adoption Analytics Dashboard
https://github.com/github-copilot-resources/copilot-metrics-viewer-power-bi
Авторский demo Power BI, MIT, assets/samples. Обзор adoption, activity/features/users, IDE/language/model, acceptance, agent vs chat. Новый KPI экран ориентирован на savings; охват целевой базы/когорты не доказаны. Pending, ниже D016.

## Ограничения и следующий шаг
18 зарегистрированных записей (включая leads, не 18 прошедших фильтр оригиналов). Только документация и перечни исходников; ни одного полного визуального аудита, проверенного workbook execution, скачанного артефакта или независимого признания. D010 и D016 особенно удобны для воспроизводимой проверки, но качество не доказано. Следующий этап: открыть оригинальные скриншоты/видео, проверить MEASURES/INTERPRETING у D016 и Adoption/Glossary у D010; попытаться визуально проверить все релевантные страницы. Параллельно расширить независимые источники за пределами Microsoft (Simpplr/Staffbase, CRM/LMS, Slack/Atlassian/другие корпоративные системы). Не считать удобство исходников критерием аналитического качества. Каталог не менять до допуска.
