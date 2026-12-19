# Live Multilingual News & Sensationalism Radar (TR · DE · UK)

An automated, serverless data journalism pipeline built with **Python** and **GitHub Actions** that tracks real-time sensationalism and crisis-framing rates across Turkish, German, and British news feeds every 24 hours.

## Methodology
* **Markets Monitored:** Türkiye (`TR_Ekonomi`), Germany (`DE_KI_Politik`), United Kingdom (`UK_AI_Tech`)
* **Automation:** Scheduled daily cron job (`0 6 * * * UTC`) appending longitudinal observations to `radar_kayitlari.csv`
* **Metric:** Share of top-25 news headlines containing high-arousal crisis/alarm lexical triggers
