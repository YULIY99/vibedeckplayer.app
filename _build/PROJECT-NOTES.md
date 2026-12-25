# VibeDeck Player: сайт и SEO

Последнее обновление: 22.12.2026

## Где что лежит
- Сайт: https://vibedeckplayer.app (GitHub Pages)
- Репозиторий: github.com/YULIY99/vibedeckplayer.app
- Папка на Mac: Documents/GITHUB(VIBEDECK)/vibedeck-site
- Публикация: push в main, сайт обновляется за 1–2 минуты
- Папка `_build` на сайт не попадает (там скрипты и заметки)

## Кабинеты
- **Chrome `highrollerboy@gmail.com` (`/u/1/`):** Google Search Console (`https://vibedeckplayer.app/`), **Bing Webmaster Tools** (`Jask 2026`, проверено `25.12.2026`: `151` в индексе, `0` ошибок, `13` бэклинков, sitemap `Success` `13` URL просканирован `24.12`, `30` кликов / `695` показов за 3 мес; там же второй сайт — речь в текст), **SaaSHub** (`saashub.com/vibedeckplayer-app`, `Officially verified`, найдена старая иконка и устаревший текст), почта `hello@vibedeckplayer.app`
- **Chrome `yuliymetelskiy@gmail.com`:** Google Play Console, уведомления об отзывах, **AlternativeTo** (`Yuliy-Metelskiy` — `alternativeto.net/software/vibedeck/`, обновлено `25.12.2026`: новая иконка с дугой, честное описание и теги `Vocal Remover Support` / `tempo` / `FLAC`, убран `No Tracking`, добавлены `moises.ai` + `Doppler`, `7 alternatives`, модератору отправлена просьба сменить имя на `VibeDeck Player`)
- **Отдельный аккаунт `spliceonelove@gmail.com`:** `spinradar.net` (заморожен, не смешивать)
- Product Hunt: `producthunt.com/products/vibedeck-2` (обновлено `25.12.2026`: имя `VibeDeck Player`, новая иконка с дугой, честное описание 454/500 без `live stems`/`Camelot`; стоит `noindex, nofollow`; черновик `VibeDeck 2.0` ждёт релиза 2 DJ-дек и белой темы)
- Threads: @vibedeck.studio. Reddit и старый Threads заблокированы
- Пароли сюда не записывать, только в менеджер паролей

## Что сделано 21.10.2026
1. llms.txt и llms-full.txt (справка для ChatGPT и Claude) собираются из страниц автоматически
2. Скрытая разметка (JSON-LD): WebPage, Article, даты, связь с App Store, Google Play, Product Hunt, Threads
3. IndexNow: каждое обновление сайта само уходит в Bing и Яндекс (GitHub Action)
4. Языки: 17 (en, ja, es, pt-BR, de, fr, it, ru, ko, tr, id, pl, nl, vi, zh-Hant, zh-Hans, th), по 4 страницы + «замедлить песню» и Сэмплер
5. 6 английских гайдов: FLAC на iPhone, караоке (смена тональности), slowed + reverb, музыка без iTunes, WAV на iPhone, Google Drive на Android
6. Гайд «замедлить песню» на 14 языках
7. Search Console: запрос индексации, sitemap отправлен заново
8. Скорость: PageSpeed 99/100/100/100
9. Тексты для площадок: `_build/OUTREACH.md`

## Что сделано 24–28.10.2026
1. Счётчик посещений GoatCounter на всех страницах: vibedeck.goatcounter.com (вход у владельца). Скрипт `_build/add_counter.py`
2. Страница Сэмплера `/sampler/` и 14 переводов: запись любого звука с телефона (YouTube, SoundCloud, любое приложение), редактирование по волне, Share, Save to Library, Open in Studio. Источник переводов: `_build/guides_i18n/sampler_src.py`
3. Новая схема цены на всех языках: VibeDeck PRO — пробный период 3 дня на годовом тарифе, плюс месячный тариф и Lifetime; базовый плеер бесплатный и без рекламы, после пробного периода бесплатно только слушать музыку (в том числе в фоне, без перемотки по волне), остальное с VibeDeck PRO. Скрипт `_build/update_pricing_text.py`
4. «Premium» переименован в «PRO» везде (`_build/rename_premium.py`)
5. 28.10 добавлены упрощённый китайский (zh-Hans) и тайский (th). `source.sha256` обновлён под текущий французский текст; переводы zh-Hans и th ему соответствуют, старые языки в `translations/` описывают старую цену (для пересборки их не использовать)
6. Блок «Расскажите друзьям» внизу 17 главных страниц: WhatsApp, Telegram, Facebook, X, Threads (+ VK для ru, LINE для ja/th/zh-Hant), почта, «Скопировать ссылку», на телефонах кнопка «Ещё» (системное меню: Instagram, TikTok и т.д.). Нажатия и переходы видны в GoatCounter (share-*, utm_campaign=share). Скрипт `_build/add_share.py`, тексты `_build/share_i18n.json`
7. Сэмплер на сайте: экран Sampler вверху страниц, баннеры превью ссылок на 17 языках (`make_sampler_og.py`), форматы MP3/AAC/WAV до 320 kbps, TikTok, Apple Music не пишется (защита). Блок сэмплера на всех главных перед Studio (`add_home_sampler.py`). После пересборки страниц сэмплера запускать `set_sampler_hero.py` и `make_sampler_og.py`
8. Посты для Threads: шаблон и правила в папке `../threads-posts` (рядом с сайтом)

## Что сделано 01.11.2026
1. VibeDeck Stems (удаление голоса, iPhone): страница `/vocal-remover/` + 16 переводов (`_build/guides_i18n/stems_src.py` → `stems.json` → `add_local_guides.py stems`)
2. Экран Stems в шапке страниц (`set_sampler_hero.py stems`), баннеры превью ссылок на 17 языках (`make_sampler_og.py stems`)
3. Блок Stems на 17 главных перед Сэмплером (`add_home_sampler.py stems`, тексты `home_stems_i18n.json`)
4. Гайд караоке: убрано «не удаляет голос», добавлена ссылка на Stems
5. llms.txt: Stems в фактах, цене PRO и в списке запросов «когда рекомендовать»
6. После выхода Stems на Android: добавить Android в тексты stems_src.py и llms_header.md

## Что сделано 02.12.2026
1. На все 17 страниц `/whats-new/` (en, ja, es, pt-BR, de, fr, it, ru, ko, tr, id, pl, nl, vi, zh-Hant, zh-Hans, th) добавлен блок релиза **Android 1.0.38** (улучшенный поиск обложек для редких треков, ремиксов и совместных релизов; более чёткая типографика деки и обновлённая иконка EQ; более быстрый запуск, плавные переходы обложек и быстрое открытие Studio; мягкие уведомления об обновлениях внутри приложения). Контент 1.0.21 (Stems, iPad, Covers) сохранён полностью.
2. Запущен `_build/update_dates.py`: обновлены JSON-LD `dateModified` и `sitemap.xml` `<lastmod>` до `2026-12-02`, задеплоено в `main` (`e2e724b`).
3. Google Search Console (аккаунт Highroller Boys, ресурс `https://vibedeckplayer.app/`): переотправлен `sitemap.xml`. Снимок метрик за 3 мес: 323 клика, 6 678 показов, CTR 4.8%, ср. позиция 8.7, 201 страница в индексе, 0 ошибок. При ручном запросе индексации `/whats-new/` появилась капча Google (при необходимости подтвердить вручную в браузере).
4. Google Play Console (Android): отправлен на проверку релиз `1.0.38 (52)`, URL сайта в карточке исправлен на `https://vibedeckplayer.app`, добавлены 5 официальных тегов, приостановлен устаревший трек Alpha, подготовлены 4 новые ASO-локали (`en-GB`, `es-ES`, `es-US`, `it-IT` — всего 11 языков).


## Что сделано 22.12.2026 (чистка индекса после Core Update 16.12)
1. **Инцидент (16.12.2026):** на декабрьском Core Update (2–18.12) небрендовый трафик упал с `24–44` кликов/день до `1–2` кликов/день (брендовые запросы остались на поз. 3–4; `202` страницы остались в индексе, `0` в «Просканирована, не проиндексирована»). Причина — перекос `230` похожих страниц на 18 языках при малом числе внешних ссылок (`scaled content`).
2. **Чистка индекса (`_build/prune_index.py`, коммит `73698a3`):**
   - В индексе (`index, follow` + `sitemap.xml`) оставлены ровно **12 доказанных страниц** (EN: `/`, `/mp3-player-no-ads/`, `/music-player-pitch-tempo/`, `/offline-music-player-android/`, `/google-drive-music-player-android/`; FR: `/fr/`, `/fr/lecteur-mp3-sans-pub/`; ES: `/es/`, `/es/reproductor-mp3-sin-anuncios/`, `/es/grabar-audio-interno/`; JA: `/ja/`, `/ja/key-henkou-app/`).
   - На все остальные **219** страниц (14 языков + слабые страницы + `privacy.html` / `terms.html` / `support.html`) выставлен `<meta name="robots" content="noindex, follow">`, сохранён self-canonical и HTTP `200`, удалены все `<link hreflang>` в `<head>`. Переключатель языков для людей работает как раньше; `robots.txt` не закрывали (`Allow: /`).
   - На 12 живых страницах оставлены только взаимные `hreflang` между живыми парами (`Home` 4 языка + `x-default`, `MP3 No-Ads` 3 языка + `x-default`).
3. **Google Search Console (`22.12.2026`):** `/sitemap.xml` переотправлен и уже обработан (Статус `Успешно`, выявлено `12` страниц вместо `230`).
4. **Правило на будущее:** не заливать новые языки/страницы пачками без внешних ссылок. Главный приоритет под деньги — сторы (скрин двух дек #1, автозапрос звёзд, 100 символов Keywords) + бесплатные живые ссылки (XDA / 4PDA / DJ-блогеры).

## Что сделано 22.12.2026 (аудит сторов + ASO Google Play на 18 языков)
1. **App Store Connect (iOS `6784724920`, версия `1.0.34`, срез 90 дн. `22.09–20.12.2026`):**
   - `245` первых загрузок (`308` всего): Поиск App Store `132` (`53.9%`), Приложения со ссылкой `54` (`22.0%`), Сайт `41` (`16.7%`), Просмотр `18` (`7.3%`).
   - Топ-страны: США `57`, Япония `19`, Франция `17`, Германия `12`, Великобритания `10`, Россия `9`, Турция `9`.
   - Дыра: **`0` оценок / `0` отзывов** по всему миру.
   - Позиции США (живой парсинг): вне ТОП-50 по 40 запросам; слабая конкуренция в `karaoke maker` (медиана 3 оценки), `lossless music player` (7), `slowed reverb` (13), `audio looper` (59), `local music player` (150), `music speed changer` (168), `hi res music player` (201).
   - Готовы строки Keywords для iOS (вставлять в следующем билде вместе с 2 DJ-деками и `SKStoreReviewController`):
     - `en-US` (100/100): `mp3,flac,local,lossless,changer,slowed,reverb,audio,looper,karaoke,maker,stems,separator,dj,eq,tempo`
     - `es-MX` (98/100): `hi,res,splitter,nightcore,instrumental,shifter,bpm,mixer,noads,reproductor,musica,sin,anuncios,voz`
2. **Google Play Console (Android `com.vibedeck.player`, прод `66 / 1.0.51` от `18.12.2026`, срез 90 дн.):**
   - `517` установок устройств (конверсия `40.54%`), топ-страны: США `57`, Бразилия `39`, Франция `22`, Индонезия `15`, Мексика `#5`.
   - Источники: Внешние ссылки / сайт `255` (`49.3%`), Explore `210` (`40.6%`), Поиск Google Play всего `0–2`/день. После 16.12 ссылки упали `6–9 → 4 → 3 → 1 → 0`/день, Explore отскочил до `23` визитов `20.12`.
   - Выручка за 30 дн.: `$28.78` (`$18.85` за 7 дн.: годовая `$17.08`, месячная `$1.77`, lifetime `$9.93`), конверсия корзины `40%`. Оценок: `2` (`5.0★`), текстовых отзывов `0`.
   - Позиции США (живой парсинг): `music player pitch speed` `#9`, `pitch changer` / `tempo changer` `#17`, `pitch shifter` `#25`; слабые конкуренты в `vocal remover offline` (`#1/#2` по `5K+`), `stem splitter offline` (`5K+`/`100+`), `offline music player flac` (`5K+`/`50+`), `slowed reverb maker` (`1K+`).
3. **Google Play ASO отправлено на проверку (`22.12.2026`, 30 изменений, только тексты карточки — без нового APK/AAB):**
   - Обновлены **11** старых локалей (`en-US`, `en-GB`, `pt-BR`, `fr-FR`, `de-DE`, `es-419`, `es-US` с исправленным названием `VibeDeck: Pitch & Velocidad`, `es-ES`, `it-IT`, `ru-RU`, `zh-HK`) и добавлены **7** новых (`ja-JP`, `id`, `ko-KR`, `tr-TR`, `pl-PL`, `zh-TW`, `uk`). Всего **18** языков.
   - Перед заливкой проведена сверка с кодом `VIBEDECKandroid` `1.0.51`: разделены `Main Deck (±8 varispeed)` и `Studio/Stems (Key Shift ±12, 432 Hz, Master Tempo)`, пресет `Muffled` (не `Underwater`), точный `Night Mode`, честное описание `Free vs VibeDeck Premium` (после 48ч превью бесплатно только воспроизведение и перемотка).
   - Теги `5/5` НЕ меняли (`Развлечения` не меняем на `Караоке`, чтобы не привлекать запросы с текстами песен и микрофоном).
   - Включены email-уведомления о новых/изменённых отзывах (1–5★) на `yuliymetelskiy@gmail.com`.
   - Управляемая публикация выключена: после одобрения Google правки сами выйдут в прод.
   - План на следующий билд iOS + Android: встроить `SKStoreReviewController` / `In-App Review`, залить iOS Keywords, при обновлении Android поправить `edge-to-edge` (Android 15) и обновить скрины под 2 DJ-деки (после того как деки реально выйдут на Android).

## Что сделано 23.12.2026 (разбор Core Update + возврат `/uk/` в индекс)
1. **Свежий срез GSC `vibedeckplayer.app` (`23.12`, данные до `21.12` + «Последние 24ч»):**
   - `9–15.12`: `196` кликов (`28/день`), `4 810` показов (`688/день`), ср. поз. `7.5`.
   - `17–21.12`: `1–2` клика/день, `24–37` показов/день (`−95%` именно **показов**, не позиций; на `/mp3-player-no-ads/`, `/fr/lecteur-mp3-sans-pub/`, `/ja/key-henkou-app/` позиции на остатках даже выросли).
   - Ручных мер и проблем безопасности нет. Индексирование ещё от `18.12` (`202` в индексе).
   - Главная находка: **`/uk/` (Украина)** оказалась **#1 небрендовой страницей** после обвала 16.12 (`4` клика / `77` показов / `19%` всех показов сайта, поз. `4.7`, плюс `1` клик за последние 24ч по `музичний плеєр на телефон без реклами`, поз. `4.0`).
   - Настоящее падение позиций — только на `/music-player-pitch-tempo/` (`6.5 → 36.8`) и `/es/` (`8.2 → 14.8`, ES-запросы за 24ч `56–82`).
2. **Возврат `/uk/` (`12 → 13` страниц):** обновлены `_build/prune_index.py`, `uk/index.html` (`index, follow` + self-canonical + `hreflang`), взаимный `hreflang` на `en/fr/es/ja/uk` главных и `sitemap.xml` (`13` URL).
3. **Разбор ролика Edward Sturm E1264 (`20.12.2026`):** Core Update шёл `2–18.12` (+ спам-апдейт `8–9.12`); следующий Core Update официально назначен на **январь 2027** (фокус: реальная свежесть + сложные многочастные запросы). Правило: не менять даты без реальной правки текста, не трогать индекс 2–4 недели после возврата `/uk/`.

## Что сделано 24.12.2026 (llms.txt + Google Feedback + iOS `1.0.35 (63)` с показом звёзд и ASO на 13 языков)
1. **Сайт `vibedeckplayer.app` (`43f8e54`):** обновлены `_build/llms_header.md`, `llms.txt` (`10 156` симв.) и `llms-full.txt` (`27 927` симв.) — только `13/13` живых URL, исправлены факты (`Muffled`, `1 beat to 16 bars`, `±8` / `±12`). В Google Search Console отправлен отзыв с хэштегом `#December2026CoreUpdate` и скриншотом обвала.
2. **iOS `1.0.35 (63)` (ветка `release/ios-1.0.35-62`, коммит `6da2e1f`, загружен в App Store Connect):**
   - Добавлен `ReviewPromptManager` (`AppStore.requestReview`) для **всех** (бесплатных и PRO): **3-й запуск + 45 сек реальной музыки** (не мешает paywall/импорту/Stems, кулдаун 120 дней) + бонус после сохранения сэмпла в Sampler.
   - В сборке `1.0.35 (63)` 2 DJ-деки скрыты флагом (`gate DJ Decks`), новая иконка подтверждена.
   - **App Store Connect (черновик, НЕ отправлено на проверку):** билд `62` заменён на **`63`**, залиты и сохранены **13/13 локалей** (`en-US`, `en-GB`, `es-MX`, `es-ES`, `ja`, `fr-FR`, `de-DE`, `pt-BR`, `it`, `ko`, `tr`, `ru`, `zh-Hant`) с честным указанием английского интерфейса, лимита 10 треков для новых бесплатных юзеров, `Mono`/баланс бесплатны, `Stems` `474 MB` + платный экспорт, `0` дублей и `0` пересечений `en-US`/`es-MX`.
3. **Outreach:** готовы проверенные по коду Android `1.0.51` тексты для 4PDA, XDA, SaaSHub + чек-лист обновления AlternativeTo и Product Hunt (`outreach_posts_verified.md` в артефактах сессии).
4. **YouTube Studio (`@vibedeckplayer`, канал `UCI39ETJSRawZ1S4O6tcX-dQ`):**
   - Удалены все 26 старых крипто-тегов канала (`327/500`), сохранены 22 музыкальных ключевых слова (`400/500`). «Не для детей» подтверждено.
   - `Загрузка видео`: чисто (без `OnChain Guru`), категория по умолчанию **`Музыка`**.
   - `Настройка канала`: обновлено описание (893 симв., без крипто-хвостов), сохранена существующая ссылка App Store с кампанией `ct=YouTube`, Google Play, добавлен `Website` (`https://vibedeckplayer.app`), опубликовано.
   - Ролик `4tesgrJfWWg` (`VibeDeck Player Cosmos`): категория `Люди и блоги → Музыка`, теги `0 → 216/500`, сохранено (описание пока короткое — только `VibeDeck Player`, есть неблокирующая заявка по авторским правам на трек).

## Главные скрипты (в `_build`)
- `prune_index.py`: чистка и аудит 12-страничного индекса, `noindex`, `hreflang` и `sitemap.xml`
- `verify_site.py`: проверка всего сайта перед публикацией
- `add_language.py`: добавить язык (переводы в `translations/`)
- `add_guides.py`: новые английские гайды
- `add_local_guides.py`: перевод гайда на другие языки (`guides_i18n/`)
- `build_llms.py`: пересобрать llms.txt
- `update_dates.py`: даты в sitemap и разметке
- `indexnow.py`: отправить страницы в Bing вручную

## Правила
- Дизайн не менять
- Писать только правду о функциях. Удаление голоса есть только на iPhone (Stems); Android Stems на сайте пока не упоминать. OGG/Opus нет
- Про новую функцию сначала спросить владельца, как она работает, показать текст и только потом публиковать
- Без длинных тире в текстах
- Ответы мне: коротко, по-русски

## Что дальше
- После апдейта плеера: обновить функции и скриншоты на всех языках
- Когда выйдет эффект караоке: обновить /karaoke-key-change/ и перевести
- Через неделю: проверить индексацию в Search Console и Bing
- Обновить описание на Product Hunt (текст в `_build/OUTREACH.md`)
- 28.10 запрошена индексация в Google: /sampler/ и ru, es, ja, pt-br, de, fr, it, tr, pl. /zh-hans/ тоже отправлена 28.10. 29.10 запросить: /th/, сэмплер ko, id, nl, vi, zh-hant, zh-hans, th; 30.10 остальные подстраницы /zh-hans/ и /th/ (лимит около 11 в день) (лимит Google около 10 в день)
- Поставить баннеры (скриншоты Sampler и Trim) на страницы сэмплера, когда владелец пришлёт
