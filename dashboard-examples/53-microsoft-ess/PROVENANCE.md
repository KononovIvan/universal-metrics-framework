# Employee Self-Service Adoption Intelligence
Source: https://github.com/microsoft/ESS ; MIT License (Stephanie Downey). Five relevant original screenshots and four author-provided synthetic datasets plus license copied with matching Git SHA. Original PBIX 6,268,041 bytes: https://github.com/microsoft/ESS/blob/main/ESS%20Dashboard%20-%20DEMO%20PBIX.pbix ; not copied or executed. Source README explicitly says synthetic demo; screenshot 25 conversation users, 168 sessions. Relevant pages 01/04/05/07/09, excluded 02/03/08 time/impact/value pages, 06 individual transcript details not assessed. 01/04/05/09 visually inspected. 01: top KPI cards + weekly activity + department/country; repeat usage and DAU/WAU/MAU are valuable. Weaknesses: no target-population denominator on screenshot, too many equally prominent KPIs, raw department counts not normalized, no cohort retention. 04/05/09 relevant operational quality, not financial impact. No independent endorsement or actual company size established. Data may differ from screenshot; verify before claiming replica. 
- images/01-organization-adoption.png: bc69620ba4d8333a7265a451e79f3606d8236d92
- images/04-conversation-outcomes.png: cf973259deeffe37759f567fa9e8cafaaa00829d
- images/05-agent-feedback.png: 603c71abf5a687841a2ec5eb6ff156e52627e08d
- images/07-metric-glossary.png: 5943ff0b9fe4091dba5f4d4da6e27118b510bf7e
- images/09-improvement-opportunities.png: ec8aa6973940069a8ac8bd2a8fb7225bfb0bf821
- SampleData/ConversationTranscripts.csv: 5908a9cb4b051de05a359443511ba2f29a2fe893
- SampleData/OrgData.csv: 11ba456d702cb1ddfb59f05f332d9d68f12f15ba
- SampleData/agent-registry.csv: d33e9b54cd52b7ba2e858c30d228a75bb6268901
- SampleData/feedback-events.csv: 8c165221bda82e3dd9cb3a877b9f56f2cc7f7e5c
- LICENSE: ea6922f4a07e760918c06ea4127e4babb9cb2870
## Проверка авторских данных и HTML
Исходные ConversationTranscripts.csv и OrgData.csv прочитаны и разобраны CSV/JSON парсером: 168 строк, 0 ошибок, 25 distinct UPN, 24 с 2+ sessions (96%), 109 resolved (64.9%), 30 abandoned, 21 escalated, 8 unknown. 5 недель (30,40,40,30,28 sessions; 18,22,19,13,17 users) и разрезы по отделам/странам совпадают с оригинальными экранами. 25 org rows не доказательство полного headcount. Сохранены sample-aggregates.json и adoption-reconstruction.html — частичная статическая реконструкция (не галерея), на исходных авторских данных, DAU/feedback и фильтры не реализованы, браузерный рендер и точный DAX не проверены. Не считать полным воспроизведением.