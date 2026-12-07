# Получение авторских исходников 001 — 2026-12-07
Не каталог принятых эталонов. Пользователь запросил получить полные исходники уже найденного, без нового поиска. Подтверждены три upstream с настоящими бинарными файлами и лицензиями.

## Полные upstream архивы (ссылки привязаны к коммитам)
- D010: https://github.com/microsoft/ESS/tree/201a8fae91e0eea5de89d4314c8bf44c9dab4249 ; ZIP https://github.com/microsoft/ESS/archive/201a8fae91e0eea5de89d4314c8bf44c9dab4249.zip
- D012: https://github.com/github-copilot-resources/copilot-metrics-viewer-power-bi/tree/219d773d3d3b86628d51091ef5be85a1ba62c420 ; ZIP https://github.com/github-copilot-resources/copilot-metrics-viewer-power-bi/archive/219d773d3d3b86628d51091ef5be85a1ba62c420.zip
- D016: https://github.com/microsoft/GitHubCopilotPanel/tree/9473576209f803e656b33459362ec870a71b2bcd ; ZIP https://github.com/microsoft/GitHubCopilotPanel/archive/9473576209f803e656b33459362ec870a71b2bcd.zip

## Фактически сохранено в main
29 файлов, 10714410 байт. Git blob SHA совпал с авторским в каждом перенесённом файле. Повторно проверено дерево main. Сохранены лицензии. Данные синтетические, не корпоративные production.

| Путь относительно dashboard-examples/source-archive | Bytes | Git blob SHA |
|---|---:|---|
| D010/LICENSE | 1073 | ea6922f4a07e760918c06ea4127e4babb9cb2870 |
| D010/README.md | 21424 | 854a2d050ffa6f7c400577519af915e326aa54a3 |
| D010/images/01-organization-adoption.png | 195506 | bc69620ba4d8333a7265a451e79f3606d8236d92 |
| D010/images/04-conversation-outcomes.png | 269717 | cf973259deeffe37759f567fa9e8cafaaa00829d |
| D012/LICENSE.txt | 1055 | 960dbdff20f7654874b353e66875263ae996d837 |
| D012/README.md | 9869 | 0b939c92e53b02acdf0e8208fce9bb1629b4da0a |
| D012/samples/GitHub Copilot - Adoption Details.pbix | 1260878 | ffcab9a2ef570c802a7e97032341c873ff74fadf |
| D016/GitHub Copilot Panel.pbit | 162040 | d7465f08ff3c2efd68311630f538d1ce6554afa0 |
| D016/Images/pages/00-start.png | 183729 | fe1d8f5806e1786e327bd2c746a76c9aca2f7ed4 |
| D016/Images/pages/01-exec.png | 203516 | 6e3e2c4da9b8f8ec092437d4f5072ab002799e62 |
| D016/Images/pages/02-reach.png | 209940 | 6b91b4818ab76fd7c64a9daaaa9a015a3a6c3132 |
| D016/Images/pages/03-depth.png | 180249 | bf57b348630ca17f71701d052d15878d87def3e0 |
| D016/Images/pages/04-value.png | 223927 | 03d8654ddb5bcd24970ee2c6f449ee1f59e57d29 |
| D016/Images/pages/05-models.png | 234858 | 42542dd505868051838fa33ff6a8be5ef0955e87 |
| D016/Images/pages/06-appendix.png | 332476 | 872cdb4e71c216d423e1847c304037b5e598cae3 |
| D016/Images/source/GitHub Copilot Panel - Sample.pdf | 1057072 | 1b86c2c2f198ef6b193e1bfa4f6cd9fdbea965c7 |
| D016/LICENSE | 1142 | 96a394c43c3f1b72e8edf4397e39f162c3007166 |
| D016/README.md | 7275 | 680cf3859b9ce4daeff91966e4041f0599fc2184 |
| D016/docs/BUILD.md | 5968 | 2bf4c4663f954dca4122ba302693cf95ad6c0957 |
| D016/docs/INTERPRETING.md | 6446 | 6c98024a1a99bac705b2b2f3d45792f90a43a60d |
| D016/docs/MEASURES.md | 4906 | dd1c3f452442fccbda543d59456de21d7583b70c |
| D016/sample-data/FeatureLadder.csv | 335 | 10fcedf1cb436cbc6394ed07669bd01a1e6adc45 |
| D016/sample-data/GitHubActivityBreakdownByFeatureMetrics.csv | 2406001 | 550e0656a56a5d3b5349ec342db33b4d1616605b |
| D016/sample-data/GitHubActivityBreakdownByLanguageModelMetrics.csv | 2284678 | 9f936cddcb4d2561d4a5d96434503281a63ee7f9 |
| D016/sample-data/MetricGlossary.csv | 4424 | 30c74b17284a04e29e55d38713687524a6dfb887 |
| D016/sample-data/ModelClass.csv | 822 | 79178ecde974cace26df6fdb7470ed026a5a7c53 |
| D016/sample-data/PeopleMetaData.csv | 900771 | a1396c9a41a36eabb85a10b4ccd29c75da6a361e |
| D016/sample-data/PersonGitHubActivityMetrics.csv | 541176 | fb7f8573e0bbb933c02364254cbd4830f1098ec1 |
| D016/sample-data/README.md | 3137 | f8d1884e5d863478e7ebed15b12743b3e4ec1283 |

## Недостающие файлы и блокеры
- D010: PBIX 6268041 bytes, SHA 732959a4b76a033dfa9241fa480e9985797aba40: base64 получен, перенос большого blob оборвался (h2 protocol error). Ссылка https://github.com/microsoft/ESS/blob/201a8fae91e0eea5de89d4314c8bf44c9dab4249/ESS%20Dashboard%20-%20DEMO%20PBIX.pbix ; PBIT, PPTX, MP4, SampleData, оставшиеся изображения пока в upstream, не скопированы.
- D016: PBIT, все 7 PNG, PDF, 8 файлов sample-data и 4 документа/лицензия сохранены. Не подтверждён перенос двух CSV (timeout): GitHubActivityBreakdownByLanguageFeatureMetrics.csv (4697763 bytes, 334d7b01cece41198363b83cbfa1c376febd9087), GitHubActivityBreakdownByModelFeatureMetrics.csv (3364675 bytes, 9e669cf3547788d6480b11e3cfdca0162d1c8986). Прочие docs/scripts/video также не полностью скопированы. В upstream полный набор. Локальная копия не готова для гарантированного refresh.
- D012: PBIX сохранён. JSON sample 9443687 bytes, SHA b46db8858aaf06c64763448641819bf3a20677a9, находится в upstream; прочие изображения/скрипт не перенесены.
- Прямое скачивание через container curl не прошло DNS. Work handoff отклонён. В текущем окружении Power BI Desktop не запущен; структура ZIP/PBIX, DAX, рендер и interactive runtime не проверены. PDF и семь PNG получены, но в этом сеансе визуально не проаудированы.
- Остальные кандидаты SaaS/closed source: полные редактируемые workbook/данные не подтверждены, не выдавать пользовательскую реконструкцию за оригинал.

Следующий шаг: получить полные ZIP из фиксированных upstream, распаковать, проверить и запустить Power BI Desktop; D016 начать визуальный аудит по сохранённым полным семи PNG и PDF. Никаких принятых эталонов; index.html/manifest.json не менять до прохождения критериев.
