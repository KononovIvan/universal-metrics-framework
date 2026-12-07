# Dashboard Examples — итерация 01

[Цель и критерии](BRIEF.md) · [HTML-галерея](index.html) · [Манифест](manifest.json)

10 кандидатов из 8 продуктовых экосистем. Ни один не имеет подтверждённого независимого экспертного одобрения; все прошли проверку источника, не все — просмотр интерфейса. A = demo/source доступен по описанию; B = официальные материалы. В HTML отдельно исходный материал и концептуальная адаптация с синтетическими данными (кроме явно отмеченных наблюдаемых чисел). Не считать адаптации точными репликами. Приватный репозиторий не публикуется в GitHub Pages автоматически: скачайте HTML или весь каталог и откройте index.html локально.

## 1. Microsoft Viva — Copilot Dashboard
B — AI adoption • executive overview. [Первоисточник](https://learn.microsoft.com/en-us/viva/insights/org-team-insights/copilot-dashboard) · [Оригинал/материал](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/final/en-us/microsoft-brand/documents/The-playbook-for-measuring-Microsoft-365-Copilot-implementation-with-Microsoft-Viva_121824.pdf#page=16) · [HTML](01-viva-adoption/index.html)

**Артефакты:** Playbook p.16, проверен визуально; два перекрывающихся скриншота, не full-page. **Масштаб:** 2 518 лицензий на опубликованном изображении; размер компании неизвестен. **Данные:** Опубликованные KPI 2518/2267; статус исходных данных не раскрыт. **Сильная сторона:** Крупные показатели + последующее сравнение групп; выбор периода, benchmarks. **Ограничение:** Фрагменты версии 2024, актуальная документация менялась; нет полного снимка и сырых данных..


## 2. Microsoft — Copilot Adoption Report
A — AI adoption • Power BI. [Первоисточник](https://learn.microsoft.com/en-us/viva/insights/advanced/analyst/templates/microsoft-365-copilot-adoption) · [Оригинал/материал](https://msit.powerbi.com/view?r=eyJrIjoiMmVmOTk3ZTEtNDgzZS00NTI4LWEyZDQtZjYxY2NhNjY0ZjlmIiwidCI6IjcyZjk4OGJmLTg2ZjEtNDFhZi05MWFiLTJkN2NkMDExZGI0NyIsImMiOjV9) · [HTML](02-copilot-adoption/index.html)

**Артефакты:** Официальный интерактивный sample; endpoint найден, визуальный браузерный рендер не проверен. **Масштаб:** Не установлен. **Данные:** Официальные sample data внутри demo; внешний датасет не получен. **Сильная сторона:** Overview → cross-highlight → Power users; настраиваемая дефиниция активности. **Ограничение:** Веб-демо требует JS; снимки страниц пока не получены..


## 3. Microsoft — Copilot Impact Report
A — AI impact • Power BI. [Первоисточник](https://learn.microsoft.com/en-us/viva/insights/advanced/analyst/templates/microsoft-365-copilot-impact) · [Оригинал/материал](https://msit.powerbi.com/view?r=eyJrIjoiZjYyMzlhZGItZWIyMC00NzRlLThlYjMtMTgwN2E5NjU3ZWE1IiwidCI6IjcyZjk4OGJmLTg2ZjEtNDFhZi05MWFiLTJkN2NkMDExZGI0NyIsImMiOjV9) · [HTML](03-copilot-impact/index.html)

**Артефакты:** Официальный sample report, endpoint найден; визуальный рендер не проверен. **Масштаб:** Не установлен. **Данные:** Sample data в официальном demo; сырые данные не получены. **Сильная сторона:** Обзор → тематические dive-deeper pages; совместное чтение adoption и outcomes. **Ограничение:** Assisted hours — модельная оценка, сравнение групп не устанавливает причинный эффект..


## 4. Moveworks — AI Assistant Insights
B — AI assistant • Slack / Teams / web • operations. [Первоисточник](https://docs.moveworks.com/ai-assistant/analytics) · [Оригинал/материал](https://docs.moveworks.com/ai-assistant/ai-assistant-web-surfaces/assistant-on-web-overview/web-assistant-analytics) · [HTML](04-moveworks/index.html)

**Артефакты:** Два оригинальных изображения проверены: plugin deep dive и график поверхностей; не полный dashboard. **Масштаб:** Не установлен. **Данные:** Официальная внутренняя demo/testing среда; видны plugin calls и users, сырых данных нет. **Сильная сторона:** Максимальная предметная близость к внутреннему Slack-ассистенту; диагностика конкретных функций. **Ограничение:** Скриншот deep dive не является executive overview; цветовой выбор второго графика и легенда требуют улучшения..
[Изображение 1](https://files.readme.io/a99454b096851953f19ef8840de670757e4bff7d618f96f88956484b776e5db3-image.png) · [Изображение 2](https://files.readme.io/ca9e52cea65de25328db0d6e5f5618458f0d7f0a64c28273b2bd6b6de86e4a98-image.png)

## 5. Glean — Assistant Insights
B — Enterprise search & assistant • adoption, engagement, quality. [Первоисточник](https://docs.glean.com/administration/insights/assistant-insights) · [Оригинал/материал](https://www.glean.com/blog/insights-admin-chat) · [HTML](05-glean/index.html)

**Артефакты:** Официальная документация с подробным описанием разделов и видеодемонстрацией; полный визуальный оригинал не получен. **Масштаб:** Не установлен. **Данные:** CSV export только авторизованным пользователям; публичный dataset не найден. **Сильная сторона:** Отдельные вопросы reach, engagement и quality; выделение Slack/Teams взаимодействий. **Ограничение:** Знаменатель adoption — total Glean MAU, а не все сотрудники; нельзя смешивать..


## 6. ChatGPT Enterprise — Workspace Analytics
B — AI assistant • adoption funnel, tasks, benchmarks. [Первоисточник](https://academy.openai.com/public/clubs/admins-6o6xf/resources/chatgpt-enterprise-user-analytics-guide) · [Оригинал/материал](https://help.openai.com/en/articles/10875114-workspace-analytics-for-chatgpt-enterprise-and-edu) · [HTML](06-chatgpt/index.html)

**Артефакты:** Официальное руководство и видео Academy; full-page screenshot не получен. **Масштаб:** Не установлен. **Данные:** CSV доступен в tenant; общедоступные данные не получены. **Сильная сторона:** Логика последовательной диагностики потерь; определения знаменателей и benchmark. **Ограничение:** Описание UI обновлялось; считать данные о задачах агрегированными, а surveys — самоотчётом..


## 7. Google Workspace — Gemini Usage Reports
B — AI feature adoption • org and user-level. [Первоисточник](https://knowledge.workspace.google.com/admin/generative-ai/review-gemini-usage-in-your-organization) · [Оригинал/материал](https://workspaceupdates.googleblog.com/2024/12/gemini-per-app-usage-reporting-admin-console.html?hl=en) · [HTML](07-gemini/index.html)

**Артефакты:** Официальный анонс с демонстрацией UI; полный скриншот не извлечён. **Масштаб:** Не установлен. **Данные:** Отчёты администратора и audit logs; публичный dataset не получен. **Сильная сторона:** Разделяет reach и интенсивность, раскрывает adoption по приложению и функции. **Ограничение:** Административный отчёт, не полная модель business impact и качества AI..


## 8. Slack — Organization Analytics
B — Internal digital product • collaboration & AI. [Первоисточник](https://trailhead.salesforce.com/content/learn/modules/slack-analytics-and-metrics/access-slack-usage-data) · [Оригинал/материал](https://slack.com/help/articles/360057638533-Understand-the-data-in-your-Slack-analytics-dashboard) · [HTML](08-slack/index.html)

**Артефакты:** Оригинальный скриншот Salesforce Trailhead проверен; верхняя часть страницы, не полная. **Масштаб:** 255 total members в Slack Demo, не реальный headcount; вне предпочтительного диапазона. **Данные:** Demo: total 255, claimed 19, monthly active 0. Не использовать как пример здорового adoption.. **Сильная сторона:** Структура organization → workspace → channel → member; нативная Slack терминология. **Ограничение:** Демо с нулевой активностью; скриншот неполный; collaboration ≠ assistant impact..
[Изображение 1](https://res.cloudinary.com/hy4kyit2a/f_auto/fl_lossy/q_70/learn/modules/slack-analytics-and-metrics/access-slack-usage-data/images/4a897b98e06907c591a6c8cb502e0969_kix.28v8lm1onc4f.png)

## 9. GitHub Copilot — Adoption Analytics Power BI
A — AI coding assistant • source PBIX and sample JSON. [Первоисточник](https://github.com/github-copilot-resources/copilot-metrics-viewer-power-bi) · [Оригинал/материал](https://github.com/github-copilot-resources/copilot-metrics-viewer-power-bi/blob/main/samples/GitHub%20Copilot%20-%20Adoption%20Details.pbix) · [HTML](09-github-copilot-powerbi/index.html)

**Артефакты:** Четыре изображения и PBIX подтверждены GitHub API; изображения не отрендерены в текущем сеансе. **Масштаб:** Не установлен. **Данные:** Открытый sample JSON, 9 443 687 bytes; происхождение real/synthetic не подтверждено; MIT repo, не проверена отдельная лицензия данных. **Сильная сторона:** Воспроизводимый исходный BI-артефакт и опубликованный dataset; наиболее удобен для независимой репликации. **Ограничение:** Savings и acceptance не доказывают productivity; нужен Power BI Desktop для оригинала..
[Изображение 1](https://raw.githubusercontent.com/github-copilot-resources/copilot-metrics-viewer-power-bi/main/assets/main_dashboard.png) · [Изображение 2](https://raw.githubusercontent.com/github-copilot-resources/copilot-metrics-viewer-power-bi/main/assets/kpi_savings.png) · [Изображение 3](https://raw.githubusercontent.com/github-copilot-resources/copilot-metrics-viewer-power-bi/main/assets/activity_dashboard.png) · [Изображение 4](https://raw.githubusercontent.com/github-copilot-resources/copilot-metrics-viewer-power-bi/main/assets/user_activity_dashboard.png)
[Исходный JSON](https://github.com/github-copilot-resources/copilot-metrics-viewer-power-bi/blob/main/samples/copilot_adoption_details_response_sample.json)

## 10. Langfuse — Live Example Project
A — AI assistant • reliability, cost, evaluation. [Первоисточник](https://langfuse.com/docs/demo) · [Оригинал/материал](https://langfuse.com/cloud/demo?utm_source=docs&utm_campaign=demo_project&utm_content=project) · [HTML](10-langfuse/index.html)

**Артефакты:** Публичный shared live demo, заявлен самим автором; UI визуально не проверен. **Масштаб:** Не применимо: shared demo, не компания-пользователь. **Данные:** Реальная активность demo-приложений согласно документации, не production dataset предприятия; экспорт не получен. **Сильная сторона:** Покрывает операционную сторону AI, отсутствующую в adoption-only отчетах. **Ограничение:** Техническая observability, не охват сотрудников; нужна связка с adoption/HR denominator..


## Следующий шаг
Снять полные оригиналы через визуальный браузер; прежде всего 02, 03, 09. Не подменять отсутствующие оригиналы концептами. Перепроверить все 10 по rubric; заменить слабые/неполные примеры на визуально доступные. Отдельно собрать реальный клиентский dashboard в компании 1–30 тыс. сотрудников и разрешение на повторное использование.

## Сохранённый исходник и рабочий пример на опубликованных данных
- [Оригинальный PBIX и четыре PNG](09-github-copilot-powerbi/original/)
- [HTML на опубликованном NDJSON](09-github-copilot-powerbi/published-sample.html)
- [Данные и инструкция восстановления](09-github-copilot-powerbi/original/PROVENANCE.md)
