#!/usr/bin/env python3
"""Wire internal links to the 18 visualizer pages and add VibeMod to all 17 whats-new pages.

Idempotent: safe to re-run. Never touches the 8 pages under moratorium (a5dfe61)
and never alters <title> or <h1> on any existing page.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 1. Seven non-moratorium EN pages to link to /music-player-with-visualizer/
EN_LINK_PAGES = [
    "offline-music-player-iphone/index.html",
    "offline-music-player-android/index.html",
    "best-offline-music-player/index.html",
    "music-player-pitch-tempo/index.html",
    "bass-booster/index.html",
    "dj-app/index.html",
    "dj-equalizer/index.html",
]

# 2. All 17 locale homepages: (home_rel, anchor_href_substring, viz_href, viz_label)
LOCALE_HOMES = [
    ("de/index.html", "/de/dj-equalizer/", "/de/musik-player-mit-visualizer/", "Musik-Player mit Audio-Visualizer (VibeMod)"),
    ("es/index.html", "/es/ecualizador-dj/", "/es/reproductor-musica-visualizador/", "Reproductor de música con visualizador de audio (VibeMod)"),
    ("fr/index.html", "/fr/egaliseur-dj/", "/fr/lecteur-musique-visualiseur/", "Lecteur musique avec visualiseur audio (VibeMod)"),
    ("id/index.html", "/id/equalizer-dj/", "/id/pemutar-musik-visualizer/", "Pemutar musik dengan audio visualizer (VibeMod)"),
    ("it/index.html", "/it/equalizzatore-dj/", "/it/lettore-musica-visualizzatore/", "Lettore musicale con visualizzatore audio (VibeMod)"),
    ("ja/index.html", "/ja/dj-equalizer/", "/ja/music-visualizer/", "オーディオビジュアライザー付き音楽プレイヤー（VibeMod）"),
    ("ko/index.html", "/ko/dj-equalizer/", "/ko/music-visualizer/", "오디오 비주얼라이저 음악 플레이어 (VibeMod)"),
    ("nl/index.html", "/nl/dj-equalizer/", "/nl/muziekspeler-met-visualizer/", "Muziekspeler met audio visualizer (VibeMod)"),
    ("pl/index.html", "/pl/korektor-dj/", "/pl/odtwarzacz-muzyki-wizualizator/", "Odtwarzacz muzyki z wizualizatorem audio (VibeMod)"),
    ("pt-br/index.html", "/pt-br/equalizador-dj/", "/pt-br/player-musica-visualizador/", "Player de música com visualizador de áudio (VibeMod)"),
    ("ru/index.html", "/ru/dj-ekvalaizer/", "/ru/pleer-s-vizualizatorom/", "Музыкальный плеер с аудиовизуализатором (VibeMod)"),
    ("th/index.html", "/th/dj-eq/", "/th/music-visualizer/", "เครื่องเล่นเพลงพร้อมวิชวลไลเซอร์เสียง (VibeMod)"),
    ("tr/index.html", "/tr/dj-ekolayzer/", "/tr/muzik-calar-gorsellestirici/", "Ses görselleştiricili müzik çalar (VibeMod)"),
    ("uk/index.html", "/uk/spovilnyty-pisnyu/", "/uk/pleyer-z-vizualizatorom/", "Музичний плеєр із аудіовізуалізатором (VibeMod)"),
    ("vi/index.html", "/vi/eq-dj/", "/vi/trinh-phat-nhac-visualizer/", "Trình phát nhạc có audio visualizer (VibeMod)"),
    ("zh-hans/index.html", "/zh-hans/dj-eq/", "/zh-hans/music-visualizer/", "音频可视化音乐播放器（VibeMod）"),
    ("zh-hant/index.html", "/zh-hant/dj-eq/", "/zh-hant/music-visualizer/", "音訊視覺化音樂播放器（VibeMod）"),
]

# 3. All 17 whats-new pages: (rel, h2, items_html)
WHATS_NEW = [
    ("whats-new/index.html", "VibeMod Reactive Lighting &amp; Audio Visualizer",
     '<li><strong>Beat-reactive audio visualizer:</strong> turn on <a href="/music-player-with-visualizer/">VibeMod</a> on the player screen for real-time lighting synced to every kick, bassline and vocal swell.</li>'
     '<li><strong>AURA &amp; live waveform:</strong> ambient artwork glow paired with crisp waveform scrubbing and live BPM readout — 100% offline with no ads.</li>'
     '<li><strong>Faster navigation &amp; Studio polish:</strong> instant Library switching, smoother Studio workflow and updated EQ controls across iOS and Android.</li>'),
    ("de/neuigkeiten/index.html", "VibeMod Licht &amp; Audio-Visualizer",
     '<li><strong>Beat-reaktiver Audio-Visualizer:</strong> aktiviere <a href="/de/musik-player-mit-visualizer/">VibeMod</a> direkt im Player für Echtzeit-Beleuchtung im Takt zu Bass und Beat.</li>'
     '<li><strong>AURA &amp; Live-Wellenform:</strong> Umgebungsfarben aus dem Cover kombiniert mit präziser Wellenform und Live-BPM — 100 % offline und ohne Werbung.</li>'
     '<li><strong>Schnellere Navigation &amp; Studio-Feinschliff:</strong> sofortiges Wechseln in der Mediathek und geschmeidigere Steuerung auf iOS und Android.</li>'),
    ("es/novedades/index.html", "Iluminación reactiva VibeMod y visualizador de audio",
     '<li><strong>Visualizador de audio reactivo al ritmo:</strong> activa <a href="/es/reproductor-musica-visualizador/">VibeMod</a> en la pantalla del reproductor para luces en tiempo real al compás de cada bajo y beat.</li>'
     '<li><strong>AURA y forma de onda en vivo:</strong> brillo ambiental de la portada junto a la forma de onda interactiva y BPM en vivo — 100 % offline y sin anuncios.</li>'
     '<li><strong>Navegación más rápida y mejoras en Studio:</strong> cambios instantáneos en la biblioteca y controles más fluidos en iOS y Android.</li>'),
    ("fr/nouveautes/index.html", "Éclairage réactif VibeMod et visualiseur audio",
     '<li><strong>Visualiseur audio réactif au rythme :</strong> activez <a href="/fr/lecteur-musique-visualiseur/">VibeMod</a> sur l’écran du lecteur pour un éclairage en temps réel synchronisé aux basses et au beat.</li>'
     '<li><strong>AURA et forme d’onde en direct :</strong> halo de couleurs de la pochette avec forme d’onde interactive et BPM en direct — 100 % hors ligne, sans pub.</li>'
     '<li><strong>Navigation plus rapide et Studio affiné :</strong> transitions instantanées dans la bibliothèque et contrôles plus fluides sur iOS et Android.</li>'),
    ("id/yang-baru/index.html", "Pencahayaan Reaktif VibeMod &amp; Audio Visualizer",
     '<li><strong>Audio visualizer mengikuti beat:</strong> aktifkan <a href="/id/pemutar-musik-visualizer/">VibeMod</a> di layar pemutar untuk cahaya real-time yang berdenyut mengikuti setiap bass dan ketukan.</li>'
     '<li><strong>AURA &amp; waveform langsung:</strong> kilau warna dari sampul lagu bersama waveform interaktif dan BPM langsung — 100% offline tanpa iklan.</li>'
     '<li><strong>Navigasi lebih cepat &amp; penyempurnaan Studio:</strong> perpindahan perpustakaan instan dan kontrol lebih halus di iOS dan Android.</li>'),
    ("it/novita/index.html", "Luci reattive VibeMod e visualizzatore audio",
     '<li><strong>Visualizzatore audio reattivo al beat:</strong> attiva <a href="/it/lettore-musica-visualizzatore/">VibeMod</a> sul player per un’illuminazione in tempo reale sincronizzata a bassi e ritmo.</li>'
     '<li><strong>AURA e forma d’onda live:</strong> bagliore estratto dalla copertina con forma d’onda interattiva e BPM dal vivo — 100% offline e senza pubblicità.</li>'
     '<li><strong>Navigazione più rapida e Studio rifinito:</strong> passaggio istantaneo in libreria e controlli più fluidi su iOS e Android.</li>'),
    ("ja/whats-new/index.html", "VibeMod リアクティブライティング＆オーディオビジュアライザー",
     '<li><strong>ビート連動オーディオビジュアライザー：</strong>プレイヤー画面で<a href="/ja/music-visualizer/">VibeMod</a>をオンにすると、キックや重低音に合わせて光がリアルタイムに脈動します。</li>'
     '<li><strong>AURA＆ライブ波形：</strong>ジャケット連動のアンビエント発光と鮮明な波形シーク・BPM表示を完全オフライン・広告なしで。</li>'
     '<li><strong>高速ナビゲーション＆Studio改善：</strong>ライブラリの瞬時切替と操作性の向上（iOS・Android対応）。</li>'),
    ("ko/whats-new/index.html", "VibeMod 반응형 조명 &amp; 오디오 비주얼라이저",
     '<li><strong>비트 반응형 오디오 비주얼라이저:</strong> 플레이어 화면에서 <a href="/ko/music-visualizer/">VibeMod</a>를 켜면 베이스와 비트에 맞춰 조명이 실시간으로 반응합니다.</li>'
     '<li><strong>AURA &amp; 라이브 파형:</strong> 앨범 커버 컬러 글로우와 선명한 인터랙티브 파형, 실시간 BPM — 100% 오프라인, 광고 없음.</li>'
     '<li><strong>더 빠른 탐색 및 Studio 개선:</strong> 라이브러리 즉시 전환과 더욱 매끄러운 조작감 (iOS · Android).</li>'),
    ("nl/nieuw/index.html", "VibeMod-verlichting &amp; Audio Visualizer",
     '<li><strong>Beat-reactieve audio visualizer:</strong> zet <a href="/nl/muziekspeler-met-visualizer/">VibeMod</a> aan op het spelerscherm voor realtime verlichting op het ritme van elke bas en kick.</li>'
     '<li><strong>AURA &amp; live golfvorm:</strong> sfeergloed uit de albumhoes gecombineerd met interactieve golfvorm en live BPM — 100% offline, zonder reclame.</li>'
     '<li><strong>Snellere navigatie &amp; Studio-updates:</strong> direct schakelen in de bibliotheek en soepelere bediening op iOS en Android.</li>'),
    ("pl/nowosci/index.html", "Reaktywne światło VibeMod i wizualizator audio",
     '<li><strong>Wizualizator audio reagujący na bit:</strong> włącz <a href="/pl/odtwarzacz-muzyki-wizualizator/">VibeMod</a> na ekranie odtwarzacza, aby światło pulsowało w czasie rzeczywistym z każdym basem.</li>'
     '<li><strong>AURA i fala na żywo:</strong> poświata z okładki albumu w parze z interaktywną falą dźwiękową i BPM — 100% offline i bez reklam.</li>'
     '<li><strong>Szybsza nawigacja i ulepszenia Studio:</strong> natychmiastowe przełączanie w bibliotece i płynniejsza obsługa na iOS oraz Androidzie.</li>'),
    ("pt-br/novidades/index.html", "Iluminação reativa VibeMod e visualizador de áudio",
     '<li><strong>Visualizador de áudio reativo à batida:</strong> ative o <a href="/pt-br/player-musica-visualizador/">VibeMod</a> na tela do player para luz em tempo real acompanhando cada grave e batida.</li>'
     '<li><strong>AURA e forma de onda ao vivo:</strong> brilho ambiente da capa junto à forma de onda interativa e BPM ao vivo — 100% offline e sem anúncios.</li>'
     '<li><strong>Navegação mais rápida e melhorias no Studio:</strong> troca instantânea na biblioteca e controles mais fluidos no iOS e Android.</li>'),
    ("ru/chto-novogo/index.html", "Реактивный свет VibeMod и аудиовизуализатор",
     '<li><strong>Аудиовизуализатор в такт музыке:</strong> включите <a href="/ru/pleer-s-vizualizatorom/">VibeMod</a> прямо на экране плеера — подсветка пульсирует в реальном времени от каждого баса и удара бочки.</li>'
     '<li><strong>AURA и живая волна:</strong> свечение в цветах обложки в паре с интерактивной волной и отображением BPM — 100% офлайн и без рекламы.</li>'
     '<li><strong>Мгновенная навигация и улучшения Studio:</strong> моментальные переходы в медиатеке и более плавное управление на iOS и Android.</li>'),
    ("th/whats-new/index.html", "แสง VibeMod ตอบสนองตามจังหวะ &amp; Audio Visualizer",
     '<li><strong>วิชวลไลเซอร์เสียงตามจังหวะแบบเรียลไทม์:</strong> เปิด <a href="/th/music-visualizer/">VibeMod</a> บนหน้าจอเครื่องเล่นเพื่อให้แสงเต้นตามทุกจังหวะเบสและกลอง</li>'
     '<li><strong>AURA และคลื่นเสียงสด:</strong> แสงสีจากปกอัลบั้มคู่กับคลื่นเสียงโต้ตอบได้และค่า BPM สด — ออฟไลน์ 100% ไม่มีโฆษณา</li>'
     '<li><strong>สลับหน้าจอรวดเร็วขึ้นและปรับปรุง Studio:</strong> เปิดคลังเพลงได้ทันทีและควบคุมได้ลื่นไหลยิ่งขึ้นบน iOS และ Android</li>'),
    ("tr/yenilikler/index.html", "VibeMod Tepkisel Işık ve Ses Görselleştirici",
     '<li><strong>Ritme duyarlı ses görselleştirici:</strong> oynatıcı ekranında <a href="/tr/muzik-calar-gorsellestirici/">VibeMod</a>’u aç, ışık her bas ve ritim vuruşuyla gerçek zamanlı titreşsin.</li>'
     '<li><strong>AURA ve canlı dalga formu:</strong> kapak renklerinden ortam parıltısı, etkileşimli dalga formu ve canlı BPM — %100 çevrimdışı, reklamsız.</li>'
     '<li><strong>Daha hızlı gezinme ve Studio iyileştirmeleri:</strong> kütüphanede anında geçiş ve iOS ile Android’de daha akıcı kontrol.</li>'),
    ("vi/co-gi-moi/index.html", "Ánh sáng phản ứng VibeMod &amp; Audio Visualizer",
     '<li><strong>Audio visualizer theo nhịp thời gian thực:</strong> bật <a href="/vi/trinh-phat-nhac-visualizer/">VibeMod</a> ngay trên màn hình phát nhạc để ánh sáng đập theo từng nhịp bass và trống.</li>'
     '<li><strong>AURA &amp; sóng âm trực tiếp:</strong> hào quang màu từ ảnh bìa kết hợp sóng âm tương tác và BPM trực tiếp — 100% offline, không quảng cáo.</li>'
     '<li><strong>Chuyển trang tức thì &amp; tối ưu Studio:</strong> mở thư viện mượt hơn cùng thao tác điều khiển nhanh nhạy hơn trên iOS và Android.</li>'),
    ("zh-hans/whats-new/index.html", "VibeMod 节拍光效与音频可视化",
     '<li><strong>实时节拍响应音频可视化：</strong>在播放界面开启 <a href="/zh-hans/music-visualizer/">VibeMod</a>，光效随每一次鼓点与低音实时脉动。</li>'
     '<li><strong>AURA 氛围光与实时波形：</strong>封面色彩光晕搭配清晰交互波形与实时 BPM 显示——100% 离线，无广告。</li>'
     '<li><strong>更快导航与 Studio 优化：</strong>曲库即时切换，iOS 与 Android 操控更加流畅。</li>'),
    ("zh-hant/whats-new/index.html", "VibeMod 節拍光效與音訊視覺化",
     '<li><strong>即時節拍感應音訊視覺化：</strong>在播放畫面開啟 <a href="/zh-hant/music-visualizer/">VibeMod</a>，光效隨每一次鼓點與低音即時脈動。</li>'
     '<li><strong>AURA 氛圍光與即時波形：</strong>封面色彩光暈搭配互動波形與即時 BPM 顯示——100% 離線，零廣告。</li>'
     '<li><strong>更快導覽與 Studio 最佳化：</strong>媒體庫即時切換，iOS 與 Android 操作更流暢。</li>'),
]


def update_en_links():
    link_html = '<a href="/music-player-with-visualizer/">music player with audio visualizer</a>'
    foot_item = '<li><a href="/music-player-with-visualizer/">Music player with audio visualizer</a></li>'
    for rel in EN_LINK_PAGES:
        p = os.path.join(ROOT, rel)
        s = open(p, encoding="utf-8").read()
        orig = s
        if "/music-player-with-visualizer/" not in s:
            # 1) Prose Also see / Related paragraph
            m = re.search(r'(<p>(?:Also see|Related):[^<]*(?:<a [^>]+>[^<]+</a>[^<]*)+)(\.</p>)', s)
            if m:
                s = s[:m.start()] + m.group(1) + f", {link_html}" + m.group(2) + s[m.end():]
            else:
                # Insert a clean Also see line at the end of the first glass box prose
                pm = re.search(r'(<div class="glass box prose"[^>]*>.*?)(</div>)', s, re.S)
                if pm:
                    s = s[:pm.start(2)] + f'<p>Also see: {link_html}.</p>' + s[pm.start(2):]
            # 2) Footer Guides nav (insert right after bass-booster or pitch-tempo if present)
            if 'href="/bass-booster/">Boost bass on iPhone and Android</a></li>' in s:
                s = s.replace(
                    '<li><a href="/bass-booster/">Boost bass on iPhone and Android</a></li>',
                    f'<li><a href="/bass-booster/">Boost bass on iPhone and Android</a></li>{foot_item}',
                    1,
                )
        if s != orig:
            open(p, "w", encoding="utf-8").write(s)
            print(f"linked EN: {rel}")


def update_locale_homes():
    for rel, anchor, viz_href, viz_label in LOCALE_HOMES:
        p = os.path.join(ROOT, rel)
        s = open(p, encoding="utf-8").read()
        if viz_href in s:
            continue
        pat = re.compile(rf'(<li><a href="{re.escape(anchor)}">[^<]+</a></li>)')
        m = pat.search(s)
        if not m:
            raise RuntimeError(f"anchor {anchor} not found in {rel}")
        new_li = f'<li><a href="{viz_href}">{viz_label}</a></li>'
        s = s[:m.end()] + new_li + s[m.end():]
        open(p, "w", encoding="utf-8").write(s)
        print(f"linked home: {rel} -> {viz_href}")


def update_whats_new():
    for rel, h2, items in WHATS_NEW:
        p = os.path.join(ROOT, rel)
        s = open(p, encoding="utf-8").read()
        if f"<h2>{h2}</h2>" in s:
            continue
        block = f"<h2>{h2}</h2><ul>{items}</ul>"
        if "</figure>" not in s:
            raise RuntimeError(f"</figure> not found in {rel}")
        s = s.replace("</figure>", f"</figure>{block}", 1)
        open(p, "w", encoding="utf-8").write(s)
        print(f"updated whats-new: {rel}")


if __name__ == "__main__":
    update_en_links()
    update_locale_homes()
    update_whats_new()
