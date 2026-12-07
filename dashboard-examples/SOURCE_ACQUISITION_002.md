# Получение исходников 002 — 2026-12-07
Продолжение SOURCE_ACQUISITION_001.md по запросу продолжить с чекпоинта. Новый поиск не запускался.
## Фактически сохранено и проверено
Коммиты 8d5f2ab599d4f65452c56999198238226eac4443 и b349457f0fb5b4121be861c3b5778102874b26a9. Повторное чтение recursive tree main: 42 файла в source-archive, 13 737 909 байт, D010=11, D012=7, D016=24. Прирост 13 файлов, 3 023 499 байт. Для новых файлов подтверждена идентичность SHA upstream.
- D010: добавлены 02-time-to-knowledge, 03-business-impact, 05-agent-feedback, 06-conversation-details, 07-metric-glossary, 08-measuring-value-over-time, 09-improvement-opportunities (PNG). Все 9 авторских PNG теперь сохранены.
- D012: добавлены main_dashboard, activity_dashboard, user_activity_dashboard, kpi_savings (PNG); оригинальный PBIX сохранён ранее.
- D016: добавлены авторские docs/scripts/check_pbit_defaults.py и check_unapplied_sync.py. Скрипты не запускались.
## Визуальная проверка
D016: VISUAL_AUDIT_001.md; 7 из 7 авторских PNG просмотрено, E2 статический, component reference, не принят. D010: 2 из 9 PNG просмотрено (01 organization adoption и 04 conversation outcomes); отчёт показывает active users, repeat usage, resolution, ratings, outcomes by topic, но на этих страницах нет полной базы eligible users и когортного retention. E1, pending. D012: README прочитан, 4 снимка сохранены, визуально не проверены; источник заявляет usage/engagement/feature usage, финансовая часть содержит допущение 3.5 h/week; статус pending, E0.
## Блокеры и незакрытое
Первая партия превышала лимит числа вызовов; 8 успешно созданных blob затем отдельно закоммичены; следующая партия завершилась успешно. Полные ZIP по pinned ссылкам SOURCE_ACQUISITION_001 не скачаны. Большие файлы D010 demo PBIX и templates, D012 sample JSON и два CSV D016 остаются вне локального архива; прежние ошибки переноса не устранены. Полные upstream деревья всех трёх репозиториев прочитаны. Power BI Desktop недоступен в текущем чате, refresh, DAX и runtime не проверены. Не выполнять реконструкцию до отбора. Никаких новых принятых эталонов.
## Следующий шаг
1. Получить полные upstream ZIP по закреплённым коммитам с машины с сетевым доступом и Power BI Desktop. Если такой возможности нет, сохранить оставшиеся небольшие файлы (D010 SampleData, setup docs, D016 DATA-SOURCES/TESTING/PREVIEW и D012 скрипт/прочие изображения) через GitHub партиями до 5 файлов; проверять SHA. Не считать частичную копию полной.
2. Просмотреть оставшиеся 7 PNG D010 и все 4 D012, провести аудит по RUBRIC.md; не выдавать неполное за эталон.
3. Запустить авторские проверки D016 на PBIT и проверить refresh после получения CSV; сверить определения и визуальные дефекты.
