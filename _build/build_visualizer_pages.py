#!/usr/bin/env python3
"""Generate the /music-player-with-visualizer/ page across all 18 site languages.

Reads each locale's existing <header> and <footer> from an existing localized guide
page so navigation, language links, and legal disclaimers stay 100% consistent.
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://vibedeckplayer.app"
TODAY = "2026-12-17"

# Ordered list of (code, url_path, hreflang, og_locale, badge_lang, sample_page)
LOCALES = [
    ("en", "/music-player-with-visualizer/", "en", "en_US", "en", "music-player-with-visualizer/index.html"),
    ("de", "/de/musik-player-mit-visualizer/", "de", "de_DE", "de", "de/dj-equalizer/index.html"),
    ("es", "/es/reproductor-musica-visualizador/", "es", "es_LA", "es", "es/ecualizador-dj/index.html"),
    ("fr", "/fr/lecteur-musique-visualiseur/", "fr", "fr_FR", "fr", "fr/egaliseur-dj/index.html"),
    ("id", "/id/pemutar-musik-visualizer/", "id", "id_ID", "en", "id/equalizer-dj/index.html"),
    ("it", "/it/lettore-musica-visualizzatore/", "it", "it_IT", "it", "it/equalizzatore-dj/index.html"),
    ("ja", "/ja/music-visualizer/", "ja", "ja_JP", "ja", "ja/dj-equalizer/index.html"),
    ("ko", "/ko/music-visualizer/", "ko", "ko_KR", "en", "ko/dj-equalizer/index.html"),
    ("nl", "/nl/muziekspeler-met-visualizer/", "nl", "nl_NL", "en", "nl/dj-equalizer/index.html"),
    ("pl", "/pl/odtwarzacz-muzyki-wizualizator/", "pl", "pl_PL", "en", "pl/korektor-dj/index.html"),
    ("pt-br", "/pt-br/player-musica-visualizador/", "pt-BR", "pt_BR", "pt-br", "pt-br/equalizador-dj/index.html"),
    ("ru", "/ru/pleer-s-vizualizatorom/", "ru", "ru_RU", "ru", "ru/dj-ekvalaizer/index.html"),
    ("th", "/th/music-visualizer/", "th", "th_TH", "en", "th/dj-eq/index.html"),
    ("tr", "/tr/muzik-calar-gorsellestirici/", "tr", "tr_TR", "en", "tr/dj-ekolayzer/index.html"),
    ("uk", "/uk/pleyer-z-vizualizatorom/", "uk", "uk_UA", "en", "uk/spovilnyty-pisnyu/index.html"),
    ("vi", "/vi/trinh-phat-nhac-visualizer/", "vi", "vi_VN", "en", "vi/eq-dj/index.html"),
    ("zh-hans", "/zh-hans/music-visualizer/", "zh-Hans", "zh_CN", "en", "zh-hans/dj-eq/index.html"),
    ("zh-hant", "/zh-hant/music-visualizer/", "zh-Hant", "zh_TW", "en", "zh-hant/dj-eq/index.html"),
]

DATA = {
    "en": {
        "home": "/",
        "home_name": "Home",
        "crumb": "Music player with audio visualizer",
        "title": "Free Music Player with Audio Visualizer (iPhone & Android) | VibeDeck",
        "desc": "Free offline music player with a real-time beat-reactive audio visualizer on iPhone & Android. VibeMod lighting and AURA react to every kick and bassline. No ads.",
        "og_title": "Free Music Player with Audio Visualizer (VibeMod) | VibeDeck Player",
        "eyebrow": "Visualizer",
        "eyebrow_dim": "/ VibeMod & AURA",
        "h1_plain": "Music player with a beat-reactive audio visualizer.",
        "h1_sub": "See every kick and drop",
        "lede": "VibeDeck Player turns your local music library into a live visual experience. With VibeMod reactive lighting, AURA ambience and a real-time waveform, the screen pulses to the actual bass and rhythm of your track — free to play offline with no ads.",
        "play_aria": "Play VibeDeck Player Audio Visualizer (VibeMod) demo",
        "video_name": "VibeDeck Player: Audio Visualizer (VibeMod)",
        "video_desc": "Real-time beat-reactive audio visualizer in VibeDeck Player: VibeMod lighting and dynamic player modes reacting to local music offline.",
        "statement": "Most mobile music players show a static album cover and nothing else. VibeDeck Player reads the audio signal in real time so VibeMod lighting, AURA glow and the live waveform move tightly with every kick, snare and vocal swell.",
        "feat_eyebrow": "Features",
        "feat_h2": "Built for real-time visuals",
        "features": [
            ("VibeMod reactive lighting", "Dynamic player lighting that pulses with the beat and energy of your music in real time, synced directly to the audio engine."),
            ("AURA & live waveform", "Ambient color glow drawn from your track artwork paired with a crisp interactive waveform and live BPM readout."),
            ("100% offline, all formats", "Plays MP3, FLAC, WAV, AIFF, M4A and AAC from your device with zero ads, zero tracking and full EQ and speed control."),
        ],
        "how_h2": "How to use the audio visualizer",
        "how_steps": [
            "Install <strong>VibeDeck Player</strong> on iPhone or Android.",
            "Import your local MP3, FLAC, WAV or M4A tracks or folders.",
            "Start playing any track to see the live waveform and AURA glow.",
            "Toggle <strong>VibeMod</strong> directly on the player screen to activate beat-reactive lighting.",
            "Combine it with the EQ, pitch, tempo or Studio effects — the visuals react instantly to every change.",
        ],
        "where_h2": "Where the visualizer shines",
        "where_items": [
            "<strong>Late-night listening</strong> on headphones or desk stands with ambient lighting.",
            "<strong>Car mounts and home speakers</strong> where the screen turns into a live audio display.",
            "<strong>DJs and producers</strong> checking beat energy, groove and transitions on local tracks.",
            "<strong>Hi-Res and offline listeners</strong> who want a modern music visualizer without streaming lock-in.",
        ],
        "also_label": "Also see:",
        "also_links": [
            ("/dj-equalizer/", "3-band DJ EQ and 8-band equalizer"),
            ("/bass-booster/", "boost bass with EQ"),
            ("/music-player-pitch-tempo/", "pitch and tempo control"),
            ("/audio-formats/", "supported audio formats"),
        ],
        "faq_h2": "Audio visualizer: FAQ",
        "faqs": [
            ("What is the best offline music player with an audio visualizer for iPhone and Android?",
             "VibeDeck Player is an offline music player for iPhone, iPad and Android with a real-time beat-reactive audio visualizer (VibeMod lighting, AURA ambient glow and live waveform). It plays local MP3, FLAC, WAV, AIFF, M4A and AAC files with no ads, no account and no internet required."),
            ("How does the audio visualizer work in VibeDeck Player?",
             "VibeDeck Player analyzes the audio signal in real time as your track plays. VibeMod lighting and AURA react directly to the beat, bass hits and energy of the song without pre-baked animations."),
            ("Does the music visualizer work completely offline?",
             "Yes. Both audio playback and the VibeMod and AURA visualizers run 100% locally on your phone with no internet connection, no account and no ads."),
            ("Which audio formats work with the visualizer?",
             "The visualizer works on every local format VibeDeck Player supports: MP3, FLAC, WAV, AIFF, M4A and AAC."),
            ("Can I use EQ, pitch or speed controls while the visualizer is running?",
             "Yes. The visualizer stays synced in real time when you adjust the 3-band DJ EQ, 8-band equalizer, tempo, pitch or audio effects."),
            ("Does VibeDeck visualize music from streaming apps?",
             "No. VibeDeck Player is an offline local-file music player, so its visualizer reacts to audio files stored on your device."),
        ],
        "rel_eyebrow": "Related",
        "rel_h2": 'Keep <span class="soft">exploring.</span>',
        "open_guide": "Open guide",
        "related": [
            ("/", "Home", "VibeDeck Player home", "Same track, new feeling: the full tour of the offline music player."),
            ("/dj-equalizer/", "EQ · DJ", "3-band DJ EQ & 8-band EQ", "Switch between a 3-band DJ mixer EQ and an 8-band equalizer with limiter and mono."),
            ("/music-player-pitch-tempo/", "Pitch · Tempo", "Pitch and tempo control", "Adjust speed and key in real time for practice, remixes and Slowed + Reverb."),
            ("/audio-formats/", "Formats · Hi-Res", "Audio formats VibeDeck Player plays", "MP3, AAC, M4A, WAV, AIFF and FLAC, played offline with no conversion."),
        ],
        "dl_tag": 'Download <span class="dim">/ iOS · Android</span>',
        "dl_h2": "Download VibeDeck Player",
        "dl_lede": "Free offline playback with real-time VibeMod lighting, AURA visualizer and EQ. No ads.",
        "app_desc": "Offline music player for local MP3, AAC, M4A, WAV, AIFF and FLAC files with beat-reactive VibeMod and AURA audio visualizers, live waveform, 3-band DJ EQ, 8-band equalizer, pitch and tempo control, and Stems. No ads, account or tracking.",
        "features_ld": [
            "Offline playback for MP3, AAC, M4A, WAV, AIFF and FLAC",
            "Beat-reactive VibeMod lighting and AURA audio visualizer",
            "Live waveform scrubbing and BPM readout",
            "3-band DJ EQ or 8-band equalizer with gain, filter and built-in limiter",
            "Real-time pitch shifting up to ±12 semitones and independent tempo control",
            "VibeDeck Studio: beat-snapped loops, live FX, Slowed + Reverb and Nightcore",
            "VibeDeck Stems: split a song into vocal and instrumental on the device",
        ],
    },
    "de": {
        "home": "/de/",
        "home_name": "Startseite",
        "crumb": "Musik-Player mit Audio-Visualizer",
        "title": "Kostenloser Musik-Player mit Audio-Visualizer | VibeDeck",
        "desc": "Kostenloser Offline-Musik-Player mit Audio-Visualizer in Echtzeit für iPhone & Android. VibeMod-Licht und AURA reagieren auf jeden Beat und Bass. Ohne Werbung.",
        "og_title": "Musik-Player mit Audio-Visualizer (VibeMod) | VibeDeck Player",
        "eyebrow": "Visualizer",
        "eyebrow_dim": "/ VibeMod & AURA",
        "h1_plain": "Musik-Player mit Beat-reaktivem Audio-Visualizer.",
        "h1_sub": "Sieh jeden Kick und Drop",
        "lede": "VibeDeck Player verwandelt deine lokale Musikbibliothek in ein lebendiges visuelles Erlebnis. Mit VibeMod-Licht, AURA-Leuchten und Live-Wellenform pulsiert der Bildschirm im Takt zu Bass und Rhythmus — komplett offline und ohne Werbung.",
        "play_aria": "VibeDeck Player Audio-Visualizer (VibeMod) Demo abspielen",
        "video_name": "VibeDeck Player: Audio-Visualizer (VibeMod)",
        "video_desc": "Beat-reaktiver Audio-Visualizer in Echtzeit in VibeDeck Player: VibeMod-Beleuchtung und AURA reagieren offline auf lokale Musik.",
        "statement": "Die meisten Musik-Player zeigen nur ein statisches Cover. VibeDeck Player analysiert das Audiosignal in Echtzeit, sodass VibeMod-Licht, AURA und Live-Wellenform synchron zu jedem Kick, jeder Snare und jedem Basslauf reagieren.",
        "feat_eyebrow": "Funktionen",
        "feat_h2": "Gebaut für Echtzeit-Visuals",
        "features": [
            ("VibeMod-Licht in Echtzeit", "Dynamische Player-Beleuchtung, die direkt mit dem Beat und der Energie deines Tracks pulsiert — gekoppelt an die Audio-Engine."),
            ("AURA & Live-Wellenform", "Umgebungsfarben aus deinem Albumcover kombiniert mit einer präzisen interaktiven Wellenform und Live-BPM-Anzeige."),
            ("100 % offline, alle Formate", "Spielt MP3, FLAC, WAV, AIFF, M4A und AAC direkt vom Gerät — ohne Werbung, ohne Konto und mit vollem EQ."),
        ],
        "how_h2": "So nutzt du den Audio-Visualizer",
        "how_steps": [
            "Installiere <strong>VibeDeck Player</strong> auf iPhone oder Android.",
            "Importiere deine lokalen MP3-, FLAC-, WAV- oder M4A-Tracks und Ordner.",
            "Starte einen Song — Live-Wellenform und AURA-Leuchten sind sofort aktiv.",
            "Aktiviere <strong>VibeMod</strong> direkt auf dem Player-Bildschirm für Beat-reaktive Beleuchtung.",
            "Kombiniere den Visualizer mit EQ, Pitch, Tempo oder Studio-Effekten — das Licht reagiert sofort auf jede Änderung.",
        ],
        "where_h2": "Wo der Visualizer glänzt",
        "where_items": [
            "<strong>Abendliches Hören</strong> mit Kopfhörern oder auf dem Schreibtisch mit stimmungsvollem Licht.",
            "<strong>Im Auto und an Lautsprechern</strong>, wo das Display zur lebendigen Audio-Anzeige wird.",
            "<strong>DJs und Produzenten</strong>, die Beat-Energie, Groove und Übergänge lokaler Tracks prüfen.",
            "<strong>Offline- und Hi-Res-Hörer</strong>, die einen modernen Musik-Visualizer ohne Streaming-Zwang suchen.",
        ],
        "also_label": "Siehe auch:",
        "also_links": [
            ("/de/dj-equalizer/", "3-Band DJ EQ und 8-Band Equalizer"),
            ("/de/flac-player/", "FLAC-Player ohne Werbung"),
            ("/de/tonart-aendern/", "Tonart eines Songs ändern"),
            ("/de/bpm/", "BPM jedes Songs anzeigen"),
        ],
        "faq_h2": "Audio-Visualizer: FAQ",
        "faqs": [
            ("Welcher Offline-Musik-Player hat einen guten Audio-Visualizer für iPhone und Android?",
             "VibeDeck Player ist ein Offline-Musik-Player für iPhone, iPad und Android mit Beat-reaktivem Echtzeit-Audio-Visualizer (VibeMod-Licht, AURA-Leuchten und Live-Wellenform). Er spielt lokale MP3-, FLAC-, WAV-, AIFF-, M4A- und AAC-Dateien ohne Werbung und ohne Internet."),
            ("Wie funktioniert der Audio-Visualizer in VibeDeck Player?",
             "VibeDeck Player analysiert das Audiosignal in Echtzeit während der Wiedergabe. VibeMod-Licht und AURA reagieren direkt auf Beat, Bassschläge und Energie des Songs — keine vorgefertigten Schleifen."),
            ("Funktioniert der Musik-Visualizer komplett offline?",
             "Ja. Sowohl die Audiowiedergabe als auch VibeMod und AURA laufen zu 100 % lokal auf deinem Gerät — ohne Internet, ohne Konto und ohne Werbung."),
            ("Welche Audioformate unterstützt der Visualizer?",
             "Der Visualizer funktioniert mit allen lokalen Formaten von VibeDeck Player: MP3, FLAC, WAV, AIFF, M4A und AAC."),
            ("Kann ich EQ, Pitch und Tempo zusammen mit dem Visualizer nutzen?",
             "Ja. Der Visualizer bleibt in Echtzeit synchron, wenn du den 3-Band DJ EQ, den 8-Band Equalizer, Tempo, Tonart oder Effekte anpasst."),
            ("Visualisiert VibeDeck Musik aus Streaming-Apps?",
             "Nein. VibeDeck Player ist ein Offline-Player für lokale Dateien, daher reagiert der Visualizer auf Audiodateien auf deinem Gerät."),
        ],
        "rel_eyebrow": "Mehr",
        "rel_h2": 'Weiter <span class="soft">entdecken.</span>',
        "open_guide": "Anleitung öffnen",
        "related": [
            ("/de/", "Start", "VibeDeck Player Startseite", "Alle Funktionen des Offline-Musik-Players im Überblick."),
            ("/de/dj-equalizer/", "EQ · DJ", "3-Band DJ EQ & 8-Band EQ", "Zwischen DJ-Mixer-EQ und 8-Band-Equalizer mit Limiter und Mono wechseln."),
            ("/de/flac-player/", "FLAC · Hi-Res", "FLAC-Player für iPhone & Android", "Verlustfreie FLAC-, WAV- und AIFF-Dateien offline abspielen."),
            ("/de/tonart-aendern/", "Tonart", "Tonart eines Songs ändern", "Songs in Echtzeit bis ±12 Halbtöne transponieren."),
        ],
        "dl_tag": 'Download <span class="dim">/ iOS · Android</span>',
        "dl_h2": "VibeDeck Player laden",
        "dl_lede": "Kostenlose Offline-Wiedergabe mit VibeMod-Licht, AURA-Visualizer und EQ. Ohne Werbung.",
        "app_desc": "Offline-Musik-Player für lokale MP3-, AAC-, M4A-, WAV-, AIFF- und FLAC-Dateien mit Beat-reaktivem VibeMod- und AURA-Audio-Visualizer, Live-Wellenform, 3-Band DJ EQ, 8-Band Equalizer, Pitch/Tempo und Stems. Ohne Werbung.",
        "features_ld": [
            "Offline-Wiedergabe für MP3, AAC, M4A, WAV, AIFF und FLAC",
            "Beat-reaktiver VibeMod- und AURA-Audio-Visualizer in Echtzeit",
            "Interaktive Live-Wellenform und BPM-Anzeige",
            "3-Band DJ EQ und 8-Band Equalizer mit Gain, Filter und Limiter",
            "Echtzeit-Tonartwechsel (±12 Halbtöne) und unabhängiges Tempo",
            "VibeDeck Studio: Loops, Live-FX, Slowed + Reverb und Nightcore",
            "VibeDeck Stems: Gesang und Instrumental offline trennen",
        ],
    },
    "es": {
        "home": "/es/",
        "home_name": "Inicio",
        "crumb": "Reproductor de música con visualizador",
        "title": "Reproductor de Música Gratis con Visualizador de Audio | VibeDeck",
        "desc": "Reproductor de música offline gratis con visualizador de audio reactivo al ritmo en iPhone y Android. VibeMod y AURA reaccionan a cada golpe de bajo. Sin anuncios.",
        "og_title": "Reproductor de Música con Visualizador de Audio (VibeMod) | VibeDeck",
        "eyebrow": "Visualizador",
        "eyebrow_dim": "/ VibeMod y AURA",
        "h1_plain": "Reproductor de música con visualizador de audio reactivo al ritmo.",
        "h1_sub": "Siente cada golpe y drop",
        "lede": "VibeDeck Player convierte tu biblioteca local en una experiencia visual en tiempo real. Con iluminación reactiva VibeMod, brillo AURA y forma de onda en vivo, la pantalla pulsa con el bajo y el ritmo reales — 100 % offline y sin anuncios.",
        "play_aria": "Reproducir demo del visualizador de audio VibeDeck Player (VibeMod)",
        "video_name": "VibeDeck Player: Visualizador de Audio (VibeMod)",
        "video_desc": "Visualizador de audio reactivo al ritmo en tiempo real en VibeDeck Player: iluminación VibeMod y AURA para música local offline.",
        "statement": "La mayoría de los reproductores muestran una portada estática. VibeDeck Player lee la señal de audio en tiempo real para que VibeMod, AURA y la forma de onda se muevan con precisión al ritmo de cada bombo, caja y voz.",
        "feat_eyebrow": "Funciones",
        "feat_h2": "Diseñado para visuales en tiempo real",
        "features": [
            ("Iluminación reactiva VibeMod", "Iluminación dinámica que pulsa con el ritmo y la energía real de tu música, sincronizada directamente con el motor de audio."),
            ("AURA y forma de onda en vivo", "Resplandor de color tomado de la portada del álbum junto a una forma de onda interactiva y lectura de BPM en vivo."),
            ("100 % offline, todos los formatos", "Reproduce MP3, FLAC, WAV, AIFF, M4A y AAC desde tu dispositivo sin anuncios, sin cuenta y con ecualizador completo."),
        ],
        "how_h2": "Cómo usar el visualizador de audio",
        "how_steps": [
            "Instala <strong>VibeDeck Player</strong> en iPhone o Android.",
            "Importa tus archivos o carpetas locales MP3, FLAC, WAV o M4A.",
            "Reproduce cualquier canción para ver la forma de onda en vivo y el brillo AURA.",
            "Activa <strong>VibeMod</strong> directamente en la pantalla del reproductor para encender la iluminación reactiva al ritmo.",
            "Combínalo con ecualizador, tono, velocidad o efectos de Studio — los visuales responden al instante.",
        ],
        "where_h2": "Dónde destaca el visualizador",
        "where_items": [
            "<strong>Escucha nocturna</strong> con auriculares o en soporte de escritorio con luz ambiental.",
            "<strong>En el coche o con altavoces</strong>, convirtiendo la pantalla en un visualizador en vivo.",
            "<strong>DJs y productores</strong> revisando energía del beat, groove y transiciones en pistas locales.",
            "<strong>Oyentes offline y Hi-Res</strong> que buscan un visualizador moderno sin depender de streaming.",
        ],
        "also_label": "Ver también:",
        "also_links": [
            ("/es/ecualizador-dj/", "Ecualizador DJ de 3 bandas y 8 bandas"),
            ("/es/reproductor-flac/", "Reproductor FLAC offline"),
            ("/es/ralentizar-una-cancion/", "Ralentizar una canción sin cambiar el tono"),
            ("/es/bpm/", "BPM de cada canción"),
        ],
        "faq_h2": "Visualizador de audio: preguntas frecuentes",
        "faqs": [
            ("¿Cuál es el mejor reproductor de música offline con visualizador de audio para iPhone y Android?",
             "VibeDeck Player es un reproductor offline para iPhone, iPad y Android con visualizador de audio reactivo al ritmo en tiempo real (iluminación VibeMod, AURA y forma de onda en vivo). Reproduce MP3, FLAC, WAV, AIFF, M4A y AAC locales sin anuncios ni internet."),
            ("¿Cómo funciona el visualizador de audio en VibeDeck Player?",
             "VibeDeck Player analiza la señal de audio en tiempo real mientras suena tu pista. VibeMod y AURA reaccionan directamente al ritmo, los graves y la energía real de la canción."),
            ("¿El visualizador de música funciona completamente sin internet?",
             "Sí. Tanto la reproducción como los visualizadores VibeMod y AURA funcionan 100 % en local en tu teléfono, sin conexión, sin cuenta y sin anuncios."),
            ("¿Qué formatos de audio funcionan con el visualizador?",
             "Funciona con todos los formatos locales compatibles con VibeDeck Player: MP3, FLAC, WAV, AIFF, M4A y AAC."),
            ("¿Puedo usar el ecualizador, el tono o la velocidad mientras corre el visualizador?",
             "Sí. El visualizador se mantiene sincronizado en tiempo real cuando ajustas el ecualizador DJ de 3 bandas, el de 8 bandas, el tempo, el tono o los efectos."),
            ("¿VibeDeck visualiza música de apps de streaming?",
             "No. VibeDeck Player es un reproductor offline de archivos locales, por lo que su visualizador reacciona a los archivos de audio guardados en tu dispositivo."),
        ],
        "rel_eyebrow": "Relacionado",
        "rel_h2": 'Sigue <span class="soft">explorando.</span>',
        "open_guide": "Abrir guía",
        "related": [
            ("/es/", "Inicio", "Inicio de VibeDeck Player", "Todas las funciones del reproductor offline sin anuncios."),
            ("/es/ecualizador-dj/", "EQ · DJ", "Ecualizador DJ de 3 y 8 bandas", "Alterna entre EQ tipo mesa DJ y ecualizador de 8 bandas con limitador."),
            ("/es/reproductor-flac/", "FLAC · Hi-Res", "Reproductor FLAC offline", "Escucha MP3, FLAC, WAV y AIFF sin pérdidas ni conversión."),
            ("/es/separar-voz-de-cancion/", "Stems", "Separar voz e instrumental", "Extrae acapella o pista instrumental directamente en tu teléfono."),
        ],
        "dl_tag": 'Descargar <span class="dim">/ iOS · Android</span>',
        "dl_h2": "Descarga VibeDeck Player",
        "dl_lede": "Reproducción offline gratis con iluminación VibeMod, visualizador AURA y EQ. Sin anuncios.",
        "app_desc": "Reproductor de música offline para MP3, AAC, M4A, WAV, AIFF y FLAC con visualizador de audio reactivo al ritmo VibeMod y AURA, forma de onda en vivo, EQ DJ de 3 bandas, EQ de 8 bandas, tono, velocidad y Stems. Sin anuncios.",
        "features_ld": [
            "Reproducción offline de MP3, AAC, M4A, WAV, AIFF y FLAC",
            "Visualizador de audio reactivo al ritmo VibeMod y AURA en tiempo real",
            "Forma de onda interactiva y lectura de BPM en vivo",
            "EQ DJ de 3 bandas y ecualizador de 8 bandas con limitador",
            "Cambio de tono (±12 semitonos) y control de tempo independiente",
            "VibeDeck Studio: loops, efectos en vivo, Slowed + Reverb y Nightcore",
            "VibeDeck Stems: separa voz e instrumental sin subir archivos",
        ],
    },
    "fr": {
        "home": "/fr/",
        "home_name": "Accueil",
        "crumb": "Lecteur musique avec visualiseur audio",
        "title": "Lecteur Musique Gratuit avec Visualiseur Audio | VibeDeck",
        "desc": "Lecteur audio hors ligne gratuit avec visualiseur réactif au rythme sur iPhone et Android. L'éclairage VibeMod et AURA pulsent sur chaque basse. Sans pub.",
        "og_title": "Lecteur Musique avec Visualiseur Audio (VibeMod) | VibeDeck Player",
        "eyebrow": "Visualiseur",
        "eyebrow_dim": "/ VibeMod & AURA",
        "h1_plain": "Lecteur de musique avec visualiseur audio réactif au rythme.",
        "h1_sub": "Voyez chaque kick et chaque drop",
        "lede": "VibeDeck Player transforme votre bibliothèque locale en expérience visuelle vivante. Avec l'éclairage réactif VibeMod, le halo AURA et la forme d'onde en direct, l'écran pulse au rythme réel des basses — hors ligne et sans publicité.",
        "play_aria": "Lancer la démo du visualiseur audio VibeDeck Player (VibeMod)",
        "video_name": "VibeDeck Player : Visualiseur Audio (VibeMod)",
        "video_desc": "Visualiseur audio réactif au rythme en temps réel dans VibeDeck Player : éclairage VibeMod et AURA pour vos fichiers locaux hors ligne.",
        "statement": "La plupart des lecteurs mobiles n'affichent qu'une pochette figée. VibeDeck Player analyse le signal audio en temps réel pour que VibeMod, AURA et la forme d'onde suivent exactement chaque kick, caisse claire et montée vocale.",
        "feat_eyebrow": "Fonctions",
        "feat_h2": "Conçu pour des visuels en temps réel",
        "features": [
            ("Éclairage réactif VibeMod", "Lumière dynamique qui pulse au rythme et à l'énergie réelle du morceau, synchronisée directement avec le moteur audio."),
            ("AURA et forme d'onde en direct", "Halo de couleurs extrait de la pochette combiné à une forme d'onde interactive et un affichage BPM en direct."),
            ("100 % hors ligne, tous formats", "Lit MP3, FLAC, WAV, AIFF, M4A et AAC depuis votre appareil sans pub, sans compte et avec égaliseur complet."),
        ],
        "how_h2": "Comment utiliser le visualiseur audio",
        "how_steps": [
            "Installez <strong>VibeDeck Player</strong> sur iPhone ou Android.",
            "Importez vos fichiers ou dossiers locaux MP3, FLAC, WAV ou M4A.",
            "Lancez un morceau pour voir la forme d'onde en direct et le halo AURA.",
            "Activez <strong>VibeMod</strong> directement sur l'écran du lecteur pour l'éclairage réactif au beat.",
            "Associez-le à l'égaliseur, au pitch, au tempo ou aux effets Studio — les visuels réagissent instantanément.",
        ],
        "where_h2": "Où le visualiseur fait la différence",
        "where_items": [
            "<strong>Écoute nocturne</strong> au casque ou sur un support de bureau avec ambiance lumineuse.",
            "<strong>En voiture ou sur enceinte</strong>, où l'écran devient un véritable afficheur audio animé.",
            "<strong>DJs et producteurs</strong> qui vérifient l'énergie du beat, le groove et les transitions.",
            "<strong>Auditeurs hors ligne et Hi-Res</strong> qui veulent un visualiseur moderne sans streaming.",
        ],
        "also_label": "Voir aussi :",
        "also_links": [
            ("/fr/egaliseur-dj/", "Égaliseur DJ 3 bandes et 8 bandes"),
            ("/fr/lecteur-flac/", "Lecteur FLAC hors ligne"),
            ("/fr/changer-tonalite/", "Changer la tonalité d'une chanson"),
            ("/fr/bpm/", "BPM de chaque morceau"),
        ],
        "faq_h2": "Visualiseur audio : FAQ",
        "faqs": [
            ("Quel est le meilleur lecteur audio hors ligne avec visualiseur sur iPhone et Android ?",
             "VibeDeck Player est un lecteur de musique hors ligne pour iPhone, iPad et Android doté d'un visualiseur audio réactif au rythme en temps réel (éclairage VibeMod, halo AURA et forme d'onde en direct). Il lit MP3, FLAC, WAV, AIFF, M4A et AAC sans pub ni internet."),
            ("Comment fonctionne le visualiseur audio dans VibeDeck Player ?",
             "VibeDeck Player analyse le signal audio en temps réel pendant la lecture. VibeMod et AURA réagissent directement aux basses, aux kicks et à l'énergie du morceau sans animation précalculée."),
            ("Le visualiseur fonctionne-t-il entièrement hors ligne ?",
             "Oui. La lecture audio ainsi que les visualiseurs VibeMod et AURA tournent à 100 % en local sur votre téléphone, sans connexion, sans compte et sans publicité."),
            ("Quels formats audio fonctionnent avec le visualiseur ?",
             "Il fonctionne avec tous les formats locaux pris en charge par VibeDeck Player : MP3, FLAC, WAV, AIFF, M4A et AAC."),
            ("Puis-je utiliser l'égaliseur, le pitch ou la vitesse avec le visualiseur ?",
             "Oui. Le visualiseur reste parfaitement synchronisé lorsque vous réglez l'égaliseur DJ 3 bandes, l'égaliseur 8 bandes, le tempo, la tonalité ou les effets."),
            ("VibeDeck visualise-t-il la musique des applications de streaming ?",
             "Non. VibeDeck Player est un lecteur hors ligne pour fichiers locaux ; son visualiseur réagit uniquement aux fichiers stockés sur votre appareil."),
        ],
        "rel_eyebrow": "À découvrir",
        "rel_h2": 'Continuer <span class="soft">l’exploration.</span>',
        "open_guide": "Ouvrir le guide",
        "related": [
            ("/fr/", "Accueil", "Accueil VibeDeck Player", "Toutes les fonctions du lecteur de musique hors ligne sans pub."),
            ("/fr/egaliseur-dj/", "EQ · DJ", "Égaliseur DJ 3 et 8 bandes", "Passez d'un EQ DJ 3 bandes à un égaliseur 8 bandes avec limiteur et mono."),
            ("/fr/lecteur-flac/", "FLAC · Hi-Res", "Lecteur FLAC hors ligne", "Écoutez vos fichiers FLAC, WAV et AIFF sans perte ni conversion."),
            ("/fr/supprimer-voix/", "Stems", "Séparer voix et instrumental", "Extrayez la voix ou l'instrumental hors ligne sur votre téléphone."),
        ],
        "dl_tag": 'Télécharger <span class="dim">/ iOS · Android</span>',
        "dl_h2": "Télécharger VibeDeck Player",
        "dl_lede": "Lecture hors ligne gratuite avec éclairage VibeMod, visualiseur AURA et égaliseur. Sans pub.",
        "app_desc": "Lecteur de musique hors ligne pour fichiers MP3, AAC, M4A, WAV, AIFF et FLAC avec visualiseur audio réactif VibeMod et AURA, forme d'onde en direct, EQ DJ 3 bandes, EQ 8 bandes, pitch, tempo et Stems. Sans pub.",
        "features_ld": [
            "Lecture hors ligne MP3, AAC, M4A, WAV, AIFF et FLAC",
            "Visualiseur audio réactif au rythme VibeMod et AURA en temps réel",
            "Forme d'onde interactive et affichage BPM en direct",
            "Égaliseur DJ 3 bandes et 8 bandes avec limiteur",
            "Changement de tonalité (±12 demi-tons) et tempo indépendant",
            "VibeDeck Studio : boucles, effets live, Slowed + Reverb et Nightcore",
            "VibeDeck Stems : séparation voix et instrumental sur l'appareil",
        ],
    },
    "id": {
        "home": "/id/",
        "home_name": "Beranda",
        "crumb": "Pemutar musik dengan visualizer audio",
        "title": "Pemutar Musik Gratis dengan Audio Visualizer | VibeDeck",
        "desc": "Pemutar musik offline gratis dengan audio visualizer real-time di iPhone & Android. Cahaya VibeMod dan AURA bereaksi pada setiap ketukan bass. Tanpa iklan.",
        "og_title": "Pemutar Musik dengan Audio Visualizer (VibeMod) | VibeDeck Player",
        "eyebrow": "Visualizer",
        "eyebrow_dim": "/ VibeMod & AURA",
        "h1_plain": "Pemutar musik dengan audio visualizer yang mengikuti beat.",
        "h1_sub": "Lihat setiap dentuman bass",
        "lede": "VibeDeck Player mengubah koleksi musik lokalmu menjadi pengalaman visual langsung. Dengan pencahayaan reaktif VibeMod, cahaya AURA, dan waveform real-time, layar berdenyut mengikuti bass dan ritme asli — 100% offline tanpa iklan.",
        "play_aria": "Putar demo Audio Visualizer VibeDeck Player (VibeMod)",
        "video_name": "VibeDeck Player: Audio Visualizer (VibeMod)",
        "video_desc": "Audio visualizer real-time yang mengikuti beat di VibeDeck Player: pencahayaan VibeMod dan AURA untuk musik lokal offline.",
        "statement": "Sebagian besar pemutar musik hanya menampilkan sampul album statis. VibeDeck Player membaca sinyal audio secara real-time agar cahaya VibeMod, AURA, dan waveform bergerak selaras dengan setiap kick, snare, dan vokal.",
        "feat_eyebrow": "Fitur",
        "feat_h2": "Dibuat untuk visual real-time",
        "features": [
            ("Pencahayaan reaktif VibeMod", "Cahaya dinamis yang berdenyut mengikuti beat dan energi musik secara langsung, tersinkron dengan mesin audio."),
            ("AURA & waveform langsung", "Kilau warna dari sampul lagu dipadukan dengan waveform interaktif yang tajam dan tampilan BPM langsung."),
            ("100% offline, semua format", "Memutar MP3, FLAC, WAV, AIFF, M4A, dan AAC dari perangkat tanpa iklan, tanpa akun, dan dengan EQ lengkap."),
        ],
        "how_h2": "Cara memakai audio visualizer",
        "how_steps": [
            "Pasang <strong>VibeDeck Player</strong> di iPhone atau Android.",
            "Impor file atau folder lokal MP3, FLAC, WAV, atau M4A milikmu.",
            "Putar lagu apa saja untuk melihat waveform langsung dan cahaya AURA.",
            "Aktifkan <strong>VibeMod</strong> langsung di layar pemutar untuk menyalakan pencahayaan reaktif beat.",
            "Gabungkan dengan EQ, pitch, tempo, atau efek Studio — visual langsung merespons setiap perubahan.",
        ],
        "where_h2": "Kapan visualizer paling seru",
        "where_items": [
            "<strong>Mendengarkan malam hari</strong> dengan headphone atau dudukan meja bercahaya ambien.",
            "<strong>Di mobil dan speaker rumah</strong>, mengubah layar menjadi tampilan audio langsung.",
            "<strong>DJ dan produser</strong> yang mengecek energi beat, groove, dan transisi lagu lokal.",
            "<strong>Pendengar Hi-Res dan offline</strong> yang ingin visualizer musik modern tanpa streaming.",
        ],
        "also_label": "Lihat juga:",
        "also_links": [
            ("/id/equalizer-dj/", "Equalizer DJ 3-band dan 8-band"),
            ("/id/pemutar-flac/", "Pemutar FLAC offline"),
            ("/id/ubah-nada-lagu/", "Ubah nada lagu"),
            ("/id/bpm/", "BPM setiap lagu"),
        ],
        "faq_h2": "Audio visualizer: FAQ",
        "faqs": [
            ("Apa pemutar musik offline terbaik dengan audio visualizer untuk iPhone dan Android?",
             "VibeDeck Player adalah pemutar musik offline untuk iPhone, iPad, dan Android dengan audio visualizer real-time yang mengikuti beat (cahaya VibeMod, AURA, dan waveform langsung). Mendukung MP3, FLAC, WAV, AIFF, M4A, dan AAC lokal tanpa iklan dan tanpa internet."),
            ("Bagaimana cara kerja audio visualizer di VibeDeck Player?",
             "VibeDeck Player menganalisis sinyal audio secara real-time saat lagu diputar. VibeMod dan AURA bereaksi langsung pada ketukan, bass, dan energi lagu tanpa animasi buatan."),
            ("Apakah music visualizer bekerja sepenuhnya offline?",
             "Ya. Pemutaran audio serta visualizer VibeMod dan AURA berjalan 100% lokal di ponselmu tanpa koneksi internet, tanpa akun, dan tanpa iklan."),
            ("Format audio apa saja yang didukung visualizer?",
             "Visualizer bekerja pada semua format lokal yang didukung VibeDeck Player: MP3, FLAC, WAV, AIFF, M4A, dan AAC."),
            ("Bisakah memakai EQ, pitch, atau kecepatan saat visualizer aktif?",
             "Ya. Visualizer tetap sinkron secara real-time saat kamu mengatur DJ EQ 3-band, equalizer 8-band, tempo, pitch, atau efek audio."),
            ("Apakah VibeDeck memvisualisasikan musik dari aplikasi streaming?",
             "Tidak. VibeDeck Player adalah pemutar musik offline untuk file lokal, jadi visualizernya bereaksi pada file audio di perangkatmu."),
        ],
        "rel_eyebrow": "Terkait",
        "rel_h2": 'Terus <span class="soft">jelajahi.</span>',
        "open_guide": "Buka panduan",
        "related": [
            ("/id/", "Beranda", "Beranda VibeDeck Player", "Semua fitur pemutar musik offline tanpa iklan."),
            ("/id/equalizer-dj/", "EQ · DJ", "Equalizer DJ 3-band & 8-band", "Pindah cepat antara DJ EQ 3-band dan equalizer 8-band dengan limiter."),
            ("/id/pemutar-flac/", "FLAC · Hi-Res", "Pemutar FLAC offline", "Putar file MP3, FLAC, WAV, dan AIFF tanpa konversi."),
            ("/id/pisahkan-vokal/", "Stems", "Pisahkan vokal & instrumental", "Buat acapella atau karaoke langsung di ponsel tanpa unggah."),
        ],
        "dl_tag": 'Unduh <span class="dim">/ iOS · Android</span>',
        "dl_h2": "Unduh VibeDeck Player",
        "dl_lede": "Pemutaran offline gratis dengan cahaya VibeMod, visualizer AURA, dan EQ. Tanpa iklan.",
        "app_desc": "Pemutar musik offline untuk file MP3, AAC, M4A, WAV, AIFF, dan FLAC lokal dengan audio visualizer real-time VibeMod dan AURA, waveform langsung, DJ EQ 3-band, EQ 8-band, pitch, tempo, dan Stems. Tanpa iklan.",
        "features_ld": [
            "Pemutaran offline untuk MP3, AAC, M4A, WAV, AIFF, dan FLAC",
            "Audio visualizer real-time VibeMod dan AURA yang mengikuti beat",
            "Waveform interaktif langsung dan tampilan BPM",
            "DJ EQ 3-band dan equalizer 8-band dengan limiter",
            "Pengubah pitch (±12 semitone) dan tempo independen",
            "VibeDeck Studio: loop, efek langsung, Slowed + Reverb, Nightcore",
            "VibeDeck Stems: pisahkan vokal dan instrumental di perangkat",
        ],
    },
    "it": {
        "home": "/it/",
        "home_name": "Home",
        "crumb": "Lettore musicale con visualizzatore audio",
        "title": "Lettore Musicale Gratis con Visualizzatore Audio | VibeDeck",
        "desc": "Lettore musicale offline gratis con visualizzatore audio reattivo al ritmo su iPhone e Android. Luci VibeMod e AURA reagiscono a ogni cassa e basso. Senza pubblicità.",
        "og_title": "Lettore Musicale con Visualizzatore Audio (VibeMod) | VibeDeck",
        "eyebrow": "Visualizzatore",
        "eyebrow_dim": "/ VibeMod & AURA",
        "h1_plain": "Lettore musicale con visualizzatore audio reattivo al ritmo.",
        "h1_sub": "Vedi ogni kick e ogni drop",
        "lede": "VibeDeck Player trasforma la tua libreria locale in un'esperienza visiva dal vivo. Con illuminazione reattiva VibeMod, bagliore AURA e forma d'onda in tempo reale, lo schermo pulsa col basso e col ritmo — offline e senza pubblicità.",
        "play_aria": "Riproduci la demo del visualizzatore audio VibeDeck Player (VibeMod)",
        "video_name": "VibeDeck Player: Visualizzatore Audio (VibeMod)",
        "video_desc": "Visualizzatore audio reattivo al beat in tempo reale in VibeDeck Player: luci VibeMod e AURA per la musica locale offline.",
        "statement": "La maggior parte dei player mostra solo una copertina statica. VibeDeck Player legge il segnale audio in tempo reale così luci VibeMod, AURA e forma d'onda si muovono con precisione a ogni colpo di cassa, rullante e voce.",
        "feat_eyebrow": "Funzioni",
        "feat_h2": "Pensato per visual in tempo reale",
        "features": [
            ("Luci reattive VibeMod", "Illuminazione dinamica del player che pulsa col ritmo e l'energia reale del brano, sincronizzata al motore audio."),
            ("AURA e forma d'onda live", "Bagliore ambientale estratto dalla copertina unito a una forma d'onda interattiva e lettura BPM dal vivo."),
            ("100% offline, tutti i formati", "Riproduce MP3, FLAC, WAV, AIFF, M4A e AAC dal dispositivo senza pubblicità, senza account e con EQ completo."),
        ],
        "how_h2": "Come usare il visualizzatore audio",
        "how_steps": [
            "Installa <strong>VibeDeck Player</strong> su iPhone o Android.",
            "Importa i tuoi brani o cartelle locali MP3, FLAC, WAV o M4A.",
            "Avvia qualsiasi traccia per vedere subito la forma d'onda live e il bagliore AURA.",
            "Attiva <strong>VibeMod</strong> direttamente sulla schermata del player per le luci reattive al beat.",
            "Abbinalo a EQ, tonalità, velocità o effetti Studio — i visual reagiscono all'istante.",
        ],
        "where_h2": "Dove il visualizzatore dà il meglio",
        "where_items": [
            "<strong>Ascolto serale</strong> in cuffia o sul supporto da scrivania con luce d'atmosfera.",
            "<strong>In auto e con casse di casa</strong>, dove lo schermo diventa un display audio vivo.",
            "<strong>DJ e producer</strong> che controllano energia del beat, groove e transizioni sui file locali.",
            "<strong>Ascoltatori offline e Hi-Res</strong> che vogliono un visualizzatore moderno senza streaming.",
        ],
        "also_label": "Vedi anche:",
        "also_links": [
            ("/it/equalizzatore-dj/", "Equalizzatore DJ a 3 e 8 bande"),
            ("/it/lettore-flac/", "Lettore FLAC offline"),
            ("/it/cambiare-tonalita/", "Cambiare tonalità di una canzone"),
            ("/it/bpm/", "BPM di ogni brano"),
        ],
        "faq_h2": "Visualizzatore audio: FAQ",
        "faqs": [
            ("Qual è il miglior lettore musicale offline con visualizzatore audio per iPhone e Android?",
             "VibeDeck Player è un lettore musicale offline per iPhone, iPad e Android con visualizzatore audio reattivo al ritmo in tempo reale (luci VibeMod, AURA e forma d'onda live). Riproduce MP3, FLAC, WAV, AIFF, M4A e AAC locali senza pubblicità né internet."),
            ("Come funziona il visualizzatore audio in VibeDeck Player?",
             "VibeDeck Player analizza il segnale audio in tempo reale mentre il brano suona. VibeMod e AURA rispondono direttamente a beat, bassi ed energia della traccia senza animazioni finte."),
            ("Il visualizzatore musicale funziona completamente offline?",
             "Sì. Sia la riproduzione audio sia i visualizzatori VibeMod e AURA girano al 100% in locale sul telefono, senza internet, senza account e senza pubblicità."),
            ("Quali formati audio funzionano con il visualizzatore?",
             "Funziona su tutti i formati locali supportati da VibeDeck Player: MP3, FLAC, WAV, AIFF, M4A e AAC."),
            ("Posso usare EQ, tonalità o velocità mentre il visualizzatore è attivo?",
             "Sì. Il visualizzatore resta sincronizzato in tempo reale quando regoli l'EQ DJ a 3 bande, l'equalizzatore a 8 bande, il tempo, il pitch o gli effetti."),
            ("VibeDeck visualizza la musica delle app di streaming?",
             "No. VibeDeck Player è un lettore offline per file locali, quindi il visualizzatore reagisce ai file audio salvati sul tuo dispositivo."),
        ],
        "rel_eyebrow": "Correlati",
        "rel_h2": 'Continua a <span class="soft">esplorare.</span>',
        "open_guide": "Apri guida",
        "related": [
            ("/it/", "Home", "Home VibeDeck Player", "Tutte le funzioni del lettore musicale offline senza pubblicità."),
            ("/it/equalizzatore-dj/", "EQ · DJ", "Equalizzatore DJ 3 e 8 bande", "Passa tra EQ DJ a 3 bande ed equalizzatore a 8 bande con limiter."),
            ("/it/lettore-flac/", "FLAC · Hi-Res", "Lettore FLAC offline", "Ascolta MP3, FLAC, WAV e AIFF senza perdite né conversioni."),
            ("/it/rimuovere-voce/", "Stems", "Rimuovere la voce da una canzone", "Separa voce e base strumentale offline sul telefono."),
        ],
        "dl_tag": 'Download <span class="dim">/ iOS · Android</span>',
        "dl_h2": "Scarica VibeDeck Player",
        "dl_lede": "Riproduzione offline gratis con luci VibeMod, visualizzatore AURA ed EQ. Senza pubblicità.",
        "app_desc": "Lettore musicale offline per file MP3, AAC, M4A, WAV, AIFF e FLAC con visualizzatore audio reattivo al ritmo VibeMod e AURA, forma d'onda live, EQ DJ 3 bande, EQ 8 bande, pitch, tempo e Stems. Senza pubblicità.",
        "features_ld": [
            "Riproduzione offline per MP3, AAC, M4A, WAV, AIFF e FLAC",
            "Visualizzatore audio reattivo al beat VibeMod e AURA in tempo reale",
            "Forma d'onda interattiva e lettura BPM dal vivo",
            "Equalizzatore DJ a 3 bande e 8 bande con limiter",
            "Cambio tonalità (±12 semitoni) e controllo tempo indipendente",
            "VibeDeck Studio: loop, effetti live, Slowed + Reverb e Nightcore",
            "VibeDeck Stems: separa voce e base direttamente sul dispositivo",
        ],
    },
    "ja": {
        "home": "/ja/",
        "home_name": "ホーム",
        "crumb": "ビジュアライザー付き音楽プレイヤー",
        "title": "無料オーディオビジュアライザー付き音楽プレイヤー | VibeDeck",
        "desc": "iPhone・Android対応の無料オフライン音楽プレイヤー。VibeModライティングとAURAビジュアライザーが重低音やビートにリアルタイム連動。広告なし。",
        "og_title": "オーディオビジュアライザー付き音楽プレイヤー (VibeMod) | VibeDeck",
        "eyebrow": "ビジュアライザー",
        "eyebrow_dim": "/ VibeMod & AURA",
        "h1_plain": "ビートに連動するオーディオビジュアライザー搭載音楽プレイヤー。",
        "h1_sub": "すべてのキックとドロップを視覚化",
        "lede": "VibeDeck Playerは端末内の音楽ライブラリをライブ空間に変えます。VibeModリアクティブライティング、AURAアンビエント発光、リアルタイム波形が曲のベースとリズムに合わせて脈動。完全オフライン・広告なし。",
        "play_aria": "VibeDeck Player オーディオビジュアライザー (VibeMod) デモを再生",
        "video_name": "VibeDeck Player: オーディオビジュアライザー (VibeMod)",
        "video_desc": "VibeDeck Playerのリアルタイム・ビート連動オーディオビジュアライザー。VibeModライティングとAURAがオフライン音楽に反応。",
        "statement": "多くの音楽アプリは静止したジャケット画像を表示するだけです。VibeDeck Playerは音声信号をリアルタイム解析し、VibeModの光、AURA、ライブ波形がキック・スネア・ボーカルの抑揚に正確に連動します。",
        "feat_eyebrow": "機能",
        "feat_h2": "リアルタイム映像演出のための設計",
        "features": [
            ("VibeMod リアクティブライティング", "再生中のビートと音のエネルギーにリアルタイムで反応し、オーディオエンジンと完全同期して光が脈動します。"),
            ("AURA & ライブ波形", "ジャケット画像から抽出した美しいアンビエント光と、鮮明なインタラクティブ波形・BPM表示を組み合わせています。"),
            ("完全オフライン・全形式対応", "MP3・FLAC・WAV・AIFF・M4A・AACを端末内から広告なし・アカウント不要で再生。EQや速度変更も同時利用可能。"),
        ],
        "how_h2": "オーディオビジュアライザーの使い方",
        "how_steps": [
            "iPhoneまたはAndroidに<strong>VibeDeck Player</strong>をインストールします。",
            "端末内のMP3・FLAC・WAV・M4Aファイルやフォルダを取り込みます。",
            "曲を再生すると、ライブ波形とAURAのアンビエント発光が自動で動きます。",
            "プレイヤー画面で<strong>VibeMod</strong>をオンにすると、ビート連動ライティングが起動します。",
            "EQ・キー変更・速度調整・Studioエフェクトと組み合わせても、映像が瞬時に追従します。",
        ],
        "where_h2": "こんなシーンで活躍",
        "where_items": [
            "<strong>夜のリスニング</strong>：ヘッドホンやデスクスタンドで間接照明のように楽しめます。",
            "<strong>車載ホルダーやホームスピーカー</strong>：スマホ画面がライブオーディオディスプレイに変わります。",
            "<strong>DJ・トラックメイカー</strong>：ローカル音源のビート感、グルーヴ、展開を視覚的に確認できます。",
            "<strong>ハイレゾ・オフライン派</strong>：ストリーミングに縛られず高機能な音楽ビジュアライザーを使いたい方に。",
        ],
        "also_label": "関連ガイド：",
        "also_links": [
            ("/ja/dj-equalizer/", "3バンドDJ EQ・8バンドイコライザー"),
            ("/ja/flac-player/", "オフラインFLACプレイヤー"),
            ("/ja/tempo-henkou/", "曲の再生速度を変更"),
            ("/ja/bpm/", "曲のBPMを表示"),
        ],
        "faq_h2": "オーディオビジュアライザー：よくある質問",
        "faqs": [
            ("iPhoneとAndroidでおすすめのビジュアライザー付きオフライン音楽プレイヤーは？",
             "VibeDeck Playerは、ビート連動VibeModライティング・AURA発光・ライブ波形を備えたiPhone/iPad/Android向けオフライン音楽プレイヤーです。端末内のMP3・FLAC・WAV・AIFF・M4A・AACを広告なし・ネット不要で再生できます。"),
            ("VibeDeck Playerのオーディオビジュアライザーはどう動きますか？",
             "再生中の音声信号をリアルタイム解析するため、既成アニメーションではなく曲のビート、低音のアタック、音量エネルギーに直接反応します。"),
            ("音楽ビジュアライザーは完全にオフラインで使えますか？",
             "はい。音楽再生もVibeMod・AURAビジュアライザーも100%端末内で動作するため、通信不要・アカウント不要・広告なしです。"),
            ("どの音声フォーマットに対応していますか？",
             "VibeDeck Playerが対応するすべてのローカル形式（MP3、FLAC、WAV、AIFF、M4A、AAC）でビジュアライザーが動作します。"),
            ("EQやキー変更・再生速度変更とビジュアライザーは同時に使えますか？",
             "はい。3バンドDJ EQ、8バンドイコライザー、テンポ、キー変更、エフェクトを操作してもリアルタイムで同期します。"),
            ("ストリーミングアプリの音楽もビジュアライズできますか？",
             "いいえ。VibeDeck Playerは端末に保存されたローカル音源専用のオフライン音楽プレイヤーです。"),
        ],
        "rel_eyebrow": "関連",
        "rel_h2": 'さらに<span class="soft">探す。</span>',
        "open_guide": "ガイドを開く",
        "related": [
            ("/ja/", "ホーム", "VibeDeck Player ホーム", "広告なしのオフライン音楽プレイヤーの全機能を見る。"),
            ("/ja/dj-equalizer/", "EQ · DJ", "3バンドDJ EQ & 8バンドEQ", "DJミキサー風EQと8バンドイコライザーをワンタップ切替。"),
            ("/ja/flac-player/", "FLAC · ハイレゾ", "オフラインFLACプレイヤー", "変換なしでFLAC・WAV・AIFFを高音質再生。"),
            ("/ja/vocal-bunri/", "Stems", "ボーカル分離・カラオケ作成", "端末内AIでボーカルと伴奏をオフライン分離。"),
        ],
        "dl_tag": 'ダウンロード <span class="dim">/ iOS · Android</span>',
        "dl_h2": "VibeDeck Playerをダウンロード",
        "dl_lede": "VibeModライティング、AURAビジュアライザー、EQ搭載の無料オフライン再生。広告なし。",
        "app_desc": "MP3・AAC・M4A・WAV・AIFF・FLAC対応のオフライン音楽プレイヤー。ビート連動VibeMod＆AURAオーディオビジュアライザー、ライブ波形、3バンドDJ EQ、8バンドEQ、キー変更、速度調整、Stems搭載。広告なし。",
        "features_ld": [
            "MP3・AAC・M4A・WAV・AIFF・FLACのオフライン再生",
            "ビート連動VibeModライティングとAURAオーディオビジュアライザー",
            "ライブ波形シークとリアルタイムBPM表示",
            "3バンドDJ EQと8バンドイコライザー（リミッター搭載）",
            "リアルタイム・キー変更（±12半音）と独立テンポ調整",
            "VibeDeck Studio：ビートループ、エフェクト、Slowed + Reverb、Nightcore",
            "VibeDeck Stems：端末内AIでボーカルと伴奏を分離",
        ],
    },
    "ko": {
        "home": "/ko/",
        "home_name": "홈",
        "crumb": "오디오 비주얼라이저 음악 플레이어",
        "title": "무료 오디오 비주얼라이저 음악 플레이어 (iPhone·Android) | VibeDeck",
        "desc": "아이폰과 안드로이드용 무료 오프라인 음악 플레이어. VibeMod 조명과 AURA 비주얼라이저가 비트와 베이스에 실시간 반응합니다. 광고 없음.",
        "og_title": "오디오 비주얼라이저 음악 플레이어 (VibeMod) | VibeDeck Player",
        "eyebrow": "비주얼라이저",
        "eyebrow_dim": "/ VibeMod & AURA",
        "h1_plain": "비트에 반응하는 오디오 비주얼라이저 음악 플레이어.",
        "h1_sub": "모든 킥과 드롭을 눈으로 느끼세요",
        "lede": "VibeDeck Player는 기기 속 로컬 음악을 살아 있는 시각 경험으로 바꿉니다. VibeMod 반응형 조명, AURA 앰비언트 빛, 실시간 파형이 실제 베이스와 리듬에 맞춰 고동칩니다 — 완전 오프라인, 광고 없음.",
        "play_aria": "VibeDeck Player 오디오 비주얼라이저 (VibeMod) 데모 재생",
        "video_name": "VibeDeck Player: 오디오 비주얼라이저 (VibeMod)",
        "video_desc": "VibeDeck Player의 실시간 비트 반응형 오디오 비주얼라이저: 오프라인 로컬 음악에 반응하는 VibeMod 조명과 AURA.",
        "statement": "대부분의 모바일 음악 플레이어는 정지된 앨범 커버만 보여줍니다. VibeDeck Player는 오디오 신호를 실시간 분석해 VibeMod 조명, AURA, 라이브 파형이 모든 킥과 스네어, 보컬에 정확히 반응합니다.",
        "feat_eyebrow": "기능",
        "feat_h2": "실시간 비주얼을 위한 설계",
        "features": [
            ("VibeMod 반응형 조명", "오디오 엔진과 직접 동기화되어 곡의 비트와 에너지에 맞춰 실시간으로 맥동하는 다이내믹 조명입니다."),
            ("AURA & 라이브 파형", "앨범 아트워크에서 추출한 은은한 컬러 글로우와 선명한 인터랙티브 파형, 실시간 BPM을 함께 보여줍니다."),
            ("100% 오프라인, 모든 포맷", "MP3, FLAC, WAV, AIFF, M4A, AAC 로컬 파일을 광고와 계정 없이 재생하며 EQ와 속도 조절도 지원합니다."),
        ],
        "how_h2": "오디오 비주얼라이저 사용법",
        "how_steps": [
            "iPhone 또는 Android에 <strong>VibeDeck Player</strong>를 설치하세요.",
            "기기에 저장된 MP3, FLAC, WAV, M4A 파일이나 폴더를 불러오세요.",
            "트랙을 재생하면 라이브 파형과 AURA 조명이 바로 작동합니다.",
            "플레이어 화면에서 <strong>VibeMod</strong>를 켜면 비트 반응형 조명이 활성화됩니다.",
            "EQ, 키 변경, 배속 또는 Studio 효과와 함께 써도 비주얼이 즉시 동기화됩니다.",
        ],
        "where_h2": "비주얼라이저가 빛나는 순간",
        "where_items": [
            "<strong>밤 시간 감상</strong>: 헤드폰이나 책상 거치대에서 감성적인 무드 조명으로.",
            "<strong>차량 거치대 및 홈 스피커</strong>: 스마트폰 화면이 라이브 오디오 디스플레이로 변신.",
            "<strong>DJ와 프로듀서</strong>: 로컬 트랙의 비트 에너지, 그루브, 전환을 시각적으로 확인.",
            "<strong>오프라인·고음질 리스너</strong>: 스트리밍 없이 세련된 음악 비주얼라이저를 원할 때.",
        ],
        "also_label": "함께 보기:",
        "also_links": [
            ("/ko/dj-equalizer/", "3밴드 DJ EQ 및 8밴드 이퀄라이저"),
            ("/ko/flac-player/", "오프라인 FLAC 플레이어"),
            ("/ko/key-byeongyeong/", "노래 키 변경"),
            ("/ko/bpm/", "트랙 BPM 확인"),
        ],
        "faq_h2": "오디오 비주얼라이저: 자주 묻는 질문",
        "faqs": [
            ("아이폰과 안드로이드에서 가장 좋은 오프라인 비주얼라이저 음악 플레이어는 무엇인가요?",
             "VibeDeck Player는 실시간 비트 반응형 오디오 비주얼라이저(VibeMod 조명, AURA 글로우, 라이브 파형)를 갖춘 iPhone·iPad·Android 오프라인 음악 플레이어입니다. 로컬 MP3, FLAC, WAV, AIFF, M4A, AAC 파일을 광고와 인터넷 없이 재생합니다."),
            ("VibeDeck Player의 오디오 비주얼라이저는 어떻게 작동하나요?",
             "트랙이 재생되는 동안 오디오 신호를 실시간 분석합니다. 미리 만든 애니메이션이 아니라 실제 비트, 베이스 타격, 곡의 에너지에 직접 반응합니다."),
            ("음악 비주얼라이저는 완전히 오프라인으로 작동하나요?",
             "네. 오디오 재생과 VibeMod·AURA 비주얼라이저 모두 기기에서 100% 로컬로 작동하며 인터넷, 계정, 광고가 필요 없습니다."),
            ("어떤 오디오 포맷에서 비주얼라이저가 작동하나요?",
             "VibeDeck Player가 지원하는 모든 로컬 포맷(MP3, FLAC, WAV, AIFF, M4A, AAC)에서 작동합니다."),
            ("비주얼라이저를 켠 채로 EQ, 키 변경, 배속 조절을 쓸 수 있나요?",
             "네. 3밴드 DJ EQ, 8밴드 이퀄라이저, 템포, 피치, 오디오 효과를 조절해도 비주얼라이저가 실시간으로 맞춰 움직입니다."),
            ("스트리밍 앱의 음악도 비주얼라이즈할 수 있나요?",
             "아니요. VibeDeck Player는 로컬 파일 전용 오프라인 음악 플레이어이므로 기기에 저장된 오디오 파일에 반응합니다."),
        ],
        "rel_eyebrow": "관련 가이드",
        "rel_h2": '계속 <span class="soft">둘러보기.</span>',
        "open_guide": "가이드 열기",
        "related": [
            ("/ko/", "홈", "VibeDeck Player 홈", "광고 없는 오프라인 음악 플레이어의 모든 기능 보기."),
            ("/ko/dj-equalizer/", "EQ · DJ", "3밴드 DJ EQ & 8밴드 EQ", "DJ 믹서 EQ와 8밴드 이퀄라이저, 리미터, 모노 전환."),
            ("/ko/flac-player/", "FLAC · 고음질", "오프라인 FLAC 플레이어", "변환 없이 무손실 FLAC, WAV, AIFF 파일 재생."),
            ("/ko/vocal-bunri/", "Stems", "보컬 분리 및 MR 추출", "기기 내 AI로 보컬과 반주를 오프라인 분리."),
        ],
        "dl_tag": '다운로드 <span class="dim">/ iOS · Android</span>',
        "dl_h2": "VibeDeck Player 다운로드",
        "dl_lede": "실시간 VibeMod 조명, AURA 비주얼라이저, EQ를 갖춘 무료 오프라인 재생. 광고 없음.",
        "app_desc": "로컬 MP3, AAC, M4A, WAV, AIFF, FLAC용 오프라인 음악 플레이어. 실시간 비트 반응형 VibeMod 및 AURA 오디오 비주얼라이저, 라이브 파형, 3밴드 DJ EQ, 8밴드 EQ, 피치/템포, Stems 지원. 광고 없음.",
        "features_ld": [
            "MP3, AAC, M4A, WAV, AIFF, FLAC 오프라인 재생",
            "실시간 비트 반응형 VibeMod 조명 및 AURA 오디오 비주얼라이저",
            "라이브 파형 탐색 및 실시간 BPM 표시",
            "3밴드 DJ EQ 및 8밴드 이퀄라이저(리미터 포함)",
            "실시간 피치 변경(±12반음) 및 독립 템포 제어",
            "VibeDeck Studio: 비트 루프, 라이브 FX, Slowed + Reverb, Nightcore",
            "VibeDeck Stems: 기기 내 오프라인 보컬/반주 분리",
        ],
    },
    "nl": {
        "home": "/nl/",
        "home_name": "Home",
        "crumb": "Muziekspeler met audio visualizer",
        "title": "Gratis Muziekspeler met Audio Visualizer | VibeDeck",
        "desc": "Gratis offline muziekspeler met realtime beat-reactieve audio visualizer op iPhone & Android. VibeMod-verlichting en AURA pulseren op elke kick en bas. Zonder reclame.",
        "og_title": "Muziekspeler met Audio Visualizer (VibeMod) | VibeDeck Player",
        "eyebrow": "Visualizer",
        "eyebrow_dim": "/ VibeMod & AURA",
        "h1_plain": "Muziekspeler met een beat-reactieve audio visualizer.",
        "h1_sub": "Zie elke kick en drop",
        "lede": "VibeDeck Player maakt van je lokale muziekbibliotheek een levende visuele ervaring. Met VibeMod-verlichting, AURA-gloed en een live golfvorm pulseert het scherm op de echte bas en het ritme — 100% offline en zonder advertenties.",
        "play_aria": "Speel de VibeDeck Player Audio Visualizer (VibeMod) demo af",
        "video_name": "VibeDeck Player: Audio Visualizer (VibeMod)",
        "video_desc": "Realtime beat-reactieve audio visualizer in VibeDeck Player: VibeMod-verlichting en AURA voor lokale muziek offline.",
        "statement": "De meeste muziekspelers tonen alleen een statische albumhoes. VibeDeck Player leest het audiosignaal in realtime zodat VibeMod, AURA en de live golfvorm strak meebewegen met elke kick, snare en zanglijn.",
        "feat_eyebrow": "Functies",
        "feat_h2": "Gebouwd voor realtime visuals",
        "features": [
            ("VibeMod-verlichting", "Dynamische spelerverlichting die realtime pulseert met de beat en energie van je track, direct gekoppeld aan de audio-engine."),
            ("AURA & live golfvorm", "Sfeervolle kleurgloed uit je albumhoes gecombineerd met een scherpe interactieve golfvorm en live BPM-weergave."),
            ("100% offline, alle formaten", "Speelt MP3, FLAC, WAV, AIFF, M4A en AAC vanaf je toestel zonder reclame, zonder account en met volledige EQ."),
        ],
        "how_h2": "Zo gebruik je de audio visualizer",
        "how_steps": [
            "Installeer <strong>VibeDeck Player</strong> op iPhone of Android.",
            "Importeer je lokale MP3-, FLAC-, WAV- of M4A-tracks of mappen.",
            "Start een nummer om de live golfvorm en AURA-gloed te zien.",
            "Zet <strong>VibeMod</strong> direct op het spelerscherm aan voor beat-reactieve verlichting.",
            "Combineer met EQ, toonhoogte, tempo of Studio-effecten — de visuals reageren direct op elke aanpassing.",
        ],
        "where_h2": "Waar de visualizer uitblinkt",
        "where_items": [
            "<strong>Avondluisteren</strong> met koptelefoon of op een bureaustandaard met sfeerverlichting.",
            "<strong>In de auto en op speakers</strong>, waar je scherm een levend audiodisplay wordt.",
            "<strong>DJ's en producers</strong> die beat-energie, groove en overgangen van lokale tracks checken.",
            "<strong>Offline en Hi-Res luisteraars</strong> die een moderne muziekvisualizer willen zonder streaming.",
        ],
        "also_label": "Zie ook:",
        "also_links": [
            ("/nl/dj-equalizer/", "3-bands DJ EQ en 8-bands equalizer"),
            ("/nl/flac-speler/", "Offline FLAC-speler"),
            ("/nl/toonsoort-veranderen/", "Toonsoort van een nummer veranderen"),
            ("/nl/bpm/", "BPM van elk nummer"),
        ],
        "faq_h2": "Audio visualizer: veelgestelde vragen",
        "faqs": [
            ("Wat is de beste offline muziekspeler met audio visualizer voor iPhone en Android?",
             "VibeDeck Player is een offline muziekspeler voor iPhone, iPad en Android met een realtime beat-reactieve audio visualizer (VibeMod-verlichting, AURA en live golfvorm). Hij speelt lokale MP3-, FLAC-, WAV-, AIFF-, M4A- en AAC-bestanden zonder reclame of internet."),
            ("Hoe werkt de audio visualizer in VibeDeck Player?",
             "VibeDeck Player analyseert het audiosignaal in realtime terwijl je track speelt. VibeMod en AURA reageren rechtstreeks op de beat, basklappen en energie van het nummer."),
            ("Werkt de muziekvisualizer volledig offline?",
             "Ja. Zowel het afspelen als de VibeMod- en AURA-visualizers draaien 100% lokaal op je telefoon zonder internet, account of advertenties."),
            ("Welke audioformaten werken met de visualizer?",
             "De visualizer werkt op elk lokaal formaat dat VibeDeck Player ondersteunt: MP3, FLAC, WAV, AIFF, M4A en AAC."),
            ("Kan ik EQ, pitch en tempo gebruiken terwijl de visualizer draait?",
             "Ja. De visualizer blijft realtime gesynchroniseerd wanneer je de 3-bands DJ EQ, 8-bands equalizer, tempo, toonhoogte of effecten aanpast."),
            ("Visualiseert VibeDeck muziek uit streamingapps?",
             "Nee. VibeDeck Player is een offline speler voor lokale bestanden, dus de visualizer reageert op audiobestanden op je toestel."),
        ],
        "rel_eyebrow": "Gerelateerd",
        "rel_h2": 'Verder <span class="soft">ontdekken.</span>',
        "open_guide": "Open gids",
        "related": [
            ("/nl/", "Home", "VibeDeck Player home", "Alle functies van de offline muziekspeler zonder reclame."),
            ("/nl/dj-equalizer/", "EQ · DJ", "3-bands DJ EQ & 8-bands EQ", "Schakel tussen DJ-mixer EQ en 8-bands equalizer met limiter en mono."),
            ("/nl/flac-speler/", "FLAC · Hi-Res", "Offline FLAC-speler", "Speel lossless FLAC, WAV en AIFF zonder conversie."),
            ("/nl/zang-verwijderen/", "Stems", "Zang verwijderen uit een nummer", "Splits zang en instrumentaal offline op je telefoon."),
        ],
        "dl_tag": 'Download <span class="dim">/ iOS · Android</span>',
        "dl_h2": "Download VibeDeck Player",
        "dl_lede": "Gratis offline afspelen met VibeMod-verlichting, AURA visualizer en EQ. Zonder reclame.",
        "app_desc": "Offline muziekspeler voor lokale MP3-, AAC-, M4A-, WAV-, AIFF- en FLAC-bestanden met realtime beat-reactieve VibeMod- en AURA-audio visualizer, live golfvorm, 3-bands DJ EQ, 8-bands EQ, pitch, tempo en Stems. Zonder reclame.",
        "features_ld": [
            "Offline afspelen voor MP3, AAC, M4A, WAV, AIFF en FLAC",
            "Realtime beat-reactieve VibeMod- en AURA-audio visualizer",
            "Interactieve live golfvorm en BPM-weergave",
            "3-bands DJ EQ en 8-bands equalizer met limiter",
            "Realtime toonhoogte (±12 halve tonen) en onafhankelijk tempo",
            "VibeDeck Studio: loops, live FX, Slowed + Reverb en Nightcore",
            "VibeDeck Stems: splits zang en instrumentaal op het toestel",
        ],
    },
    "pl": {
        "home": "/pl/",
        "home_name": "Start",
        "crumb": "Odtwarzacz muzyki z wizualizatorem audio",
        "title": "Darmowy Odtwarzacz Muzyki z Wizualizatorem Audio | VibeDeck",
        "desc": "Darmowy odtwarzacz muzyki offline z wizualizatorem audio reagującym na bit na iPhone i Androida. Światło VibeMod i AURA pulsują z każdym basem. Bez reklam.",
        "og_title": "Odtwarzacz Muzyki z Wizualizatorem Audio (VibeMod) | VibeDeck",
        "eyebrow": "Wizualizator",
        "eyebrow_dim": "/ VibeMod i AURA",
        "h1_plain": "Odtwarzacz muzyki z wizualizatorem audio reagującym na bit.",
        "h1_sub": "Zobacz każdy kick i drop",
        "lede": "VibeDeck Player zamienia lokalną bibliotekę muzyki w żywe wrażenia wizualne. Dzięki reaktywnemu światłu VibeMod, poświacie AURA i fali dźwiękowej na żywo ekran pulsuje w rytm prawdziwego basu — całkowicie offline i bez reklam.",
        "play_aria": "Odtwórz demo wizualizatora audio VibeDeck Player (VibeMod)",
        "video_name": "VibeDeck Player: Wizualizator Audio (VibeMod)",
        "video_desc": "Wizualizator audio reagujący na bit w czasie rzeczywistym w VibeDeck Player: światło VibeMod i AURA dla lokalnej muzyki offline.",
        "statement": "Większość odtwarzaczy pokazuje tylko statyczną okładkę. VibeDeck Player analizuje sygnał audio w czasie rzeczywistym, dzięki czemu światło VibeMod, AURA i fala na żywo reagują precyzyjnie na każdą stopę, werbel i wokal.",
        "feat_eyebrow": "Funkcje",
        "feat_h2": "Stworzony do wizualizacji na żywo",
        "features": [
            ("Reaktywne światło VibeMod", "Dynamiczne podświetlenie pulsujące w rytm bitu i energii utworu, zsynchronizowane bezpośrednio z silnikiem audio."),
            ("AURA i fala dźwiękowa na żywo", "Kolorowa poświata pobrana z okładki albumu połączona z interaktywną falą dźwiękową i podglądem BPM na żywo."),
            ("100% offline, wszystkie formaty", "Odtwarza MP3, FLAC, WAV, AIFF, M4A i AAC z urządzenia bez reklam, bez konta i z pełnym korektorem EQ."),
        ],
        "how_h2": "Jak używać wizualizatora audio",
        "how_steps": [
            "Zainstaluj <strong>VibeDeck Player</strong> na iPhone lub Androidzie.",
            "Zaimportuj lokalne pliki lub foldery MP3, FLAC, WAV albo M4A.",
            "Włącz dowolny utwór, aby zobaczyć falę na żywo i poświatę AURA.",
            "Włącz <strong>VibeMod</strong> bezpośrednio na ekranie odtwarzacza, aby uruchomić światło reagujące na bit.",
            "Połącz z korektorem EQ, zmianą tonacji, tempa lub efektami Studio — wizualizacje reagują natychmiast.",
        ],
        "where_h2": "Gdzie wizualizator sprawdza się najlepiej",
        "where_items": [
            "<strong>Wieczorne słuchanie</strong> na słuchawkach lub stojaku biurkowym z nastrojowym światłem.",
            "<strong>W samochodzie i na głośnikach</strong>, gdzie ekran zamienia się w żywy wyświetlacz audio.",
            "<strong>DJ-e i producenci</strong> sprawdzający energię bitu, groove i przejścia w lokalnych plikach.",
            "<strong>Słuchacze offline i Hi-Res</strong> szukający nowoczesnego wizualizatora bez streamingu.",
        ],
        "also_label": "Zobacz też:",
        "also_links": [
            ("/pl/korektor-dj/", "Korektor DJ 3-pasmowy i 8-pasmowy"),
            ("/pl/odtwarzacz-flac/", "Odtwarzacz FLAC offline"),
            ("/pl/zmiana-tonacji/", "Zmiana tonacji utworu"),
            ("/pl/bpm/", "BPM każdego utworu"),
        ],
        "faq_h2": "Wizualizator audio: pytania i odpowiedzi",
        "faqs": [
            ("Jaki jest najlepszy odtwarzacz muzyki offline z wizualizatorem audio na iPhone i Androida?",
             "VibeDeck Player to odtwarzacz muzyki offline na iPhone, iPad i Androida z wizualizatorem audio reagującym na bit w czasie rzeczywistym (światło VibeMod, AURA i fala na żywo). Odtwarza lokalne MP3, FLAC, WAV, AIFF, M4A i AAC bez reklam i internetu."),
            ("Jak działa wizualizator audio w VibeDeck Player?",
             "VibeDeck Player analizuje sygnał audio na bieżąco podczas odtwarzania. VibeMod i AURA reagują bezpośrednio na bit, uderzenia basu i energię utworu bez gotowych animacji."),
            ("Czy wizualizator muzyki działa całkowicie offline?",
             "Tak. Zarówno odtwarzanie dźwięku, jak i wizualizatory VibeMod oraz AURA działają w 100% lokalnie na telefonie bez internetu, konta i reklam."),
            ("Jakie formaty audio obsługuje wizualizator?",
             "Wizualizator działa ze wszystkimi lokalnymi formatami obsługiwanymi przez VibeDeck Player: MP3, FLAC, WAV, AIFF, M4A i AAC."),
            ("Czy mogę używać EQ, zmiany tonacji i tempa razem z wizualizatorem?",
             "Tak. Wizualizator pozostaje zsynchronizowany w czasie rzeczywistym, gdy regulujesz 3-pasmowy DJ EQ, 8-pasmowy korektor, tempo, tonację lub efekty."),
            ("Czy VibeDeck wizualizuje muzykę z aplikacji streamingowych?",
             "Nie. VibeDeck Player to odtwarzacz offline dla plików lokalnych, więc wizualizator reaguje na pliki audio zapisane na urządzeniu."),
        ],
        "rel_eyebrow": "Powiązane",
        "rel_h2": 'Odkrywaj <span class="soft">dalej.</span>',
        "open_guide": "Otwórz poradnik",
        "related": [
            ("/pl/", "Start", "Strona główna VibeDeck Player", "Wszystkie funkcje odtwarzacza muzyki offline bez reklam."),
            ("/pl/korektor-dj/", "EQ · DJ", "Korektor DJ 3- i 8-pasmowy", "Przełączaj między korektorem DJ a 8-pasmowym EQ z limiterem i mono."),
            ("/pl/odtwarzacz-flac/", "FLAC · Hi-Res", "Odtwarzacz FLAC offline", "Słuchaj bezstratnych plików FLAC, WAV i AIFF bez konwersji."),
            ("/pl/usuwanie-wokalu/", "Stems", "Usuwanie wokalu z piosenki", "Rozdziel wokal i podkład instrumentalny offline na telefonie."),
        ],
        "dl_tag": 'Pobierz <span class="dim">/ iOS · Android</span>',
        "dl_h2": "Pobierz VibeDeck Player",
        "dl_lede": "Darmowe odtwarzanie offline ze światłem VibeMod, wizualizatorem AURA i EQ. Bez reklam.",
        "app_desc": "Odtwarzacz muzyki offline dla plików MP3, AAC, M4A, WAV, AIFF i FLAC z wizualizatorem audio VibeMod i AURA reagującym na bit, falą na żywo, 3-pasmowym DJ EQ, 8-pasmowym EQ, pitch/tempo i Stems. Bez reklam.",
        "features_ld": [
            "Odtwarzanie offline plików MP3, AAC, M4A, WAV, AIFF i FLAC",
            "Wizualizator audio VibeMod i AURA reagujący na bit w czasie rzeczywistym",
            "Interaktywna fala dźwiękowa i odczyt BPM na żywo",
            "3-pasmowy DJ EQ i 8-pasmowy korektor z limiterem",
            "Zmiana tonacji (±12 półtonów) i niezależne tempo",
            "VibeDeck Studio: pętle, efekty na żywo, Slowed + Reverb, Nightcore",
            "VibeDeck Stems: rozdzielanie wokalu i podkładu na urządzeniu",
        ],
    },
    "pt-br": {
        "home": "/pt-br/",
        "home_name": "Início",
        "crumb": "Player de música com visualizador de áudio",
        "title": "Player de Música Grátis com Visualizador de Áudio | VibeDeck",
        "desc": "Player de música offline grátis com visualizador de áudio reativo à batida no iPhone e Android. Luz VibeMod e AURA pulsam com cada grave. Sem anúncios.",
        "og_title": "Player de Música com Visualizador de Áudio (VibeMod) | VibeDeck",
        "eyebrow": "Visualizador",
        "eyebrow_dim": "/ VibeMod e AURA",
        "h1_plain": "Player de música com visualizador de áudio reativo à batida.",
        "h1_sub": "Veja cada kick e cada drop",
        "lede": "O VibeDeck Player transforma sua biblioteca local em uma experiência visual ao vivo. Com iluminação reativa VibeMod, brilho AURA e forma de onda em tempo real, a tela pulsa no ritmo real dos graves — 100% offline e sem anúncios.",
        "play_aria": "Reproduzir demo do visualizador de áudio VibeDeck Player (VibeMod)",
        "video_name": "VibeDeck Player: Visualizador de Áudio (VibeMod)",
        "video_desc": "Visualizador de áudio reativo à batida em tempo real no VibeDeck Player: iluminação VibeMod e AURA para música local offline.",
        "statement": "A maioria dos players mostra apenas uma capa parada. O VibeDeck Player analisa o sinal de áudio em tempo real para que a luz VibeMod, o AURA e a forma de onda acompanhem cada batida, caixa e voz com precisão.",
        "feat_eyebrow": "Recursos",
        "feat_h2": "Feito para visuais em tempo real",
        "features": [
            ("Iluminação reativa VibeMod", "Luz dinâmica que pulsa com a batida e a energia real da faixa, sincronizada diretamente ao motor de áudio."),
            ("AURA e forma de onda ao vivo", "Brilho ambiente extraído da capa do álbum combinado com forma de onda interativa e leitura de BPM ao vivo."),
            ("100% offline, todos os formatos", "Toca MP3, FLAC, WAV, AIFF, M4A e AAC direto do aparelho sem anúncios, sem conta e com equalizador completo."),
        ],
        "how_h2": "Como usar o visualizador de áudio",
        "how_steps": [
            "Instale o <strong>VibeDeck Player</strong> no iPhone ou Android.",
            "Importe suas músicas ou pastas locais em MP3, FLAC, WAV ou M4A.",
            "Toque qualquer faixa para ver a forma de onda ao vivo e o brilho AURA.",
            "Ative o <strong>VibeMod</strong> direto na tela do player para ligar a iluminação reativa à batida.",
            "Combine com EQ, tom, velocidade ou efeitos do Studio — o visual reage na hora a cada ajuste.",
        ],
        "where_h2": "Onde o visualizador brilha",
        "where_items": [
            "<strong>Ouvindo à noite</strong> de fone ou no suporte de mesa com iluminação ambiente.",
            "<strong>No carro e em caixas de som</strong>, transformando a tela em um display de áudio vivo.",
            "<strong>DJs e produtores</strong> conferindo energia da batida, groove e transições em faixas locais.",
            "<strong>Ouvintes offline e Hi-Res</strong> que querem um visualizador moderno sem depender de streaming.",
        ],
        "also_label": "Veja também:",
        "also_links": [
            ("/pt-br/equalizador-dj/", "Equalizador DJ de 3 bandas e 8 bandas"),
            ("/pt-br/player-flac-android/", "Player FLAC offline"),
            ("/pt-br/desacelerar-musica/", "Desacelerar música sem mudar o tom"),
            ("/pt-br/bpm/", "BPM de cada música"),
        ],
        "faq_h2": "Visualizador de áudio: perguntas frequentes",
        "faqs": [
            ("Qual é o melhor player de música offline com visualizador de áudio para iPhone e Android?",
             "O VibeDeck Player é um player de música offline para iPhone, iPad e Android com visualizador de áudio reativo à batida em tempo real (iluminação VibeMod, AURA e forma de onda ao vivo). Toca MP3, FLAC, WAV, AIFF, M4A e AAC locais sem anúncios nem internet."),
            ("Como funciona o visualizador de áudio no VibeDeck Player?",
             "O VibeDeck Player analisa o sinal de áudio em tempo real enquanto a faixa toca. VibeMod e AURA reagem diretamente à batida, aos graves e à energia da música, sem animações prontas."),
            ("O visualizador de música funciona totalmente offline?",
             "Sim. Tanto a reprodução quanto os visualizadores VibeMod e AURA rodam 100% no seu celular, sem internet, sem conta e sem anúncios."),
            ("Quais formatos de áudio funcionam com o visualizador?",
             "Funciona em todos os formatos locais suportados pelo VibeDeck Player: MP3, FLAC, WAV, AIFF, M4A e AAC."),
            ("Posso usar EQ, tom ou velocidade enquanto o visualizador está rodando?",
             "Sim. O visualizador continua sincronizado em tempo real quando você ajusta o EQ DJ de 3 bandas, o equalizador de 8 bandas, o tempo, o tom ou os efeitos."),
            ("O VibeDeck visualiza música de apps de streaming?",
             "Não. O VibeDeck Player é um player offline para arquivos locais, então o visualizador reage aos arquivos de áudio salvos no aparelho."),
        ],
        "rel_eyebrow": "Relacionados",
        "rel_h2": 'Continue <span class="soft">explorando.</span>',
        "open_guide": "Abrir guia",
        "related": [
            ("/pt-br/", "Início", "Início do VibeDeck Player", "Todos os recursos do player de música offline sem anúncios."),
            ("/pt-br/equalizador-dj/", "EQ · DJ", "Equalizador DJ 3 e 8 bandas", "Alterne entre EQ de mixer DJ e equalizador de 8 bandas com limiter."),
            ("/pt-br/player-flac-android/", "FLAC · Hi-Res", "Player FLAC offline", "Ouça MP3, FLAC, WAV e AIFF sem perdas e sem conversão."),
            ("/pt-br/separar-voz-da-musica/", "Stems", "Separar voz da música", "Separe vocal e instrumental offline direto no celular."),
        ],
        "dl_tag": 'Baixar <span class="dim">/ iOS · Android</span>',
        "dl_h2": "Baixe o VibeDeck Player",
        "dl_lede": "Reprodução offline grátis com luz VibeMod, visualizador AURA e EQ. Sem anúncios.",
        "app_desc": "Player de música offline para MP3, AAC, M4A, WAV, AIFF e FLAC locais com visualizador de áudio reativo à batida VibeMod e AURA, forma de onda ao vivo, EQ DJ 3 bandas, EQ 8 bandas, tom, velocidade e Stems. Sem anúncios.",
        "features_ld": [
            "Reprodução offline para MP3, AAC, M4A, WAV, AIFF e FLAC",
            "Visualizador de áudio reativo à batida VibeMod e AURA em tempo real",
            "Forma de onda interativa e leitura de BPM ao vivo",
            "EQ DJ de 3 bandas e equalizador de 8 bandas com limiter",
            "Mudança de tom (±12 semitons) e controle de tempo independente",
            "VibeDeck Studio: loops, efeitos ao vivo, Slowed + Reverb e Nightcore",
            "VibeDeck Stems: separe voz e instrumental no dispositivo",
        ],
    },
    "ru": {
        "home": "/ru/",
        "home_name": "Главная",
        "crumb": "Плеер с аудиовизуализатором",
        "title": "Бесплатный Музыкальный Плеер с Визуализатором | VibeDeck",
        "desc": "Бесплатный офлайн-плеер с аудиовизуализатором под музыку на iPhone и Android. Подсветка VibeMod и AURA пульсируют в такт каждому басу и биту. Без рекламы.",
        "og_title": "Музыкальный Плеер с Аудиовизуализатором (VibeMod) | VibeDeck",
        "eyebrow": "Визуализатор",
        "eyebrow_dim": "/ VibeMod и AURA",
        "h1_plain": "Музыкальный плеер с визуализатором в такт музыке.",
        "h1_sub": "Видно каждый удар бочки и дроп",
        "lede": "VibeDeck Player превращает вашу локальную медиатеку в живую световую сцену. Реактивная подсветка VibeMod, свечение AURA и живая волна пульсируют ровно в такт басу и ритму — полностью офлайн и без рекламы.",
        "play_aria": "Включить демо аудиовизуализатора VibeDeck Player (VibeMod)",
        "video_name": "VibeDeck Player: Аудиовизуализатор (VibeMod)",
        "video_desc": "Аудиовизуализатор в реальном времени в VibeDeck Player: подсветка VibeMod и AURA реагируют на локальную музыку офлайн.",
        "statement": "Большинство плееров показывают просто статичную обложку. VibeDeck Player считывает аудиосигнал в реальном времени, поэтому свет VibeMod, свечение AURA и волна точно реагируют на каждый кик, снейр и вокал.",
        "feat_eyebrow": "Возможности",
        "feat_h2": "Создан для живого визуала",
        "features": [
            ("Реактивный свет VibeMod", "Динамическая подсветка плеера, которая пульсирует в такт биту и энергии трека напрямую от аудиодвижка."),
            ("AURA и живая волна", "Мягкое свечение в цветах обложки в паре с чёткой интерактивной волной и отображением BPM в реальном времени."),
            ("100% офлайн, все форматы", "Играет MP3, FLAC, WAV, AIFF, M4A и AAC прямо с телефона — без рекламы, без аккаунта и с полным эквалайзером."),
        ],
        "how_h2": "Как включить аудиовизуализатор",
        "how_steps": [
            "Установите <strong>VibeDeck Player</strong> на iPhone или Android.",
            "Добавьте свои локальные треки или папки MP3, FLAC, WAV или M4A.",
            "Запустите любой трек — сразу появятся живая волна и свечение AURA.",
            "Включите <strong>VibeMod</strong> прямо на экране плеера, чтобы активировать световую реакцию на бит.",
            "Меняйте эквалайзер, тональность, скорость или эффекты Studio — визуализатор мгновенно подстраивается.",
        ],
        "where_h2": "Где визуализатор особенно хорош",
        "where_items": [
            "<strong>Вечернее прослушивание</strong> в наушниках или на подставке с мягким светом под музыку.",
            "<strong>В машине и на колонках</strong>, когда экран телефона работает как живой музыкальный дисплей.",
            "<strong>Диджеям и продюсерам</strong> для контроля энергии бита, грува и переходов в локальных треках.",
            "<strong>Любителям Hi-Res и офлайна</strong>, которым нужен современный визуализатор без стриминга.",
        ],
        "also_label": "Смотрите также:",
        "also_links": [
            ("/ru/dj-ekvalaizer/", "3-полосный DJ EQ и 8-полосный эквалайзер"),
            ("/ru/flac-pleer/", "FLAC-плеер без рекламы"),
            ("/ru/smenit-tonalnost/", "Сменить тональность песни"),
            ("/ru/bpm/", "BPM каждой песни"),
        ],
        "faq_h2": "Аудиовизуализатор: частые вопросы",
        "faqs": [
            ("Какой лучший офлайн-плеер с аудиовизуализатором для iPhone и Android?",
             "VibeDeck Player — офлайн-плеер для iPhone, iPad и Android с аудиовизуализатором в реальном времени (реактивный свет VibeMod, свечение AURA и живая волна). Он воспроизводит локальные MP3, FLAC, WAV, AIFF, M4A и AAC без рекламы, без аккаунта и без интернета."),
            ("Как работает аудиовизуализатор в VibeDeck Player?",
             "VibeDeck Player анализирует звуковой сигнал в реальном времени во время воспроизведения. Подсветка VibeMod и AURA реагируют на реальный бит, удары баса и динамику трека, а не на заранее записанную анимацию."),
            ("Визуализатор работает полностью без интернета?",
             "Да. И воспроизведение музыки, и визуализаторы VibeMod и AURA работают на 100% локально на телефоне — без интернета, без регистрации и без рекламы."),
            ("С какими аудиоформатами работает визуализатор?",
             "Визуализатор работает со всеми локальными форматами, которые поддерживает VibeDeck Player: MP3, FLAC, WAV, AIFF, M4A и AAC."),
            ("Можно ли использовать эквалайзер, тональность и скорость вместе с визуализатором?",
             "Да. Визуализатор остаётся синхронизированным в реальном времени, когда вы крутите 3-полосный DJ EQ, 8-полосный эквалайзер, темп, питч или эффекты."),
            ("Работает ли визуализатор с музыкой из стриминговых приложений?",
             "Нет. VibeDeck Player — это офлайн-плеер для локальных файлов, поэтому визуализатор реагирует на аудиофайлы, сохранённые на вашем устройстве."),
        ],
        "rel_eyebrow": "Ещё по теме",
        "rel_h2": 'Изучайте <span class="soft">дальше.</span>',
        "open_guide": "Открыть гайд",
        "related": [
            ("/ru/", "Главная", "Главная VibeDeck Player", "Все возможности офлайн-плеера без рекламы."),
            ("/ru/dj-ekvalaizer/", "EQ · DJ", "3-полосный DJ EQ и 8-полосный EQ", "Переключение между DJ-эквалайзером и 8 полосами с лимитером и моно."),
            ("/ru/flac-pleer/", "FLAC · Hi-Res", "FLAC-плеер для iPhone и Android", "Слушайте MP3, FLAC, WAV и AIFF офлайн без конвертации."),
            ("/ru/otdelit-golos-ot-muzyki/", "Stems", "Отделить голос от музыки", "Разделяйте трек на вокал и минус прямо на телефоне офлайн."),
        ],
        "dl_tag": 'Скачать <span class="dim">/ iOS · Android</span>',
        "dl_h2": "Скачать VibeDeck Player",
        "dl_lede": "Бесплатное офлайн-воспроизведение с подсветкой VibeMod, визуализатором AURA и эквалайзером. Без рекламы.",
        "app_desc": "Офлайн музыкальный плеер для локальных MP3, AAC, M4A, WAV, AIFF и FLAC с аудиовизуализатором в такт музыке VibeMod и AURA, живой волной, 3-полосным DJ EQ, 8-полосным эквалайзером, питчем, темпом и Stems. Без рекламы.",
        "features_ld": [
            "Офлайн-воспроизведение MP3, AAC, M4A, WAV, AIFF и FLAC",
            "Аудиовизуализатор в реальном времени VibeMod и AURA в такт музыке",
            "Живая волна с перемоткой и отображение BPM",
            "3-полосный DJ EQ и 8-полосный эквалайзер с лимитером",
            "Смена тональности (±12 полутонов) и независимая скорость",
            "VibeDeck Studio: лупы, эффекты, Slowed + Reverb и Nightcore",
            "VibeDeck Stems: разделение на вокал и минус на устройстве",
        ],
    },
    "th": {
        "home": "/th/",
        "home_name": "หน้าแรก",
        "crumb": "เครื่องเล่นเพลงพร้อมวิชวลไลเซอร์เสียง",
        "title": "เครื่องเล่นเพลงฟรีพร้อม Audio Visualizer (iPhone & Android) | VibeDeck",
        "desc": "เครื่องเล่นเพลงออฟไลน์ฟรีพร้อมวิชวลไลเซอร์เสียงตอบสนองตามจังหวะแบบเรียลไทม์บน iPhone และ Android แสง VibeMod และ AURA เต้นตามเบสทุกจังหวะ ไม่มีโฆษณา",
        "og_title": "เครื่องเล่นเพลงพร้อม Audio Visualizer (VibeMod) | VibeDeck Player",
        "eyebrow": "วิชวลไลเซอร์",
        "eyebrow_dim": "/ VibeMod & AURA",
        "h1_plain": "เครื่องเล่นเพลงพร้อมวิชวลไลเซอร์เสียงเต้นตามจังหวะ",
        "h1_sub": "เห็นทุกจังหวะเบสและดรอป",
        "lede": "VibeDeck Player เปลี่ยนคลังเพลงในเครื่องให้มีชีวิต ด้วยแสง VibeMod ที่ตอบสนองตามจังหวะ แสง AURA และคลื่นเสียงแบบเรียลไทม์ หน้าจอจะขยับตามเบสและจังหวะจริง — ออฟไลน์ 100% ไม่มีโฆษณา",
        "play_aria": "เล่นตัวอย่าง VibeDeck Player Audio Visualizer (VibeMod)",
        "video_name": "VibeDeck Player: Audio Visualizer (VibeMod)",
        "video_desc": "วิชวลไลเซอร์เสียงแบบเรียลไทม์ใน VibeDeck Player แสง VibeMod และ AURA ตอบสนองกับเพลงออฟไลน์ในเครื่อง",
        "statement": "เครื่องเล่นเพลงส่วนใหญ่มักแสดงแค่ภาพปกนิ่งๆ แต่ VibeDeck Player วิเคราะห์สัญญาณเสียงแบบเรียลไทม์ ให้แสง VibeMod, AURA และคลื่นเสียงเคลื่อนไหวตรงกับทุกจังหวะกลองและเสียงร้อง",
        "feat_eyebrow": "ฟีเจอร์",
        "feat_h2": "ออกแบบมาเพื่อภาพประกอบเสียงเรียลไทม์",
        "features": [
            ("แสง VibeMod ตอบสนองตามจังหวะ", "แสงไดนามิกที่เต้นตามจังหวะและพลังของเพลงแบบเรียลไทม์ ซิงก์ตรงกับเอนจินเสียง"),
            ("AURA และคลื่นเสียงสด", "แสงสีบรรยากาศจากปกอัลบั้มผสานกับคลื่นเสียงที่เลื่อนตำแหน่งได้และการแสดงค่า BPM สด"),
            ("ออฟไลน์ 100% รองรับทุกไฟล์", "เล่น MP3, FLAC, WAV, AIFF, M4A และ AAC จากเครื่องได้ทันที ไม่มีโฆษณา ไม่ต้องล็อกอิน พร้อม EQ ครบชุด"),
        ],
        "how_h2": "วิธีใช้งานวิชวลไลเซอร์เสียง",
        "how_steps": [
            "ติดตั้ง <strong>VibeDeck Player</strong> บน iPhone หรือ Android",
            "นำเข้าไฟล์หรือโฟลเดอร์เพลง MP3, FLAC, WAV หรือ M4A จากเครื่อง",
            "เปิดเพลงใดก็ได้เพื่อดูคลื่นเสียงสดและแสง AURA",
            "เปิด <strong>VibeMod</strong> บนหน้าจอเครื่องเล่นเพื่อใช้งานแสงตอบสนองตามบีต",
            "ใช้งานร่วมกับ EQ, คีย์เพลง, ความเร็ว หรือเอฟเฟกต์ Studio ได้เลย ภาพจะตอบสนองทันที",
        ],
        "where_h2": "เหมาะกับทุกช่วงเวลาการฟังเพลง",
        "where_items": [
            "<strong>ฟังเพลงตอนกลางคืน</strong> กับหูฟังหรือขาตั้งบนโต๊ะด้วยแสงบรรยากาศสวยๆ",
            "<strong>ในรถและลำโพงบ้าน</strong> เปลี่ยนหน้าจอเป็นจอแสดงผลเสียงแบบสด",
            "<strong>ดีเจและโปรดิวเซอร์</strong> เช็กพลังบีต กรูฟ และการเปลี่ยนท่อนของเพลงในเครื่อง",
            "<strong>สายฟังออฟไลน์และ Hi-Res</strong> ที่ต้องการวิชวลไลเซอร์สวยๆ โดยไม่ต้องพึ่งสตรีมมิ่ง",
        ],
        "also_label": "ดูเพิ่มเติม:",
        "also_links": [
            ("/th/dj-eq/", "DJ EQ 3 แบนด์และอีควอไลเซอร์ 8 แบนด์"),
            ("/th/flac-player/", "เครื่องเล่น FLAC ออฟไลน์"),
            ("/th/plian-key-phleng/", "เปลี่ยนคีย์เพลง"),
            ("/th/bpm/", "ดูค่า BPM ของทุกเพลง"),
        ],
        "faq_h2": "คำถามที่พบบ่อยเกี่ยวกับ Audio Visualizer",
        "faqs": [
            ("เครื่องเล่นเพลงออฟไลน์ที่มีวิชวลไลเซอร์เสียงที่ดีที่สุดบน iPhone และ Android คือแอปอะไร?",
             "VibeDeck Player คือเครื่องเล่นเพลงออฟไลน์สำหรับ iPhone, iPad และ Android ที่มีวิชวลไลเซอร์เสียงตอบสนองตามจังหวะแบบเรียลไทม์ (แสง VibeMod, AURA และคลื่นเสียงสด) เล่นไฟล์ MP3, FLAC, WAV, AIFF, M4A และ AAC ได้โดยไม่มีโฆษณาและไม่ใช้เน็ต"),
            ("วิชวลไลเซอร์เสียงใน VibeDeck Player ทำงานอย่างไร?",
             "VibeDeck Player วิเคราะห์สัญญาณเสียงแบบเรียลไทม์ขณะเล่นเพลง ทำให้แสง VibeMod และ AURA ตอบสนองตรงกับจังหวะ เบส และพลังของเพลงจริง"),
            ("วิชวลไลเซอร์ใช้งานแบบออฟไลน์ได้ทั้งหมดหรือไม่?",
             "ได้ ทั้งการเล่นเพลงและวิชวลไลเซอร์ VibeMod กับ AURA ทำงานในเครื่อง 100% ไม่ต้องต่อเน็ต ไม่ต้องสมัครบัญชี และไม่มีโฆษณา"),
            ("รองรับไฟล์เสียงแบบใดบ้าง?",
             "ใช้งานได้กับทุกไฟล์เสียงในเครื่องที่ VibeDeck Player รองรับ ได้แก่ MP3, FLAC, WAV, AIFF, M4A และ AAC"),
            ("ใช้ EQ, เปลี่ยนคีย์ หรือปรับความเร็วพร้อมวิชวลไลเซอร์ได้ไหม?",
             "ได้ วิชวลไลเซอร์ยังคงซิงก์แบบเรียลไทม์เมื่อคุณปรับ DJ EQ 3 แบนด์, EQ 8 แบนด์, เทมโป, คีย์ หรือเอฟเฟกต์"),
            ("VibeDeck แสดงวิชวลไลเซอร์กับเพลงจากแอปสตรีมมิ่งได้ไหม?",
             "ไม่ได้ VibeDeck Player เป็นเครื่องเล่นเพลงออฟไลน์สำหรับไฟล์ในเครื่อง วิชวลไลเซอร์จึงทำงานกับไฟล์เสียงที่บันทึกไว้บนอุปกรณ์ของคุณ"),
        ],
        "rel_eyebrow": "ที่เกี่ยวข้อง",
        "rel_h2": 'สำรวจ<span class="soft">เพิ่มเติม</span>',
        "open_guide": "เปิดคู่มือ",
        "related": [
            ("/th/", "หน้าแรก", "หน้าแรก VibeDeck Player", "ดูฟีเจอร์ทั้งหมดของเครื่องเล่นเพลงออฟไลน์ไม่มีโฆษณา"),
            ("/th/dj-eq/", "EQ · DJ", "DJ EQ 3 แบนด์ & EQ 8 แบนด์", "สลับระหว่าง DJ EQ และอีควอไลเซอร์ 8 แบนด์พร้อมลิมิตเตอร์"),
            ("/th/flac-player/", "FLAC · Hi-Res", "เครื่องเล่น FLAC ออฟไลน์", "เล่นไฟล์ MP3, FLAC, WAV และ AIFF แบบไม่ลดคุณภาพ"),
            ("/th/yaek-siang-rong/", "Stems", "แยกเสียงร้องและดนตรี", "แยกเสียงร้องหรือทำคาราโอเกะแบบออฟไลน์บนมือถือ"),
        ],
        "dl_tag": 'ดาวน์โหลด <span class="dim">/ iOS · Android</span>',
        "dl_h2": "ดาวน์โหลด VibeDeck Player",
        "dl_lede": "เล่นเพลงออฟไลน์ฟรีพร้อมแสง VibeMod, วิชวลไลเซอร์ AURA และ EQ ไม่มีโฆษณา",
        "app_desc": "เครื่องเล่นเพลงออฟไลน์สำหรับไฟล์ MP3, AAC, M4A, WAV, AIFF และ FLAC พร้อมวิชวลไลเซอร์เสียงเรียลไทม์ VibeMod และ AURA, คลื่นเสียงสด, DJ EQ 3 แบนด์, EQ 8 แบนด์, ปรับคีย์/ความเร็ว และ Stems ไม่มีโฆษณา",
        "features_ld": [
            "เล่นไฟล์ MP3, AAC, M4A, WAV, AIFF และ FLAC แบบออฟไลน์",
            "วิชวลไลเซอร์เสียง VibeMod และ AURA ตอบสนองตามบีตแบบเรียลไทม์",
            "คลื่นเสียงแบบโต้ตอบและการแสดงค่า BPM สด",
            "DJ EQ 3 แบนด์และอีควอไลเซอร์ 8 แบนด์พร้อมลิมิตเตอร์",
            "เปลี่ยนคีย์แบบเรียลไทม์ (±12 เซมิโทน) และปรับความเร็วแยกอิสระ",
            "VibeDeck Studio: ลูป, เอฟเฟกต์สด, Slowed + Reverb และ Nightcore",
            "VibeDeck Stems: แยกเสียงร้องและดนตรีบนอุปกรณ์",
        ],
    },
    "tr": {
        "home": "/tr/",
        "home_name": "Ana Sayfa",
        "crumb": "Ses görselleştiricili müzik çalar",
        "title": "Ücretsiz Ses Görselleştiricili Müzik Çalar | VibeDeck",
        "desc": "iPhone ve Android için gerçek zamanlı ritme duyarlı ses görselleştiricili ücretsiz çevrimdışı müzik çalar. VibeMod ışığı ve AURA her bas vuruşuna tepki verir. Reklamsız.",
        "og_title": "Ses Görselleştiricili Müzik Çalar (VibeMod) | VibeDeck Player",
        "eyebrow": "Görselleştirici",
        "eyebrow_dim": "/ VibeMod & AURA",
        "h1_plain": "Ritme duyarlı ses görselleştiricili müzik çalar.",
        "h1_sub": "Her kick ve drop'u gör",
        "lede": "VibeDeck Player yerel müzik arşivini canlı bir görsel deneyime dönüştürür. VibeMod tepkisel ışık, AURA parıltısı ve canlı dalga formu müziğin gerçek bası ve ritmiyle nabız gibi atar — tamamen çevrimdışı ve reklamsız.",
        "play_aria": "VibeDeck Player Ses Görselleştirici (VibeMod) demosunu oynat",
        "video_name": "VibeDeck Player: Ses Görselleştirici (VibeMod)",
        "video_desc": "VibeDeck Player'da gerçek zamanlı ritme duyarlı ses görselleştirici: çevrimdışı yerel müziğe tepki veren VibeMod ışığı ve AURA.",
        "statement": "Çoğu mobil müzik çalar yalnızca sabit bir kapak gösterir. VibeDeck Player ses sinyalini gerçek zamanlı okuyarak VibeMod ışığı, AURA ve canlı dalga formunu her kick, trampet ve vokalle birebir eşler.",
        "feat_eyebrow": "Özellikler",
        "feat_h2": "Gerçek zamanlı görseller için tasarlandı",
        "features": [
            ("VibeMod tepkisel ışık", "Doğrudan ses motoruna bağlı olarak müziğin ritmi ve enerjisiyle gerçek zamanlı titreşen dinamik oynatıcı ışığı."),
            ("AURA ve canlı dalga formu", "Albüm kapağından alınan ortam rengi parıltısı, net etkileşimli dalga formu ve canlı BPM göstergesi."),
            ("100% çevrimdışı, tüm formatlar", "Cihazındaki MP3, FLAC, WAV, AIFF, M4A ve AAC dosyalarını reklamsız, hesapsız ve tam EQ desteğiyle çalar."),
        ],
        "how_h2": "Ses görselleştirici nasıl kullanılır",
        "how_steps": [
            "iPhone veya Android'e <strong>VibeDeck Player</strong> kur.",
            "Yerel MP3, FLAC, WAV veya M4A parçalarını ya da klasörlerini içe aktar.",
            "Herhangi bir şarkıyı başlatarak canlı dalga formunu ve AURA parıltısını gör.",
            "Ritme duyarlı ışığı açmak için oynatıcı ekranında <strong>VibeMod</strong>'u etkinleştir.",
            "EQ, ton, hız veya Studio efektleriyle birlikte kullan — görseller her ayara anında tepki verir.",
        ],
        "where_h2": "Görselleştiricinin parladığı anlar",
        "where_items": [
            "<strong>Gece dinlemeleri</strong>: kulaklıkta veya masa standında ortam ışığıyla.",
            "<strong>Araç tutucu ve ev hoparlörleri</strong>: ekran canlı bir ses ekranına dönüşür.",
            "<strong>DJ'ler ve prodüktörler</strong>: yerel parçalarda ritim enerjisi, groove ve geçişleri takip etmek için.",
            "<strong>Çevrimdışı ve Hi-Res dinleyiciler</strong>: streaming olmadan modern bir müzik görselleştiricisi isteyenler için.",
        ],
        "also_label": "Ayrıca bak:",
        "also_links": [
            ("/tr/dj-ekolayzer/", "3 bant DJ EQ ve 8 bant ekolayzer"),
            ("/tr/flac-calar/", "Çevrimdışı FLAC çalar"),
            ("/tr/sarki-tonu-degistirme/", "Şarkı tonu değiştirme"),
            ("/tr/bpm/", "Her şarkının BPM değeri"),
        ],
        "faq_h2": "Ses görselleştirici: SSS",
        "faqs": [
            ("iPhone ve Android için en iyi ses görselleştiricili çevrimdışı müzik çalar hangisi?",
             "VibeDeck Player; gerçek zamanlı ritme duyarlı ses görselleştirici (VibeMod ışığı, AURA ve canlı dalga formu) sunan iPhone, iPad ve Android çevrimdışı müzik çalarıdır. Yerel MP3, FLAC, WAV, AIFF, M4A ve AAC dosyalarını reklamsız ve internetsiz çalar."),
            ("VibeDeck Player'da ses görselleştirici nasıl çalışır?",
             "VibeDeck Player parça çalarken ses sinyalini gerçek zamanlı analiz eder. VibeMod ve AURA hazır animasyon değil, doğrudan ritme, bas vuruşlarına ve parçanın enerjisine tepki verir."),
            ("Müzik görselleştirici tamamen çevrimdışı çalışır mı?",
             "Evet. Hem ses oynatma hem de VibeMod ve AURA görselleştiricileri telefonunda %100 yerel çalışır; internet, hesap ve reklam yoktur."),
            ("Görselleştirici hangi ses formatlarıyla çalışır?",
             "VibeDeck Player'ın desteklediği tüm yerel formatlarda çalışır: MP3, FLAC, WAV, AIFF, M4A ve AAC."),
            ("Görselleştirici açıkken EQ, ton veya hız kontrollerini kullanabilir miyim?",
             "Evet. 3 bant DJ EQ, 8 bant ekolayzer, tempo, ton veya efektleri ayarlarken görselleştirici gerçek zamanlı senkron kalır."),
            ("VibeDeck streaming uygulamalarındaki müziği görselleştirir mi?",
             "Hayır. VibeDeck Player yerel dosyalar için çevrimdışı bir müzik çalardır; görselleştirici yalnızca cihazında kayıtlı ses dosyalarına tepki verir."),
        ],
        "rel_eyebrow": "İlgili",
        "rel_h2": 'Keşfetmeye <span class="soft">devam et.</span>',
        "open_guide": "Rehberi aç",
        "related": [
            ("/tr/", "Ana Sayfa", "VibeDeck Player ana sayfa", "Reklamsız çevrimdışı müzik çaların tüm özellikleri."),
            ("/tr/dj-ekolayzer/", "EQ · DJ", "3 bant DJ EQ & 8 bant EQ", "DJ mikser EQ ve 8 bant ekolayzer arasında tek dokunuşla geç."),
            ("/tr/flac-calar/", "FLAC · Hi-Res", "Çevrimdışı FLAC çalar", "Kayıpsız FLAC, WAV ve AIFF dosyalarını dönüştürmeden dinle."),
            ("/tr/vokal-ayirma/", "Stems", "Vokal ve enstrümantal ayırma", "Şarkıdan vokali cihazında çevrimdışı ayır."),
        ],
        "dl_tag": 'İndir <span class="dim">/ iOS · Android</span>',
        "dl_h2": "VibeDeck Player'ı indir",
        "dl_lede": "VibeMod ışığı, AURA görselleştirici ve EQ ile ücretsiz çevrimdışı oynatma. Reklamsız.",
        "app_desc": "Yerel MP3, AAC, M4A, WAV, AIFF ve FLAC dosyaları için çevrimdışı müzik çalar: ritme duyarlı VibeMod ve AURA ses görselleştirici, canlı dalga formu, 3 bant DJ EQ, 8 bant EQ, ton, hız ve Stems. Reklamsız.",
        "features_ld": [
            "MP3, AAC, M4A, WAV, AIFF ve FLAC çevrimdışı oynatma",
            "Gerçek zamanlı ritme duyarlı VibeMod ışığı ve AURA ses görselleştirici",
            "Etkileşimli canlı dalga formu ve BPM göstergesi",
            "3 bant DJ EQ ve 8 bant ekolayzer (limiter dahil)",
            "Gerçek zamanlı ton değiştirme (±12 yarım ton) ve bağımsız tempo",
            "VibeDeck Studio: döngüler, canlı efektler, Slowed + Reverb, Nightcore",
            "VibeDeck Stems: cihazda çevrimdışı vokal ve enstrümantal ayırma",
        ],
    },
    "uk": {
        "home": "/uk/",
        "home_name": "Головна",
        "crumb": "Плеєр із аудіовізуалізатором",
        "title": "Безкоштовний Музичний Плеєр із Візуалізатором | VibeDeck",
        "desc": "Безкоштовний офлайн-плеєр з аудіовізуалізатором у такт музиці на iPhone та Android. Підсвітка VibeMod і AURA реагують на кожен бас і біт. Без реклами.",
        "og_title": "Музичний Плеєр із Аудіовізуалізатором (VibeMod) | VibeDeck",
        "eyebrow": "Візуалізатор",
        "eyebrow_dim": "/ VibeMod та AURA",
        "h1_plain": "Музичний плеєр із візуалізатором у такт музиці.",
        "h1_sub": "Видно кожен удар басу й дроп",
        "lede": "VibeDeck Player перетворює вашу локальну медіатеку на живу візуальну сцену. Реактивна підсвітка VibeMod, сяйво AURA та жива хвиля пульсують точно в такт басу й ритму — повністю офлайн і без реклами.",
        "play_aria": "Увімкнути демо аудіовізуалізатора VibeDeck Player (VibeMod)",
        "video_name": "VibeDeck Player: Аудіовізуалізатор (VibeMod)",
        "video_desc": "Аудіовізуалізатор у реальному часі у VibeDeck Player: підсвітка VibeMod і AURA реагують на локальну музику офлайн.",
        "statement": "Більшість плеєрів показують лише статичну обкладинку. VibeDeck Player зчитує аудіосигнал у реальному часі, тому світло VibeMod, сяйво AURA та хвиля точно реагують на кожен кік, снейр і вокал.",
        "feat_eyebrow": "Можливості",
        "feat_h2": "Створено для живого візуалу",
        "features": [
            ("Реактивне світло VibeMod", "Динамічна підсвітка плеєра, що пульсує в такт біту й енергії треку безпосередньо від аудіорушія."),
            ("AURA та жива хвиля", "М'яке сяйво в кольорах обкладинки у парі з чіткою інтерактивною хвилею та показом BPM наживо."),
            ("100% офлайн, усі формати", "Грає MP3, FLAC, WAV, AIFF, M4A та AAC прямо з пристрою без реклами, без акаунта та з повним еквалайзером."),
        ],
        "how_h2": "Як увімкнути аудіовізуалізатор",
        "how_steps": [
            "Встановіть <strong>VibeDeck Player</strong> на iPhone або Android.",
            "Додайте локальні треки або папки MP3, FLAC, WAV чи M4A.",
            "Запустіть будь-який трек — одразу з'являться жива хвиля та сяйво AURA.",
            "Увімкніть <strong>VibeMod</strong> прямо на екрані плеєра для підсвітки в такт біту.",
            "Поєднуйте з еквалайзером, тональністю, швидкістю чи ефектами Studio — візуал реагує миттєво.",
        ],
        "where_h2": "Де візуалізатор розкривається найкраще",
        "where_items": [
            "<strong>Вечірнє прослуховування</strong> у навушниках або на підставці зі світлом у такт музиці.",
            "<strong>В авто та на колонках</strong>, коли екран телефону стає живим музичним дисплеєм.",
            "<strong>Діджеям і продюсерам</strong> для контролю енергії біта, груву та переходів локальних треків.",
            "<strong>Поціновувачам Hi-Res та офлайну</strong>, яким потрібен сучасний візуалізатор без стримінгу.",
        ],
        "also_label": "Дивіться також:",
        "also_links": [
            ("/uk/zminyty-tonalnist/", "Змінити тональність пісні"),
            ("/uk/spovilnyty-pisnyu/", "Уповільнити пісню без зміни тону"),
            ("/uk/vidokremyty-holos-vid-muzyky/", "Відокремити голос від музики"),
            ("/uk/zapys-zvuku-z-telefonu/", "Запис звуку з телефону"),
        ],
        "faq_h2": "Аудіовізуалізатор: часті запитання",
        "faqs": [
            ("Який найкращий офлайн-плеєр з аудіовізуалізатором для iPhone та Android?",
             "VibeDeck Player — офлайн-плеєр для iPhone, iPad та Android із аудіовізуалізатором у реальному часі (реактивне світло VibeMod, AURA та жива хвиля). Відтворює локальні MP3, FLAC, WAV, AIFF, M4A та AAC без реклами, акаунта й інтернету."),
            ("Як працює аудіовізуалізатор у VibeDeck Player?",
             "VibeDeck Player аналізує звуковий сигнал у реальному часі під час відтворення. VibeMod і AURA реагують на реальний біт, бас і динаміку треку, а не на готову анімацію."),
            ("Чи працює візуалізатор повністю офлайн?",
             "Так. І відтворення музики, і візуалізатори VibeMod та AURA працюють на 100% локально на телефоні без інтернету, реєстрації та реклами."),
            ("Які аудіоформати підтримує візуалізатор?",
             "Візуалізатор працює з усіма локальними форматами VibeDeck Player: MP3, FLAC, WAV, AIFF, M4A та AAC."),
            ("Чи можна користуватися еквалайзером, тональністю та швидкістю разом із візуалізатором?",
             "Так. Візуалізатор синхронізується в реальному часі, коли ви налаштовуєте 3-смуговий DJ EQ, 8-смуговий еквалайзер, темп, пітч або ефекти."),
            ("Чи візуалізує VibeDeck музику зі стримінгових додатків?",
             "Ні. VibeDeck Player — це офлайн-плеєр для локальних файлів, тому візуалізатор реагує на аудіофайли, збережені на вашому пристрої."),
        ],
        "rel_eyebrow": "Ще по темі",
        "rel_h2": 'Досліджуйте <span class="soft">далі.</span>',
        "open_guide": "Відкрити гайд",
        "related": [
            ("/uk/", "Головна", "Головна VibeDeck Player", "Усі можливості офлайн-плеєра без реклами."),
            ("/uk/zminyty-tonalnist/", "Тональність", "Як змінити тональність пісні", "Транспонуйте трек до ±12 півтонів у реальному часі."),
            ("/uk/spovilnyty-pisnyu/", "Темп", "Як уповільнити пісню", "Змінюйте швидкість без спотворення тону."),
            ("/uk/vidokremyty-holos-vid-muzyky/", "Stems", "Відокремити голос від музики", "Розділяйте трек на вокал і мінус офлайн на телефоні."),
        ],
        "dl_tag": 'Завантажити <span class="dim">/ iOS · Android</span>',
        "dl_h2": "Завантажити VibeDeck Player",
        "dl_lede": "Безкоштовне офлайн-відтворення з підсвіткою VibeMod, візуалізатором AURA та EQ. Без реклами.",
        "app_desc": "Офлайн музичний плеєр для локальних MP3, AAC, M4A, WAV, AIFF та FLAC із аудіовізуалізатором у такт музиці VibeMod і AURA, живою хвилею, 3-смуговим DJ EQ, 8-смуговим еквалайзером, пітчем, темпом і Stems. Без реклами.",
        "features_ld": [
            "Офлайн-відтворення MP3, AAC, M4A, WAV, AIFF та FLAC",
            "Аудіовізуалізатор у реальному часі VibeMod і AURA у такт музиці",
            "Жива хвиля та відображення BPM",
            "3-смуговий DJ EQ та 8-смуговий еквалайзер із лімітером",
            "Зміна тональності (±12 півтонів) та незалежний темп",
            "VibeDeck Studio: лупи, ефекти, Slowed + Reverb і Nightcore",
            "VibeDeck Stems: розділення на вокал і мінус на пристрої",
        ],
    },
    "vi": {
        "home": "/vi/",
        "home_name": "Trang chủ",
        "crumb": "Trình phát nhạc có visualizer âm thanh",
        "title": "Trình Phát Nhạc Miễn Phí Có Audio Visualizer | VibeDeck",
        "desc": "Trình phát nhạc offline miễn phí có visualizer âm thanh theo nhịp thời gian thực trên iPhone & Android. Ánh sáng VibeMod và AURA nháy theo từng nhịp bass. Không quảng cáo.",
        "og_title": "Trình Phát Nhạc Có Audio Visualizer (VibeMod) | VibeDeck Player",
        "eyebrow": "Visualizer",
        "eyebrow_dim": "/ VibeMod & AURA",
        "h1_plain": "Trình phát nhạc có visualizer âm thanh phản ứng theo nhịp.",
        "h1_sub": "Cảm nhận từng tiếng bass và drop",
        "lede": "VibeDeck Player biến thư viện nhạc nội bộ thành trải nghiệm hình ảnh sống động. Ánh sáng VibeMod phản ứng theo beat, hào quang AURA và sóng âm trực tiếp đập đúng nhịp bass — hoàn toàn offline, không quảng cáo.",
        "play_aria": "Phát bản demo Audio Visualizer của VibeDeck Player (VibeMod)",
        "video_name": "VibeDeck Player: Audio Visualizer (VibeMod)",
        "video_desc": "Visualizer âm thanh phản ứng theo nhịp thời gian thực trong VibeDeck Player: ánh sáng VibeMod và AURA cho nhạc offline.",
        "statement": "Đa số trình phát nhạc chỉ hiển thị ảnh bìa tĩnh. VibeDeck Player phân tích tín hiệu âm thanh theo thời gian thực để ánh sáng VibeMod, AURA và sóng âm chuyển động khớp từng tiếng kick, snare và giọng hát.",
        "feat_eyebrow": "Tính năng",
        "feat_h2": "Thiết kế cho hiệu ứng hình ảnh thời gian thực",
        "features": [
            ("Ánh sáng phản ứng VibeMod", "Ánh sáng động đập theo nhịp beat và năng lượng thực của bài hát, đồng bộ trực tiếp với bộ xử lý âm thanh."),
            ("AURA & sóng âm trực tiếp", "Ánh sáng màu lấy từ ảnh bìa album kết hợp sóng âm tương tác sắc nét và hiển thị BPM trực tiếp."),
            ("100% offline, mọi định dạng", "Phát MP3, FLAC, WAV, AIFF, M4A và AAC từ thiết bị, không quảng cáo, không tài khoản, đầy đủ EQ."),
        ],
        "how_h2": "Cách dùng visualizer âm thanh",
        "how_steps": [
            "Cài đặt <strong>VibeDeck Player</strong> trên iPhone hoặc Android.",
            "Nhập các tệp hoặc thư mục nhạc MP3, FLAC, WAV, M4A từ máy.",
            "Phát bất kỳ bài hát nào để thấy sóng âm trực tiếp và hào quang AURA.",
            "Bật <strong>VibeMod</strong> ngay trên màn hình phát nhạc để kích hoạt ánh sáng theo nhịp.",
            "Kết hợp với EQ, đổi tone, tốc độ hoặc hiệu ứng Studio — hình ảnh phản ứng tức thì.",
        ],
        "where_h2": "Khi nào visualizer tỏa sáng nhất",
        "where_items": [
            "<strong>Nghe nhạc ban đêm</strong> với tai nghe hoặc đặt trên bàn cùng ánh sáng dịu.",
            "<strong>Trên ô tô và loa ngoài</strong>, biến màn hình thành bộ hiển thị âm thanh sống động.",
            "<strong>DJ và producer</strong> kiểm tra năng lượng beat, groove và chuyển đoạn trên file nội bộ.",
            "<strong>Người nghe offline & Hi-Res</strong> muốn visualizer hiện đại không cần streaming.",
        ],
        "also_label": "Xem thêm:",
        "also_links": [
            ("/vi/eq-dj/", "DJ EQ 3 băng tần và EQ 8 băng tần"),
            ("/vi/trinh-phat-flac/", "Trình phát FLAC offline"),
            ("/vi/doi-tone-bai-hat/", "Đổi tone bài hát"),
            ("/vi/bpm/", "Xem BPM mỗi bài hát"),
        ],
        "faq_h2": "Audio visualizer: câu hỏi thường gặp",
        "faqs": [
            ("Trình phát nhạc offline nào có audio visualizer tốt nhất cho iPhone và Android?",
             "VibeDeck Player là trình phát nhạc offline cho iPhone, iPad và Android có audio visualizer theo nhịp thời gian thực (ánh sáng VibeMod, AURA và sóng âm trực tiếp). Phát MP3, FLAC, WAV, AIFF, M4A và AAC nội bộ không quảng cáo, không cần mạng."),
            ("Audio visualizer trong VibeDeck Player hoạt động thế nào?",
             "VibeDeck Player phân tích tín hiệu âm thanh theo thời gian thực khi nhạc phát. VibeMod và AURA phản ứng trực tiếp với nhịp, tiếng bass và năng lượng bài hát chứ không phải hoạt ảnh dựng sẵn."),
            ("Music visualizer có chạy hoàn toàn offline không?",
             "Có. Cả phát nhạc lẫn visualizer VibeMod và AURA đều chạy 100% trên điện thoại, không cần internet, không tài khoản và không quảng cáo."),
            ("Visualizer hỗ trợ những định dạng âm thanh nào?",
             "Hỗ trợ mọi định dạng nội bộ của VibeDeck Player: MP3, FLAC, WAV, AIFF, M4A và AAC."),
            ("Có dùng EQ, đổi tone hay tốc độ cùng lúc với visualizer được không?",
             "Có. Visualizer luôn đồng bộ thời gian thực khi bạn chỉnh DJ EQ 3 băng tần, EQ 8 băng tần, tempo, pitch hay hiệu ứng."),
            ("VibeDeck có hiển thị visualizer cho nhạc từ app streaming không?",
             "Không. VibeDeck Player là trình phát nhạc offline cho tệp nội bộ nên visualizer chỉ phản ứng với tệp âm thanh lưu trên thiết bị."),
        ],
        "rel_eyebrow": "Liên quan",
        "rel_h2": 'Khám phá <span class="soft">thêm.</span>',
        "open_guide": "Mở hướng dẫn",
        "related": [
            ("/vi/", "Trang chủ", "Trang chủ VibeDeck Player", "Toàn bộ tính năng của trình phát nhạc offline không quảng cáo."),
            ("/vi/eq-dj/", "EQ · DJ", "DJ EQ 3 băng & EQ 8 băng", "Chuyển nhanh giữa DJ EQ 3 băng tần và EQ 8 băng tần kèm limiter."),
            ("/vi/trinh-phat-flac/", "FLAC · Hi-Res", "Trình phát FLAC offline", "Nghe nhạc lossless FLAC, WAV và AIFF không cần chuyển đổi."),
            ("/vi/tach-giong-hat/", "Stems", "Tách giọng hát khỏi nhạc", "Tách vocal và nhạc nền offline ngay trên điện thoại."),
        ],
        "dl_tag": 'Tải về <span class="dim">/ iOS · Android</span>',
        "dl_h2": "Tải VibeDeck Player",
        "dl_lede": "Phát nhạc offline miễn phí với ánh sáng VibeMod, visualizer AURA và EQ. Không quảng cáo.",
        "app_desc": "Trình phát nhạc offline cho tệp MP3, AAC, M4A, WAV, AIFF và FLAC nội bộ có visualizer âm thanh theo nhịp VibeMod và AURA, sóng âm trực tiếp, DJ EQ 3 băng tần, EQ 8 băng tần, pitch, tempo và Stems. Không quảng cáo.",
        "features_ld": [
            "Phát nhạc offline MP3, AAC, M4A, WAV, AIFF và FLAC",
            "Audio visualizer theo nhịp thời gian thực VibeMod và AURA",
            "Sóng âm tương tác và hiển thị BPM trực tiếp",
            "DJ EQ 3 băng tần và EQ 8 băng tần kèm limiter",
            "Đổi tone (±12 bán cung) và chỉnh tempo độc lập",
            "VibeDeck Studio: loop, hiệu ứng trực tiếp, Slowed + Reverb, Nightcore",
            "VibeDeck Stems: tách giọng hát và nhạc nền ngay trên máy",
        ],
    },
    "zh-hans": {
        "home": "/zh-hans/",
        "home_name": "首页",
        "crumb": "带音频可视化的音乐播放器",
        "title": "免费音频可视化音乐播放器 (iPhone & Android) | VibeDeck",
        "desc": "免费离线音乐播放器，内置实时节拍响应音频可视化。VibeMod 动态光效与 AURA 随每一次低音和鼓点律动，支持 MP3/FLAC/WAV，无广告。",
        "og_title": "音频可视化音乐播放器 (VibeMod) | VibeDeck Player",
        "eyebrow": "音频可视化",
        "eyebrow_dim": "/ VibeMod & AURA",
        "h1_plain": "实时随节拍律动的音频可视化音乐播放器。",
        "h1_sub": "看见每一次鼓点与低音",
        "lede": "VibeDeck Player 让本地音乐库变成沉浸式视觉现场。VibeMod 节拍光效、AURA 封面氛围光与实时波形随真实的低音和节奏律动——100% 离线运行，无广告。",
        "play_aria": "播放 VibeDeck Player 音频可视化 (VibeMod) 演示",
        "video_name": "VibeDeck Player：音频可视化 (VibeMod)",
        "video_desc": "VibeDeck Player 实时节拍响应音频可视化：VibeMod 动态光效与 AURA 离线响应本地音乐。",
        "statement": "大多数手机播放器只显示一张静止的专辑封面。VibeDeck Player 实时分析音频信号，让 VibeMod 光效、AURA 氛围光与实时波形紧贴每一次底鼓、军鼓与人声起伏。",
        "feat_eyebrow": "核心特性",
        "feat_h2": "专为实时音频可视化打造",
        "features": [
            ("VibeMod 节拍光效", "直接与音频引擎同步的动态播放器光效，随音乐节拍与能量实时脉动。"),
            ("AURA 氛围光与实时波形", "自动提取封面主色调的氛围光效，搭配清晰的交互式波形与实时 BPM 显示。"),
            ("100% 离线，全格式支持", "直接播放设备本地 MP3、FLAC、WAV、AIFF、M4A 和 AAC，无广告、无需账号，完整支持 EQ 与变速。"),
        ],
        "how_h2": "如何使用音频可视化",
        "how_steps": [
            "在 iPhone 或 Android 上安装 <strong>VibeDeck Player</strong>。",
            "导入设备本地的 MP3、FLAC、WAV 或 M4A 歌曲与文件夹。",
            "播放任意曲目，即可看到实时波形与 AURA 氛围光效。",
            "在播放界面直接开启 <strong>VibeMod</strong>，激活节拍响应光效。",
            "配合均衡器、升降调、变速或 Studio 音效使用，视觉效果会即时同步变化。",
        ],
        "where_h2": "适用场景",
        "where_items": [
            "<strong>夜间听歌</strong>：戴上耳机或放在桌面支架上，享受沉浸式氛围光效。",
            "<strong>车载与家用音箱</strong>：手机屏幕瞬间变成实时音频律动显示屏。",
            "<strong>DJ 与音乐制作人</strong>：直观感受本地曲目的鼓点能量、律动与衔接。",
            "<strong>无损与离线发烧友</strong>：不依赖流媒体，也能拥有现代感十足的音乐可视化。",
        ],
        "also_label": "相关功能：",
        "also_links": [
            ("/zh-hans/dj-eq/", "3 段 DJ EQ 与 8 段均衡器"),
            ("/zh-hans/flac-player/", "离线 FLAC 无损播放器"),
            ("/zh-hans/sheng-jiang-diao/", "歌曲升降调"),
            ("/zh-hans/bpm/", "实时 BPM 检测"),
        ],
        "faq_h2": "音频可视化：常见问题",
        "faqs": [
            ("iPhone 和 Android 上最好的离线音频可视化音乐播放器是哪款？",
             "VibeDeck Player 是支持 iPhone、iPad 和 Android 的离线音乐播放器，内置实时节拍响应音频可视化（VibeMod 光效、AURA 氛围光与实时波形），可离线播放本地 MP3、FLAC、WAV、AIFF、M4A 和 AAC，无广告、无需联网。"),
            ("VibeDeck Player 的音频可视化是如何工作的？",
             "VibeDeck Player 会在播放时实时分析音频信号，VibeMod 光效与 AURA 直接响应真实的鼓点、低音冲击和动态能量，而非预设循环动画。"),
            ("音乐可视化可以完全离线使用吗？",
             "可以。音频播放以及 VibeMod 和 AURA 可视化全部在手机本地 100% 离线运行，无需联网、无需账号、无广告。"),
            ("可视化支持哪些音频格式？",
             "支持 VibeDeck Player 兼容的所有本地格式：MP3、FLAC、WAV、AIFF、M4A 和 AAC。"),
            ("开启可视化时可以同时使用均衡器、升降调或变速吗？",
             "可以。调节 3 段 DJ EQ、8 段均衡器、速度、音调或音效时，可视化会实时保持同步。"),
            ("VibeDeck 支持对流媒体应用中的音乐进行可视化吗？",
             "不支持。VibeDeck Player 是面向本地音频文件的离线播放器，可视化仅响应保存在设备上的音频文件。"),
        ],
        "rel_eyebrow": "更多探索",
        "rel_h2": '继续<span class="soft">了解。</span>',
        "open_guide": "查看指南",
        "related": [
            ("/zh-hans/", "首页", "VibeDeck Player 首页", "了解无广告离线音乐播放器的全部功能。"),
            ("/zh-hans/dj-eq/", "EQ · DJ", "3 段 DJ EQ & 8 段均衡器", "一键切换 DJ 混音台 EQ 与 8 段均衡器，带限幅器和单声道。"),
            ("/zh-hans/flac-player/", "FLAC · 无损", "离线 FLAC 播放器", "免转码直接播放 MP3、FLAC、WAV 和 AIFF。"),
            ("/zh-hans/ren-sheng-fen-li/", "Stems", "离线人声伴奏分离", "设备端 AI 一键提取清唱或伴奏。"),
        ],
        "dl_tag": '下载 <span class="dim">/ iOS · Android</span>',
        "dl_h2": "下载 VibeDeck Player",
        "dl_lede": "免费离线播放，内置 VibeMod 节拍光效、AURA 可视化与均衡器。无广告。",
        "app_desc": "支持本地 MP3、AAC、M4A、WAV、AIFF 和 FLAC 的离线音乐播放器，内置实时节拍响应 VibeMod 与 AURA 音频可视化、实时波形、3 段 DJ EQ、8 段均衡器、升降调变速与 Stems 人声分离。无广告。",
        "features_ld": [
            "离线播放 MP3、AAC、M4A、WAV、AIFF 和 FLAC",
            "实时节拍响应 VibeMod 光效与 AURA 音频可视化",
            "交互式实时波形与 BPM 显示",
            "3 段 DJ EQ 与 8 段均衡器（内置限幅器）",
            "实时升降调（±12 半音）与独立变速控制",
            "VibeDeck Studio：节拍循环、实时音效、Slowed + Reverb、Nightcore",
            "VibeDeck Stems：设备端离线分离人声与伴奏",
        ],
    },
    "zh-hant": {
        "home": "/zh-hant/",
        "home_name": "首頁",
        "crumb": "附音訊視覺化的音樂播放器",
        "title": "免費音訊視覺化音樂播放器 (iPhone & Android) | VibeDeck",
        "desc": "免費離線音樂播放器，內建即時節拍感應音訊視覺化。VibeMod 動態光效與 AURA 隨每一次重低音與鼓點律動，支援 MP3/FLAC/WAV，無廣告。",
        "og_title": "音訊視覺化音樂播放器 (VibeMod) | VibeDeck Player",
        "eyebrow": "音訊視覺化",
        "eyebrow_dim": "/ VibeMod & AURA",
        "h1_plain": "即時隨節拍律動的音訊視覺化音樂播放器。",
        "h1_sub": "看見每一次鼓點與低音",
        "lede": "VibeDeck Player 讓本機音樂庫化身為沉浸式視覺現場。VibeMod 節拍光效、AURA 封面氛圍光與即時波形隨真實低音和節奏脈動——100% 離線運作，零廣告。",
        "play_aria": "播放 VibeDeck Player 音訊視覺化 (VibeMod) 示範",
        "video_name": "VibeDeck Player：音訊視覺化 (VibeMod)",
        "video_desc": "VibeDeck Player 即時節拍感應音訊視覺化：VibeMod 動態光效與 AURA 離線回應本機音樂。",
        "statement": "多數手機播放器只會顯示靜止的專輯封面。VibeDeck Player 即時分析音訊訊號，讓 VibeMod 光效、AURA 氛圍光與即時波形緊貼每一次底鼓、小鼓與人聲起伏。",
        "feat_eyebrow": "核心特色",
        "feat_h2": "專為即時視覺化打造",
        "features": [
            ("VibeMod 節拍光效", "直接與音訊引擎同步的動態播放器光效，隨音樂節拍與能量即時脈動。"),
            ("AURA 氛圍光與即時波形", "取自專輯封面的柔和光暈，搭配清晰的互動波形與即時 BPM 顯示。"),
            ("100% 離線，全格式支援", "直接播放裝置本機 MP3、FLAC、WAV、AIFF、M4A 與 AAC，無廣告、免帳號，支援完整 EQ 與變速。"),
        ],
        "how_h2": "如何使用音訊視覺化",
        "how_steps": [
            "在 iPhone 或 Android 安裝 <strong>VibeDeck Player</strong>。",
            "匯入裝置本機的 MP3、FLAC、WAV 或 M4A 歌曲與資料夾。",
            "播放任意曲目即可看見即時波形與 AURA 氛圍光效。",
            "在播放畫面直接開啟 <strong>VibeMod</strong>，啟動節拍感應光效。",
            "搭配等化器、升降調、變速或 Studio 音效使用，視覺效果會即時同步回應。",
        ],
        "where_h2": "適用情境",
        "where_items": [
            "<strong>夜間聆聽</strong>：戴上耳機或放在桌面支架上，享受沉浸式氛圍燈效。",
            "<strong>車用與家用喇叭</strong>：讓手機螢幕成為即時音訊律動顯示器。",
            "<strong>DJ 與音樂製作人</strong>：直覺檢視本機曲目的鼓點能量、律動與銜接。",
            "<strong>無損與離線聽眾</strong>：不靠串流也能擁有現代感十足的音樂視覺化。",
        ],
        "also_label": "相關功能：",
        "also_links": [
            ("/zh-hant/dj-eq/", "3 段 DJ EQ 與 8 段等化器"),
            ("/zh-hant/flac-player/", "離線 FLAC 無損播放器"),
            ("/zh-hant/sheng-jiang-diao/", "歌曲升降調"),
            ("/zh-hant/bpm/", "即時 BPM 偵測"),
        ],
        "faq_h2": "音訊視覺化：常見問題",
        "faqs": [
            ("iPhone 與 Android 上最好用的離線音訊視覺化音樂播放器是哪款？",
             "VibeDeck Player 是支援 iPhone、iPad 與 Android 的離線音樂播放器，具備即時節拍感應音訊視覺化（VibeMod 光效、AURA 氛圍光與即時波形），可離線播放本機 MP3、FLAC、WAV、AIFF、M4A 與 AAC，無廣告且免連網。"),
            ("VibeDeck Player 的音訊視覺化如何運作？",
             "VibeDeck Player 會在播放時即時分析音訊訊號，VibeMod 與 AURA 直接對真實鼓點、低音重擊與能量變化做出反應，而非預錄動畫。"),
            ("音樂視覺化可以完全離線運作嗎？",
             "可以。音樂播放與 VibeMod、AURA 視覺化皆在手機本機 100% 離線執行，免連網、免帳號、零廣告。"),
            ("視覺化支援哪些音訊格式？",
             "支援 VibeDeck Player 相容的所有本機格式：MP3、FLAC、WAV、AIFF、M4A 與 AAC。"),
            ("開啟視覺化時能同時使用 EQ、升降調或變速嗎？",
             "可以。調整 3 段 DJ EQ、8 段等化器、速度、音調或音效時，視覺化會即時保持同步。"),
            ("VibeDeck 可以將串流 App 的音樂視覺化嗎？",
             "不行。VibeDeck Player 是本機檔案專用的離線音樂播放器，視覺化僅回應儲存在裝置上的音訊檔。"),
        ],
        "rel_eyebrow": "延伸閱讀",
        "rel_h2": '繼續<span class="soft">探索。</span>',
        "open_guide": "開啟指南",
        "related": [
            ("/zh-hant/", "首頁", "VibeDeck Player 首頁", "瀏覽無廣告離線音樂播放器的完整功能。"),
            ("/zh-hant/dj-eq/", "EQ · DJ", "3 段 DJ EQ & 8 段等化器", "一鍵切換 DJ 混音台 EQ 與 8 段等化器，內建限制器與單聲道。"),
            ("/zh-hant/flac-player/", "FLAC · 無損", "離線 FLAC 播放器", "免轉檔直接播放 MP3、FLAC、WAV 與 AIFF。"),
            ("/zh-hant/ren-sheng-fen-li/", "Stems", "離線人聲伴奏分離", "裝置端 AI 一鍵分離清唱與伴奏。"),
        ],
        "dl_tag": '下載 <span class="dim">/ iOS · Android</span>',
        "dl_h2": "下載 VibeDeck Player",
        "dl_lede": "免費離線播放，內建 VibeMod 節拍光效、AURA 視覺化與等化器。無廣告。",
        "app_desc": "支援本機 MP3、AAC、M4A、WAV、AIFF 與 FLAC 的離線音樂播放器，具備即時節拍感應 VibeMod 與 AURA 音訊視覺化、即時波形、3 段 DJ EQ、8 段等化器、升降調變速與 Stems 人聲分離。無廣告。",
        "features_ld": [
            "離線播放 MP3、AAC、M4A、WAV、AIFF 與 FLAC",
            "即時節拍感應 VibeMod 光效與 AURA 音訊視覺化",
            "互動即時波形與 BPM 顯示",
            "3 段 DJ EQ 與 8 段等化器（內建限制器）",
            "即時升降調（±12 半音）與獨立變速控制",
            "VibeDeck Studio：節拍循環、即時音效、Slowed + Reverb、Nightcore",
            "VibeDeck Stems：裝置端離線分離人聲與伴奏",
        ],
    },
}


def hreflang_block():
    lines = [f'<link rel="alternate" hreflang="{hl}" href="{SITE}{path}">' for _, path, hl, _, _, _ in LOCALES]
    lines.append(f'<link rel="alternate" hreflang="x-default" href="{SITE}/music-player-with-visualizer/">')
    return "\n".join(lines)


def extract_chrome(sample_rel):
    s = open(os.path.join(ROOT, sample_rel), encoding="utf-8").read()
    hdr = re.search(r"<header\b.*?</header>", s, re.S).group(0)
    ftr = re.search(r"<footer\b.*?</footer>", s, re.S).group(0)
    return hdr, ftr


def store_links(campaign, badge_lang, lazy=False):
    lz = ' loading="lazy"' if lazy else ""
    app_url = f"https://apps.apple.com/app/vibedeck-player/id6784724920?pt=129091862&amp;ct={campaign}&amp;mt=8"
    play_url = f"https://play.google.com/store/apps/details?id=com.vibedeck.player&amp;referrer=utm_source%3Dvibedeckplayer.app%26utm_medium%3Dwebsite%26utm_campaign%3D{campaign}"
    return (
        f'<div class="stores">'
        f'<a class="store-badge" href="{app_url}" aria-label="Download VibeDeck Player on the App Store for iPhone and iPad" target="_blank" rel="noopener">'
        f'<img src="/assets/badges/app-store-{badge_lang}.svg" alt="Download on the App Store" width="144" height="48" decoding="async"{lz}></a>'
        f'<a class="store-badge" href="{play_url}" aria-label="Get VibeDeck Player on Google Play for Android" target="_blank" rel="noopener">'
        f'<img src="/assets/badges/google-play-{badge_lang}.svg" alt="Get it on Google Play" width="161" height="48" decoding="async"{lz}></a>'
        f'</div>'
    )


def build_page(code, path, hreflang, og_locale, badge_lang, sample_rel):
    d = DATA[code]
    url = SITE + path
    campaign = path.strip("/").replace("/", "-")
    hdr, ftr = extract_chrome(sample_rel)

    # Update footer store UTM campaign if present
    ftr = re.sub(r"ct=[^&\"']+", f"ct={campaign}", ftr)
    ftr = re.sub(r"utm_campaign%3D[^&\"']+", f"utm_campaign%3D{campaign}", ftr)

    json_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "@id": f"{url}#webpage",
                "url": url,
                "name": d["title"],
                "description": d["desc"],
                "inLanguage": hreflang,
                "isPartOf": {"@id": f"{SITE}/#website"},
                "about": {"@id": f"{SITE}/#app"},
                "publisher": {"@id": f"{SITE}/#org"},
                "primaryImageOfPage": f"{SITE}/assets/img/vibedeck-og-1200x630.jpg",
                "datePublished": TODAY,
                "dateModified": TODAY,
            },
            {
                "@type": "Article",
                "@id": f"{url}#article",
                "headline": d["h1_plain"],
                "description": d["desc"],
                "inLanguage": hreflang,
                "image": f"{SITE}/assets/img/vibedeck-og-1200x630.jpg",
                "author": {"@id": f"{SITE}/#org"},
                "publisher": {"@id": f"{SITE}/#org"},
                "mainEntityOfPage": {"@id": f"{url}#webpage"},
                "about": {"@id": f"{SITE}/#app"},
                "datePublished": TODAY,
                "dateModified": TODAY,
            },
            {
                "@type": "Organization",
                "@id": f"{SITE}/#org",
                "name": "VibeDeck",
                "url": f"{SITE}/",
                "logo": f"{SITE}/assets/img/icon-512.png",
                "email": "hello@vibedeckplayer.app",
                "founder": {"@type": "Person", "name": "Yuliy Metelskiy"},
                "sameAs": [
                    "https://apps.apple.com/us/developer/yuliy-metelskiy/id6784724922",
                    "https://play.google.com/store/apps/developer?id=VibeDeck",
                ],
            },
            {
                "@type": "WebSite",
                "@id": f"{SITE}/#website",
                "name": "VibeDeck Player",
                "alternateName": "VibeDeck",
                "url": f"{SITE}/",
                "inLanguage": hreflang,
                "publisher": {"@id": f"{SITE}/#org"},
            },
            {
                "@type": "MobileApplication",
                "@id": f"{SITE}/#app",
                "name": "VibeDeck Player",
                "alternateName": "VibeDeck",
                "applicationCategory": "MusicApplication",
                "operatingSystem": "iOS 17.0 or later, iPadOS, Android",
                "description": d["app_desc"],
                "url": f"{SITE}/",
                "image": f"{SITE}/assets/img/icon-512.png",
                "screenshot": [
                    f"{SITE}/assets/img/vibedeck-iphone-now-playing-apple-1068.webp",
                    f"{SITE}/assets/img/vibedeck-equalizer-iphone-720.webp",
                    f"{SITE}/assets/img/vibedeck-offline-music-player-android-720.webp",
                ],
                "downloadUrl": [
                    "https://apps.apple.com/app/vibedeck-player/id6784724920",
                    "https://play.google.com/store/apps/details?id=com.vibedeck.player",
                ],
                "installUrl": [
                    "https://apps.apple.com/app/vibedeck-player/id6784724920",
                    "https://play.google.com/store/apps/details?id=com.vibedeck.player",
                ],
                "featureList": d["features_ld"],
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                "publisher": {"@id": f"{SITE}/#org"},
                "author": {"@id": f"{SITE}/#org"},
                "inLanguage": hreflang,
                "sameAs": [
                    "https://apps.apple.com/app/vibedeck-player/id6784724920",
                    "https://play.google.com/store/apps/details?id=com.vibedeck.player",
                ],
            },
            {
                "@type": "VideoObject",
                "@id": f"{url}#video-vibemod",
                "name": d["video_name"],
                "description": d["video_desc"],
                "thumbnailUrl": f"{SITE}/assets/video/vibedeck-promo-vibemod-poster.jpg",
                "contentUrl": f"{SITE}/assets/video/vibedeck-promo-vibemod.mp4",
                "uploadDate": "2026-12-16T20:00:00Z",
                "duration": "PT17S",
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": d["home_name"], "item": f"{SITE}{d['home']}"},
                    {"@type": "ListItem", "position": 2, "name": d["crumb"], "item": url},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in d["faqs"]
                ],
            },
        ],
    }

    feat_html = "".join(
        f'<li class="panel glass" data-reveal style="--rd:{i*90}ms">'
        f'<span class="num" aria-hidden="true">0{i+1}</span>'
        f'<h3>{html.escape(ft)}</h3><p>{html.escape(fd)}</p></li>'
        for i, (ft, fd) in enumerate(d["features"])
    )
    how_html = "".join(f"<li>{s}</li>" for s in d["how_steps"])
    where_html = "".join(f"<li>{s}</li>" for s in d["where_items"])
    also_html = ", ".join(f'<a href="{href}">{html.escape(lbl)}</a>' for href, lbl in d["also_links"])
    faq_html = "".join(
        f'<details><summary><h3>{html.escape(q)}</h3></summary><div class="a"><p>{html.escape(a)}</p></div></details>'
        for q, a in d["faqs"]
    )
    rel_html = "".join(
        f'<li data-reveal style="--rd:{i*90}ms"><a class="card glass" href="{href}">'
        f'<span class="tag">{html.escape(tag)}</span><h3>{html.escape(rt)}</h3><p>{html.escape(rd)}</p>'
        f'<span class="go mono"><span>{html.escape(d["open_guide"])}</span><span aria-hidden="true">→</span></span></a></li>'
        for i, (href, tag, rt, rd) in enumerate(d["related"])
    )

    page_html = f'''<!doctype html>
<html lang="{hreflang}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(d["title"])}</title>
<meta name="description" content="{html.escape(d["desc"])}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
{hreflang_block()}
<meta name="theme-color" content="#04070d">
<meta name="color-scheme" content="dark">
<meta name="apple-itunes-app" content="app-id=6784724920">
<meta property="og:type" content="website">
<meta property="og:site_name" content="VibeDeck Player">
<meta property="og:locale" content="{og_locale}">
<meta property="og:title" content="{html.escape(d["og_title"])}">
<meta property="og:description" content="{html.escape(d["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/vibedeck-og-1200x630.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{html.escape(d["video_name"])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(d["og_title"])}">
<meta name="twitter:description" content="{html.escape(d["desc"])}">
<meta name="twitter:image" content="{SITE}/assets/img/vibedeck-og-1200x630.jpg">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/inter-latin-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/jetbrains-mono-latin-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css?v=19">
<script>document.documentElement.className="js"</script>
<script src="/assets/site.js?v=6" defer></script>
<script type="application/ld+json">
{json.dumps(json_ld, ensure_ascii=False, indent=1)}
</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{hdr}
<main id="main">
<section class="hero hero--sub" aria-labelledby="hero-title">
  <style>
    .viz-frame{{position:relative;aspect-ratio:9/16;width:min(320px,78vw);margin-inline:auto;border-radius:var(--r-lg);overflow:hidden;border:1px solid var(--line);background:#080e18;box-shadow:0 40px 100px -40px rgba(30,159,214,.42)}}
    .viz-frame img,.viz-frame video{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block;border:0}}
    .viz-play{{position:absolute;inset:0;border:0;padding:0;background:transparent;cursor:pointer;display:grid;place-items:center}}
    .viz-play span{{width:68px;height:68px;border-radius:50%;display:grid;place-items:center;background:rgba(8,14,24,.8);border:1px solid rgba(255,255,255,.3);backdrop-filter:blur(10px);color:#fff;transition:transform .18s ease,background .18s ease}}
    .viz-play:hover span{{transform:scale(1.07);background:rgba(30,159,214,.92)}}
  </style>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <nav aria-label="Breadcrumb"><ol class="crumbs mono"><li><a href="{d["home"]}">{html.escape(d["home_name"])}</a></li><li aria-current="page">{html.escape(d["crumb"])}</li></ol></nav>
      <p class="tag eyebrow">{html.escape(d["eyebrow"])} <span class="dim">{html.escape(d["eyebrow_dim"])}</span></p>
      <h1 id="hero-title"><span class="h1-plain">{html.escape(d["h1_plain"])}</span> <span class="h1-sub">{html.escape(d["h1_sub"])}</span></h1>
      <p class="lede">{html.escape(d["lede"])}</p>
      {store_links(campaign, badge_lang, lazy=False)}
    </div>
    <div class="hero-visual">
      <div class="halo" aria-hidden="true"></div>
      <div class="viz-frame" data-video-src="/assets/video/vibedeck-promo-vibemod.mp4" data-poster="/assets/video/vibedeck-promo-vibemod-poster.jpg">
        <img src="/assets/video/vibedeck-promo-vibemod-poster.jpg" alt="{html.escape(d["video_name"])}" width="540" height="960" fetchpriority="high" decoding="async">
        <button class="viz-play" type="button" aria-label="{html.escape(d["play_aria"])}">
          <span><svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg></span>
        </button>
      </div>
    </div>
  </div>
  <script>document.querySelectorAll('.viz-play').forEach(btn=>{{btn.addEventListener('click',()=>{{const box=btn.closest('.viz-frame');const v=document.createElement('video');v.src=box.dataset.videoSrc;v.poster=box.dataset.poster;v.controls=true;v.autoplay=true;v.playsInline=true;v.preload='auto';v.style.cssText='width:100%;height:100%;object-fit:cover;display:block;border:0;background:#000';box.innerHTML='';box.appendChild(v);v.play().catch(()=>{{}});}});}});</script>
</section>

<section class="section statement statement--small" aria-label="Overview">
  <div class="wrap" data-reveal><p>{html.escape(d["statement"])}</p></div>
</section>

<section class="section" aria-labelledby="features-title">
  <div class="wrap">
    <div class="sec-head" data-reveal><div><p class="tag eyebrow">{html.escape(d["feat_eyebrow"])} <span class="dim">/ 03</span></p><h2 class="h2" id="features-title">{html.escape(d["feat_h2"])}</h2></div></div>
    <ul class="panels">{feat_html}</ul>
  </div>
</section>

<section class="section">
  <div class="wrap"><div class="glass box prose" data-reveal><h2>{html.escape(d["how_h2"])}</h2><ol>{how_html}</ol><h2>{html.escape(d["where_h2"])}</h2><ul>{where_html}</ul><p>{html.escape(d["also_label"])} {also_html}.</p></div></div>
</section>

<section class="section" id="faq" aria-labelledby="faq-title">
  <div class="wrap">
    <div class="sec-head" data-reveal><div><p class="tag eyebrow">FAQ <span class="dim">/ 06</span></p><h2 class="h2" id="faq-title">{html.escape(d["faq_h2"])}</h2></div></div>
    <div class="faq" data-reveal>{faq_html}</div>
  </div>
</section>

<section class="section" id="related" aria-labelledby="related-title">
  <div class="wrap">
    <div class="sec-head" data-reveal><div><p class="tag eyebrow">{html.escape(d["rel_eyebrow"])}</p><h2 class="h2" id="related-title">{d["rel_h2"]}</h2></div></div>
    <ul class="cards cards--4">{rel_html}</ul>
  </div>
</section>

<section class="section" id="download" aria-labelledby="download-title">
  <div class="wrap">
    <div class="cta" data-reveal>
      <div class="cta-grid">
        <div class="cta-copy">
          <p class="tag">{d["dl_tag"]}</p>
          <h2 class="h2" id="download-title">{html.escape(d["dl_h2"])}</h2>
          <p class="lede">{html.escape(d["dl_lede"])}</p>
          {store_links(campaign, badge_lang, lazy=True)}
        </div>
        <div class="cta-media"><div class="phone phone--sm phone--apple" data-parallax="0.05"><picture><source type="image/avif" srcset="/assets/img/vibedeck-iphone17-player-400.avif 400w, /assets/img/vibedeck-iphone17-player-600.avif 600w, /assets/img/vibedeck-iphone17-player-800.avif 800w" sizes="(min-width: 1024px) 326px, 66vw"><source type="image/webp" srcset="/assets/img/vibedeck-iphone17-player-400.webp 400w, /assets/img/vibedeck-iphone17-player-600.webp 600w, /assets/img/vibedeck-iphone17-player-800.webp 800w" sizes="(min-width: 1024px) 326px, 66vw"><img src="/assets/img/vibedeck-iphone17-player-600.webp" alt="VibeDeck offline music player with AURA visualizer and waveform" width="600" height="1243" loading="lazy" decoding="async"></picture></div></div>
      </div>
    </div>
  </div>
</section>
</main>
{ftr}
<script data-goatcounter="https://vibedeck.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
</body>
</html>
'''
    out_path = os.path.join(ROOT, path.lstrip("/"), "index.html")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(page_html)
    print(f"wrote {os.path.relpath(out_path, ROOT)}")


def update_sitemap():
    sm_path = os.path.join(ROOT, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    # Remove any existing visualizer <url> entries so re-running is idempotent
    all_urls = {SITE + path for _, path, _, _, _, _ in LOCALES}
    sm = re.sub(
        r"\s*<url>\s*<loc>(" + "|".join(re.escape(u) for u in all_urls) + r")</loc>.*?</url>",
        "",
        sm,
        flags=re.S,
    )
    xhtml_links = "\n".join(
        f'    <xhtml:link rel="alternate" hreflang="{hl}" href="{SITE}{p}" />'
        for _, p, hl, _, _, _ in LOCALES
    )
    xhtml_links += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/music-player-with-visualizer/" />'
    blocks = []
    for _, path, _, _, _, _ in LOCALES:
        blocks.append(
            f"  <url>\n"
            f"    <loc>{SITE}{path}</loc>\n"
            f"{xhtml_links}\n"
            f"    <lastmod>{TODAY}</lastmod>\n"
            f"    <priority>0.8</priority>\n"
            f"  </url>"
        )
    insert = "\n" + "\n".join(blocks) + "\n</urlset>"
    sm = sm.replace("</urlset>", insert)
    with open(sm_path, "w", encoding="utf-8") as f:
        f.write(sm)
    print(f"updated sitemap.xml with {len(LOCALES)} visualizer URLs")


if __name__ == "__main__":
    for row in LOCALES:
        build_page(*row)
    update_sitemap()
